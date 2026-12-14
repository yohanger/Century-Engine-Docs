# @author: ArielByx
# Fecha: 13/12/2026
# Descripcion del archivo: Comprobación de correspondencia de catálogos gráficos bilingües.
from pathlib import Path
import json,re
from designer import canonical_text
root=Path(__file__).resolve().parents[1]
for name,file,count in [('shader','shader-graph',57),('animation','animation-graph',14)]:
    rows=json.loads((root/'data'/f'{name}-catalog.json').read_text())
    ids=[row[0] for row in rows]
    if len(ids)!=count or len(set(ids))!=count:raise ValueError(f'{name}: invalid catalog')
    for locale,folder in [('en',root/'docs'),('es',root/'i18n/es/docusaurus-plugin-content-docs/current')]:
        page=canonical_text((folder/'reference/api'/f'{file}.md').read_text(encoding='utf-8'),locale)
        found=re.findall(r'^\| `([^`]+)`',page,re.M)
        if found!=ids:raise ValueError(f'{locale}/{name}: catalog order or identity mismatch')
        print(f'PASS {locale}/{name}: {count} catalog identities')
