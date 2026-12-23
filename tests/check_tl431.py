"""Check TL431AC package mappings and nominal behavior with ngspice and KiCad."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from kicad_fixture import schematic
from kicad_sexpr import child, children, parse, properties
from run_ngspice import run
from validate_library import symbol_blocks

OUT = ROOT / "dist/tl431"
# In K, REF, A order. TI LP lead 3 is on KiCad's left pad 1.
PARTS = {
    "TL431ACLP": ("tht", "Package_TO_SOT_THT:TO-92_Inline", (3, 1, 2)),
    "TL431ACDBZR": ("smd", "Package_TO_SOT_SMD:SOT-23", (1, 2, 3)),
}


def fixture(name, cli):
    mount, footprint, pads = PARTS[name]
    library = ROOT / f"symbol/rayslib-analog-{mount}.kicad_sym"
    block = "\n".join(dict(symbol_blocks(library))[name]).rstrip().removesuffix("\n)")
    symbol = parse(block)
    props = properties(symbol)
    pins = [p for body in children(symbol, "symbol") for p in children(body, "pin")]
    expected = dict(zip(pads, ("K", "REF", "A")))
    assert len(pins) == 3 and {int(child(p, "number")[1]): child(p, "name")[1]
                               for p in pins} == expected, name
    assert props["Footprint"] == footprint and props["Sim.Name"] == name, name
    assert props["Sim.Pins"] == " ".join(f"{i}={expected[i]}" for i in (1, 2, 3)), name
    nodes = [f"/P{i}" for i in pads]
    instance = f"XU1 {' '.join(nodes)} {name}"
    if not cli:
        return instance, nodes

    path = OUT / f"{name}.kicad_sch"
    schematic(block, name, path, library=library.stem)
    env = dict(os.environ, KICAD_RAYSLIB=ROOT.as_posix(),
               KICAD_CONFIG_HOME=(OUT / "config").as_posix(),
               KICAD_DOCUMENTS_HOME=(OUT / "documents").as_posix())
    for fmt, ext in [("spice", ".cir"), ("kicadxml", ".xml")]:
        subprocess.run([cli, "sch", "export", "netlist", "--format", fmt,
                        "-o", str(path.with_suffix(ext)), str(path)], env=env,
                       check=True, timeout=60, stdout=subprocess.DEVNULL)
    text = path.with_suffix(".cir").read_text(encoding="utf8")
    rows = [line for line in text.splitlines() if line.startswith("XU1 ")]
    assert len(rows) == 1 and rows[0].split() == instance.split(), text
    includes = re.findall(r'^\.include "([^"]+)"', text, re.M | re.I)
    assert len(includes) == 1 and Path(includes[0]).resolve() == ROOT / "spice/References.lib", text
    xml = ET.parse(path.with_suffix(".xml"))
    comps = xml.findall("./components/comp")
    assert len(comps) == 1 and comps[0].findtext("footprint") == footprint
    nets = {int(p.get("pin")): net.get("name").lstrip("/") for net in xml.findall("./nets/net")
            for p in net.findall("node") if p.get("ref") == "U1"}
    assert nets == {i: f"P{i}" for i in pads}, nets
    print("PASS KiCad", name, flush=True)
    return rows[0], nodes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dll")
    parser.add_argument("--kicad-cli")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    deck = ["TL431AC package regression", ".include spice/References.lib", ".temp 25"]
    checks, ac, gain, tran = {}, {}, {}, {}
    for index, name in enumerate(PARTS):
        instance, (k, ref, a) = fixture(name, args.kicad_cli)
        # Keep the exported instance intact in its own scope. Bias the anode above ground.
        deck.extend([f".subckt test{index} {k} {ref} {a}", instance, f".ends test{index}",
                     f"Xdiv{index} out{index} ref{index} base test{index}",
                     f"Rfeed{index} supply out{index} 680", f"Rtop{index} out{index} ref{index} 10k",
                     f"Rbot{index} ref{index} base 10k", f"Iload{index} out{index} base PULSE(0 4m 20u 1u 1u 20u 100u)",
                     f"Xcmp{index} cmp{index} drive 0 {name}", f"Rcmp{index} v5 cmp{index} 1k",
                     f"Xoff{index} off{index} 0 0 {name}", f"Voff{index} off{index} 0 36",
                     f"Xbias{index} bias{index} sense{index} 0 {name}",
                     f"Vbias{index} bias{index} 0 10", f"Vsense{index} sense{index} 0 2.4845",
                     f"Xgain{index} amp{index} input{index} 0 {name}",
                     f"Ramp{index} v5 amp{index} 232", f"Vin{index} input{index} 0 DC 2.495 AC 1"])
        checks[f"v(out{index})"] = (6.99, 7.02)
        checks[f"i(voff{index})"] = (-5e-7, -1e-8)
        checks[f"i(vsense{index})"] = (-2.1e-6, -1.9e-6)
        checks[f"i(vbias{index})"] = (-.0102, -.0098)
        for j, (current, window) in enumerate([
                ("200u", (0.5, 2.4)), ("1m", (2.49, 2.495)),
                ("10m", (2.494, 2.496)), ("100m", (2.51, 2.52))]):
            node = f"z{index}_{j}"
            deck.extend([f"I{node} 0 {node} DC {current} AC 1", f"X{node} {node} {node} 0 {name}"])
            checks[f"v({node})"] = window
        ac[f"mag(v(z{index}_2))"] = (.19, .22)
        ac[f"db(v(amp{index}))"] = (50, 57)
        gain[f"db(v(amp{index}))"] = (24, 33)
        for label, node, time, window in [
                ("high", "cmp", 10, (4.95, 5.01)), ("low", "cmp", 100, (1.8, 2.2)),
                ("load", "out", 38, (6.99, 7.02)), ("line", "out", 100, (6.99, 7.02)),
                ("release", "cmp", 180, (4.95, 5.01))]:
            tran[f"{label}{index}"] = (f"find v({node}{index}) at={time}u", window)

    deck.extend(["Vbase base 0 2", "Vsupply supply base PULSE(12 15 60u 1u 1u 60u 250u)",
                 "V5 v5 0 5", "Vdrive drive 0 PULSE(2 3 15u 1u 1u 100u 250u)",
                 ".control", "op", *("print " + key for key in checks),
                 "ac lin 1 1k 1k", *("print " + key for key in ac),
                 "ac lin 1 100k 100k", *("print " + key for key in gain),
                 "tran 50n 200u", *(f"meas tran {key} {cmd}" for key, (cmd, _) in tran.items()),
                 "quit", ".endc", ".end"])
    path = OUT / "regression.cir"
    path.write_text("\n".join(deck) + "\n", encoding="utf8")
    code, log = run(path, args.dll)
    path.with_suffix(".log").write_text(log, encoding="utf8")
    assert not code, log[:1200]
    windows = checks | ac | {key: window for key, (_, window) in tran.items()}
    for key, (low, high) in windows.items():
        values = re.findall(re.escape(key) + r"\s*=\s*([+\d.eE-]+)", log)
        assert values and low < float(values[0]) < high, (key, low, high, values)
        if key in gain:
            low, high = gain[key]
            assert len(values) == 2 and low < float(values[1]) < high, (key, low, high, values)
    print(f"PASS {len(windows) + len(gain)} TL431AC measurements across both packages")


if __name__ == "__main__":
    main()
