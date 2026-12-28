// @author: ArielByx
// Fecha: 13/12/2026
// Descripcion del archivo: Validación estática de integridad y navegación bilingüe.
import { readdirSync, readFileSync, existsSync, statSync } from 'node:fs';
import { resolve, relative, dirname, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
const base = fileURLToPath(new URL('..', import.meta.url));
const roots = [resolve(base, 'docs'), resolve(base, 'i18n/es/docusaurus-plugin-content-docs/current')];
const list = dir => readdirSync(dir, {withFileTypes:true}).flatMap(entry => entry.isDirectory() ? list(resolve(dir,entry.name)) : entry.name.endsWith('.md') ? [resolve(dir,entry.name)] : []);
const errors = [];
const manifests = roots.map(root => new Set(list(root).map(file => relative(root,file).split(sep).join('/'))));
for (const [i, root] of roots.entries()) {
  const manifest = manifests[i], edges = new Map();
  for (const rel of manifest) {
    const file = resolve(root,rel), source = readFileSync(file,'utf8');
    if (!/^---\n[\s\S]*?\n---\n\s*\S/.test(source)) errors.push(`${rel}: missing front matter or body`);
    const links = [];
    for (const match of source.matchAll(/!?\[[^\]\n]+\]\(([^\s)]+)(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'))?\)/g)) {
      const raw = match[1]; if (/^(https?:|mailto:|#)/.test(raw)) continue;
      let target; try { target = decodeURIComponent(raw.split('#')[0]); } catch { errors.push(`${i}:${rel}: malformed URI ${raw}`); continue; }
      // Las descargas necesitan pathname:// o la web les añade una barra final y dan 404.
      if (target.startsWith('/downloads/')) errors.push(`${i}:${rel}: download without pathname:// ${raw}`);
      target = target.replace('pathname://','');
      const path = (/^\/(?:img|downloads)\//.test(target)) ? resolve(base,'static',target.slice(1)) : resolve(dirname(file),target);
      const scope = (/^\/(?:img|downloads)\//.test(target)) ? resolve(base,'static') : root;
      if (!path.startsWith(scope+sep) || !existsSync(path) || !statSync(path).isFile()) errors.push(`${i}:${rel}: ${raw}`);
      if (target.endsWith('.md')) links.push(relative(root,path).split(sep).join('/'));
    }
    edges.set(rel,links);
  }
  const reached = new Set(), queue = ['index.md'];
  while(queue.length) { const rel = queue.pop(); if(reached.has(rel)) continue; reached.add(rel); queue.push(...(edges.get(rel)||[])); }
  for (const rel of manifest) if (!reached.has(rel)) errors.push(`${i}:${rel}: unreachable`);
  for (const rel of manifest) if (!manifests[1-i].has(rel)) errors.push(`${i}:${rel}: missing translation`);
  const counts = ['nodes','events','widgets','blueprint'].map(kind=>[kind,[...manifest].filter(rel=>rel.startsWith(`reference/${kind}/`)&&!rel.endsWith('/index.md')&&!rel.endsWith('/common-properties.md')).length]);
  console.log(JSON.stringify({locale:i?'es':'en',pages:manifest.size,reachable:reached.size,counts}));
}
if (errors.length) { console.error(errors.join('\n')); process.exitCode=1; }
else console.log('PASS: matching locales, local paths and reachability. No runtime or editorial certification.');
