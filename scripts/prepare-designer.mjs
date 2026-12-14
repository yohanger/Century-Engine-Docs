// @author: ArielByx
// Fecha: 13/12/2026
// Descripcion del archivo: Copia el paquete fijado del CMS a la distribución estática.
import {cpSync,existsSync,mkdirSync,readFileSync,rmSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';
const root=fileURLToPath(new URL('..',import.meta.url));
const packageDir=resolve(root,'node_modules/@sveltia/cms');
const vendorDir=resolve(root,'static/designer/vendor');
const expected=JSON.parse(readFileSync(resolve(root,'package.json'),'utf8')).devDependencies['@sveltia/cms'];
const installed=JSON.parse(readFileSync(resolve(packageDir,'package.json'),'utf8')).version;
const dist=resolve(packageDir,'dist');
if(installed!==expected||!existsSync(resolve(dist,'sveltia-cms.js')))throw Error('Unexpected Sveltia package version or entry point');
// Copy the distribution as a unit: dynamically loaded chunks remain adjacent.
rmSync(vendorDir,{recursive:true,force:true});
mkdirSync(vendorDir,{recursive:true});
cpSync(dist,vendorDir,{recursive:true});
console.log(`Designer runtime ${installed} copied from the installed package.`);
