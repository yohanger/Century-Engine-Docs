# Century Documentation Designer

El Designer es la herramienta de edición del portal, accesible desde la barra superior o desde `/Century-Engine-Docs/designer/`. Está integrado en las fuentes de Docusaurus mediante Sveltia CMS, fijado en `package.json`. No es una base de datos ni un segundo manual.

## Trabajar con los capítulos

1. Abra Designer desde el portal. Seleccione la colección EN o ES y el capítulo.
2. Edite el título, la posición en la navegación y el contenido. El modo visual permite formatear textos, listas, tablas, enlaces, código e insertar imágenes; el modo Markdown conserva el control de la sintaxis técnica. La vista previa del CMS no reproduce exactamente el tema de Docusaurus.
3. Inserte imágenes con texto alternativo descriptivo. Los archivos se guardan en `static/img/` y se enlazan como `/img/nombre.png`. Para un pie de figura, utilice un párrafo de Markdown debajo de la imagen, no HTML. Revise permisos, revisión de Century y privacidad antes de subir una captura. No sustituya una captura real por un esquema no identificado.
4. Guarde el borrador. El flujo editorial crea una rama y un pull request; revise la diferencia, complete la traducción cuando corresponda y compruebe la validación de GitHub Actions. La publicación directa desde el CMS está desactivada; fusione el PR revisado en GitHub. El despliegue de Pages se inicia manualmente con la edición `preview` (revisión pública identificada) u `official` (exige la aprobación editorial existente).
5. Regenere las ediciones PDF desde las fuentes Markdown tras la revisión. La misma imagen y su descripción aparecen en el manual. La revisión de contenido y de PDF debe renovarse para la nueva edición; guardar una entrada no certifica esos resultados.

## Autenticación remota

El backend está limitado por configuración a `yohanger/Century-Engine-Docs`, rama `main`. Use únicamente un **fine-grained personal access token** de GitHub con alcance al repositorio documental y permisos Contents (Read and write), Pull requests (Read and write) y Metadata (Read, implícito). No otorgue acceso al motor privado. No incluya el token en archivos, comandos, chats ni configuraciones públicas. El CMS almacena la credencial en el navegador según su implementación; use una sesión personal de confianza, cierre sesión al terminar y revoque el token si se compromete. No se habilita open authoring ni OAuth sin infraestructura de autenticación. Consulte https://sveltiacms.app/docs/backends/github y https://sveltiacms.app/docs/workflows/editorial.

## Autoridad de contenido y límites

La configuración se genera desde los archivos editoriales y referencias existentes en `docs/` e `i18n/es/docusaurus-plugin-content-docs/current/`. El título puede cambiar sin renombrar el archivo. Las notas complementarias de referencias se crean bajo demanda, sin archivos vacíos precreados. La colección ofrece edición de capítulos existentes; las nuevas páginas se incorporan como pares EN/ES con el mismo identificador de archivo y enlaces desde sus índices. El generador las incorpora al siguiente build. Las referencias técnicas `reference/` conservan su definición bajo `data/` y los generadores. Para cada una, Designer ofrece una entrada de notas en su colección EN/ES. Puede añadir imágenes, ejemplos y explicaciones a cualquier referencia: las notas se guardan en `data/editorial-notes/<idioma>/reference/…` y se incorporan al artículo antes de generar la web o el PDF. Las notas vacías no crean secciones; la edición no modifica firmas ni valores generados. Para publicar, complete las notas equivalentes en los dos idiomas. No cambie la identidad del recurso ni el slug de inicio.

El editor usa Markdown compatible con ambos productos. No inserte HTML/MDX arbitrario. Use `raw` para bloques técnicos o si una conversión visual altera su significado. Revise las diferencias de formato y compruebe `npm run verify`. El CMS no concede permisos que el usuario no tenga en GitHub. El acceso a la URL no es una autorización para escribir.

## Uso local

`npm run start` prepara la configuración y copia la distribución de la dependencia fijada a `static/designer/vendor/` (ignorada por Git). El Designer se abre en la misma ruta base de Docusaurus. Sveltia ofrece edición de una carpeta local en navegadores compatibles con File System Access API. Para verificar el flujo remoto se requiere un repositorio documental existente y una cuenta con los permisos anteriores. No es necesario abrir el repositorio privado del motor. La compilación bilingüe anterior pasó; las pruebas de navegador/autenticación y el despliegue de la nueva configuración permanecen pendientes de evidencia. Revise las vulnerabilidades de dependencias antes de introducir credenciales en el Designer remoto.

## Publicación inicial

El repositorio documental ya existe en GitHub y contiene el portal. La edición Preview está autorizada para revisión; no equivale a la aprobación de la versión oficial. No suba `AUDIT`, `CONTINUITY`, los respaldos internos, el Ledger, ni el inventario productivo. El workflow usa el lockfile comprometido y conserva las barreras de `data/publication.json` para la edición oficial. En Settings → Pages debe estar seleccionado GitHub Actions. En Actions → Documentation validation and publication → Run workflow seleccione `main` y `preview` para desplegar la revisión con su aviso permanente. No cambie los indicadores de aceptación para evitar las comprobaciones.
