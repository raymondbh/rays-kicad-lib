"""Build a KiCad schematic with one labeled net per connected package pin."""

import json
import uuid

from kicad_sexpr import parse, children, child, properties


def uid():
    return str(uuid.uuid4())


def schematic(block, name, output, only_first=False, library="rayslib-bjt-smd"):
    symbol = parse(block)
    props = properties(symbol)
    root_id = uid()
    stem = output.stem
    lib_id = library + ':' + name
    reference = props['Reference'] + '1'
    embedded = block.replace(f'(symbol "{name}"', f'(symbol "{lib_id}"', 1)
    units = sorted({int(s[1].rsplit('_', 2)[1]) for s in children(symbol,'symbol')} - {0})
    if only_first:
        units = units[:1]
    out = [f'(kicad_sch (version 20250114) (generator "eeschema") (uuid {root_id}) (paper "A4")',
           '(lib_symbols ' + embedded + ')']
    for j, unit in enumerate(units):
        x,y = 55+j%2*100, 55+j//2*80
        pins = []
        for body in children(symbol, 'symbol'):
            if int(body[1].rsplit('_',2)[1]) in (0,unit):
                pins += children(body,'pin')
        positions = {}
        for p in pins:
            if p[1] == 'no_connect':
                continue
            at = child(p,'at')
            positions.setdefault((float(at[1]),float(at[2])), []).append(int(child(p,'number')[1]))
        for (a,b),numbers in positions.items():
            out.append(f'(label "P{min(numbers)}" (at {x+a:g} {y-b:g} 0) (effects (font (size 1 1)) (justify left bottom)) (uuid {uid()}))')
        out.append(f'(symbol (lib_id "{lib_id}") (at {x} {y} 0) (unit {unit}) (in_bom yes) (on_board yes) (dnp no) (uuid {uid()})')
        for key,value in props.items():
            if key == 'Reference': value=reference
            out.append(f'(property {json.dumps(key)} {json.dumps(value,ensure_ascii=False)} (at {x+7} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))')
        for p in pins:
            out.append(f'(pin "{child(p,"number")[1]}" (uuid {uid()}))')
        out.append(f'(instances (project "{stem}" (path "/{root_id}" (reference "{reference}") (unit {unit})))))')
    out += ['(embedded_fonts no)', ')']
    output.write_text('\n'.join(out)+'\n',encoding='utf8')
