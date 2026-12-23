#!/usr/bin/env python3
"""Exercise actual KiCad exports for every SMD BJT view and an unplaced unit."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from kicad_fixture import schematic


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kicad-cli', default='kicad-cli')
    parser.add_argument('--output', type=Path, default=ROOT/'dist/bjt-kicad')
    parser.add_argument('--devices', nargs='*')
    args = parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    env = dict(os.environ, KICAD_RAYSLIB=ROOT.as_posix(),
               KICAD_CONFIG_HOME=(args.output/'config').resolve().as_posix(),
               KICAD_DOCUMENTS_HOME=(args.output/'documents').resolve().as_posix())
    lib = (ROOT/'symbol/rayslib-bjt-smd.kicad_sym').read_text(encoding='utf8')
    blocks = {}
    for block in re.split(r'(?=^\t\(symbol ")',lib,flags=re.M)[1:]:
        name = re.match(r'\t\(symbol "([^"]+)"',block)[1]
        blocks[name] = block.rstrip().removesuffix('\n)').strip()
    devices = json.loads((ROOT/'tools/bjt_catalog.json').read_text(encoding='utf8'))
    count = 0
    for device in devices:
        if args.devices and device['name'] not in args.devices: continue
        expected = {}
        for t in device['transistors']:
            for p in t['c']: expected[str(p)] = f'P{min(t["c"])}'
            for p in [t['b'],t['e']]:expected[str(p)] = f'P{p}'
        for name in [device['name']]:
            path = args.output/(name+'.kicad_sch')
            schematic(blocks[name],name,path)
            for fmt,ext in [('spice','.cir'),('kicadxml','.xml')]:
                result = subprocess.run([args.kicad_cli,'sch','export','netlist','--format',fmt,'-o',str(path.with_suffix(ext)),str(path)],env=env,capture_output=True,text=True,timeout=60)
                if result.returncode: raise RuntimeError(result.stdout+result.stderr)
            spice = path.with_suffix('.cir').read_text()
            instances = [line.split() for line in spice.splitlines() if re.match(r'^XQ1\s',line,re.I)]
            assert len(instances)==1, (name,spice)
            assert [p.lstrip('/') for p in instances[0][1:-1]]==[expected[p] for p in sorted(expected,key=int)],(name,spice)
            assert instances[0][-1]==device['name'],(name,spice)
            root=ET.parse(path.with_suffix('.xml')).getroot()
            comps=root.findall('./components/comp')
            assert len(comps)==1 and comps[0].get('ref')=='Q1',name
            assert comps[0].findtext('value')==device['name'],name
            assert comps[0].findtext('footprint')==device['footprint'],name
            actual={n.get('pin'):net.get('name').lstrip('/') for net in root.findall('./nets/net') for n in net.findall('node') if n.get('ref')=='Q1'}
            assert actual==expected,(name,actual,expected)
            count+=1
            print('PASS',name,'SPICE pin order, one PCB/BOM component',flush=True)
    # Omit B and verify it is not shorted to A or duplicated as a package.
    name='BCM847DS'
    path=args.output/'BCM847DS_unused.kicad_sch'
    schematic(blocks[name],name,path,only_first=True)
    result=subprocess.run([args.kicad_cli,'sch','export','netlist','--format','spice','-o',str(path.with_suffix('.cir')),str(path)],env=env,capture_output=True,text=True,timeout=60)
    assert result.returncode==0,result.stderr
    text=path.with_suffix('.cir').read_text()
    rows=[line.split() for line in text.splitlines() if re.match(r'^XQ1\s',line,re.I)]
    assert len(rows)==1,text
    nodes=[p.lstrip('/') for p in rows[0][1:-1]]
    assert len(nodes)==6 and [nodes[i] for i in (0,1,5)]==['P1','P2','P6'],text
    assert len(set(nodes))==6,text
    print(f'PASS {count} views and unplaced unit B')


if __name__=='__main__':
    main()
