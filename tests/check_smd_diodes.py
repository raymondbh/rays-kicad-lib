"""Check SMD diode pinouts, ngspice behavior and optional KiCad exports."""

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
from kicad_sexpr import parse, child, children, properties
from run_ngspice import run
from validate_library import symbol_blocks

OUT = ROOT / "dist/smd-diodes"
LIB = "rayslib-diode-smd"
SOT23 = "Package_TO_SOT_SMD:SOT-23"
SOT363 = "Package_TO_SOT_SMD:SOT-363_SC-70-6"
SOT666 = "Package_TO_SOT_SMD:SOT-666"
# Physical pin names and anode/cathode pairs in data-sheet order.
PARTS = {
    "BAT54": (SOT23, "A NC K", [(1, 3)]),
    "BAT54A": (SOT23, "K1 K2 A", [(3, 1), (3, 2)]),
    "BAT54C": (SOT23, "A1 A2 K", [(1, 3), (2, 3)]),
    "BAT54S": (SOT23, "A1 K2 K1/A2", [(1, 3), (3, 2)]),
    "BAT54VV": (SOT666, "A A A K K K", [(1, 6), (2, 5), (3, 4)]),
    "BAS16VV": (SOT666, "A A A K K K", [(1, 6), (2, 5), (3, 4)]),
    "BAV99": (SOT23, "A1 K2 K1/A2", [(1, 3), (3, 2)]),
    "BAS16": (SOT23, "A NC K", [(1, 3)]),
    "BAS16W": ("Package_TO_SOT_SMD:SOT-323_SC-70", "A NC K", [(1, 3)]),
    "BAS16J": ("Diode_SMD:D_SOD-323F", "K A", [(2, 1)]),
    "BAS16VY": (SOT363, "A A A K K K", [(1, 6), (2, 5), (3, 4)]),
    "BAV99S": (SOT363, "A1 K2 K3/A4 A3 K4 K1/A2", [(1, 6), (6, 2), (4, 3), (3, 5)]),
    "BAV199": (SOT23, "A1 K2 K1/A2", [(1, 3), (3, 2)]),
    "SS14": ("Diode_SMD:D_SMA", "K A", [(2, 1)]),
    "SS34": ("Diode_SMD:D_SMC", "K A", [(2, 1)]),
    "SS54": ("Diode_SMD:D_SMC", "K A", [(2, 1)]),
}


def check_symbol(name, block, footprint, pins, pairs):
    symbol = parse(block)
    props = properties(symbol)
    assert props["Footprint"] == footprint and props["Sim.Name"] == name, name
    assert props["Sim.Pins"] == " ".join(f"{p}={p}" for p in pins), name
    assert props["Sim.Library"] == "${KICAD_RAYSLIB}/spice/Diodes.lib", name
    units = children(symbol, "symbol")
    groups = pairs if len(pairs) == 3 else [pins]
    if name == "BAV99S":
        groups = [(1, 6, 2), (4, 3, 5)]
    assert len(units) == len(groups), name
    for i, unit in enumerate(units):
        expected = groups[i]
        actual = children(unit, "pin")
        assert sorted(int(child(p, "number")[1]) for p in actual) == sorted(expected), name
        for p in actual:
            label = pins[int(child(p, "number")[1])]
            assert child(p, "name")[1] == label, name
            assert p[1] == ("no_connect" if label == "NC" else "passive"), name
    return groups


def export(cli, name, block, footprint, pins, placed=None):
    path = OUT / (name + ("_unused" if placed else "") + ".kicad_sch")
    schematic(block, name, path, only_first=bool(placed), library=LIB)
    env = dict(os.environ, KICAD_RAYSLIB=ROOT.as_posix(),
               KICAD_CONFIG_HOME=(OUT / "config").as_posix(),
               KICAD_DOCUMENTS_HOME=(OUT / "documents").as_posix())
    for fmt, ext in [("spice", ".cir"), ("kicadxml", ".xml")]:
        subprocess.run([cli, "sch", "export", "netlist", "--format", fmt,
                        "-o", str(path.with_suffix(ext)), str(path)], env=env,
                       check=True, timeout=60, stdout=subprocess.DEVNULL)
    text = path.with_suffix(".cir").read_text(encoding="utf8")
    rows = [line.split() for line in text.splitlines() if line.startswith("XD1 ")]
    assert len(rows) == 1 and rows[0][-1] == name, text
    nodes = [s.lstrip("/") for s in rows[0][1:-1]]
    assert len(nodes) == len(set(nodes)) == len(pins), text
    root = ET.parse(path.with_suffix(".xml"))
    comps = root.findall("./components/comp")
    assert len(comps) == 1 and comps[0].get("ref") == "D1", name
    assert comps[0].findtext("footprint") == footprint, name
    nets = {int(p.get("pin")): net.get("name").lstrip("/") for net in root.findall("./nets/net")
            for p in net.findall("node") if p.get("ref") == "D1"}
    for p in pins:
        if pins[p] != "NC" and (placed is None or p in placed):
            assert nodes[p-1] == nets[p] == f"P{p}", (name, nodes, nets)
    print("PASS KiCad", path.stem, flush=True)


def limits(name):
    # (forward current, voltage window), reverse bias and leakage window.
    if name.startswith("BAT"):
        return [(1e-4, .18, .24), (.001, .24, .32), (.01, .32, .4),
                (.03, .4, .5), (.1, .65, .8)], 25, (0, 2e-6)
    if name.startswith("SS"):
        amps = {"SS14": 1, "SS34": 3, "SS54": 5}[name]
        return [(amps, .38, .5)], 35, (0, 5e-4)
    if name == "BAV199":
        return [(.001, .62, .9), (.01, .75, 1), (.05, .85, 1.1), (.15, 1, 1.25)], 75, (2e-12, 5e-12)
    return [(.001, .55, .715), (.01, .65, .855), (.05, .75, 1), (.15, .9, 1.25)], 80, (0, 5e-7)


def instance(name, pins, pairs, anode, cathode, node):
    # Keep other junctions at zero bias, including shared terminals.
    nets = dict.fromkeys(pins, "0")
    nets[anode] = node
    for pair in pairs:
        if pair != (anode, cathode) and anode in pair:
            for p in pair:
                nets[p] = node
    return f"X{node} {' '.join(nets.values())} {name}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dll")
    parser.add_argument("--kicad-cli")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    blocks = dict(symbol_blocks(ROOT / "symbol" / (LIB + ".kicad_sym")))
    # Keep numerical shunt current below the BAV199 picoamp leakage.
    deck = ["SMD diode regression", ".include spice/Diodes.lib", ".temp 25", ".options gmin=1e-15"]
    checks, capacitance = {}, {}
    for name, (footprint, labels, pairs) in PARTS.items():
        pins = dict(enumerate(labels.split(), 1))
        block = "\n".join(blocks[name]).rstrip().removesuffix("\n)").strip()
        groups = check_symbol(name, block, footprint, pins, pairs)
        if args.kicad_cli:
            export(args.kicad_cli, name, block, footprint, pins)
            if len(groups) > 1:
                export(args.kicad_cli, name, block, footprint, pins, placed=groups[0])
        forward, reverse, leakage = limits(name)
        for i, (a, k) in enumerate(pairs):
            for j, (current, low, high) in enumerate(forward):
                node = f"f{name.lower()}_{i}_{j}"
                deck.append(instance(name, pins, pairs, a, k, node))
                deck.append(f"I{node} 0 {node} {current}")
                checks[f"v({node})"] = low, high
            node = f"r{name.lower()}_{i}"
            deck.append(instance(name, pins, pairs, a, k, node))
            deck.append(f"V{node} {node} 0 -{reverse}")
            checks[f"i(v{node})"] = leakage

            node = f"c{name.lower()}_{i}"
            deck.append(instance(name, pins, pairs, a, k, node))
            if name.startswith("BAT"):
                bias, window = -1, (5, 10)
            elif name.startswith("SS"):
                bias = -4
                window = {"SS14": (50, 90), "SS34": (140, 220), "SS54": (200, 300)}[name]
            elif name == "BAV199":
                bias, window = 0, (1.9, 2.1)
            else:
                bias, window = 0, (1, 1.5)
            deck.append(f"V{node} {node} 0 DC {bias} AC 1")
            capacitance[node] = window

    # Drive unit A through a resistor and monitor the independently biased unit B.
    deck.append("Vstep drive 0 PULSE(-1 2 10n 1n 1n 40n 100n)")
    transient = {}
    for label, part, window in [
        ("sch", "BAT54VV", (.35, .46)), ("si", "BAS16VV", (.68, .82)),
        ("vy", "BAS16VY", (.68, .82)), ("pairs", "BAV99S", (.68, .82)),
    ]:
        nodes = f"{label} 0 0 b{label} 0 0" if part == "BAV99S" else f"{label} b{label} 0 0 0 0"
        deck.extend([f"R{label} drive {label} 100", f"I{label} 0 b{label} 1m",
                     f"X{label} {nodes} {part}"])
        transient[label + "_on"] = (f"find v({label}) at=40n", window)
        transient[label + "_off"] = (f"find v({label}) at=90n", (-1.01, -.99))
        transient[label + "_coupling"] = (f"pp v(b{label})", (-1e-9, 1e-5))
    deck.extend([".control", "op", *("print " + v for v in checks), "ac lin 1 1meg 1meg"])
    for node in capacitance:
        deck.extend([f"let {node} = -imag(i(v{node})) * 1e12 / (2*pi*1e6)", f"print {node}"])
    deck.append("tran 0.1n 100n")
    for key, (command, _) in transient.items():
        deck.append(f"meas tran {key} {command}")
    deck.extend(["quit", ".endc", ".end"])
    path = OUT / "checks.cir"
    path.write_text("\n".join(deck) + "\n", encoding="utf8")
    code, log = run(path, args.dll)
    path.with_suffix(".log").write_text(log, encoding="utf8")
    assert not code, log[-1500:]
    windows = checks | capacitance | {k: v[1] for k, v in transient.items()}
    for expr, (lo, hi) in windows.items():
        match = re.search(re.escape(expr) + r"\s*=\s*([+\d.eE-]+)", log)
        assert match and lo < float(match[1]) < hi, (expr, lo, hi, match)
    print(f"PASS {len(checks)} DC, {len(capacitance)} capacitance and "
          f"{len(transient)} transient checks across {len(PARTS)} SMD packages")


if __name__ == "__main__":
    main()
