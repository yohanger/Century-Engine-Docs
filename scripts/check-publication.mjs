// @author: ArielByx
// Fecha: 13/12/2026
// Descripcion del archivo: Verificación del estado documental antes de publicación.
import {readFileSync,existsSync,readdirSync} from 'node:fs';
import {join,relative} from 'node:path';
import {fileURLToPath} from 'node:url';
const record = JSON.parse(readFileSync(new URL('../data/publication.json', import.meta.url), 'utf8'));
const requirements = ['complete','contentReviewed','licensesReviewed','examplesVerified','capturesVerified','pdfVerified','approvedForPublication'];
const missing = requirements.filter(key => record[key] !== true);
if (missing.length) throw new Error(`Publication prohibited: ${missing.join(', ')}`);

const noteRoot=fileURLToPath(new URL('../data/editorial-notes/',import.meta.url));
function notes(dir,base=dir) {
  if(!existsSync(dir))return [];
  return readdirSync(dir,{withFileTypes:true}).flatMap(entry=>{
    const path=join(dir,entry.name);
    return entry.isDirectory()?notes(path,base):entry.name.endsWith('.md')&&readFileSync(path,'utf8').trim()?[relative(base,path).replaceAll('\\','/')]:[];
  });
}
const en=new Set(notes(join(noteRoot,'en'))),es=new Set(notes(join(noteRoot,'es')));
const missingNotes=[...en].filter(p=>!es.has(p)).concat([...es].filter(p=>!en.has(p)));
if(missingNotes.length)throw Error(`Reference supplement translation missing: ${missingNotes.join(', ')}`);
