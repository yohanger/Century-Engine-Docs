---
title: "Orden de ejecución y ciclo de vida"
sidebar_position: 3
---

## Por qué importa el orden de ejecución

Imagina una puerta que se abre al completar un diálogo. El evento modifica el estado del juego, pero la puerta también puede tener una animación, una forma de colisión y un script. Saber qué sistema se ejecuta primero permite determinar cuándo estará disponible el nuevo estado y evita que dos sistemas intenten controlar la misma propiedad sin conocer sus responsabilidades.

Century distingue el ciclo de vida de una escena, la actualización de gameplay por fotograma y los intervalos fijos de simulación física. Estas actividades no son equivalentes: un fotograma puede contener cero, uno o varios pasos físicos. El siguiente orden describe la implementación de la revisión inspeccionada; no convierte cada llamada interna en una API pública estable.

## Preparación de la sesión

Durante la inicialización, después de preparar los servicios pertinentes, Play carga los scripts cuya ejecución no es `node`. Antes de activar el ciclo de vida de nodos reconcilia las páginas de Events: sus páginas y cuerpos deben estar preparados antes de los callbacks iniciales. Si la reconciliación no se estabiliza, la inicialización falla explícitamente.

A continuación se conecta el runtime de scripts de nodo y el predicado de activación al ciclo de vida, se marca la disponibilidad de señales de escena y se inicia dicho ciclo. El audio reinicia sus fuentes para permitir reproducción automática después de publicar y conectar los métodos de los scripts. Si la sesión sigue activa, se emite `start` y, posteriormente, `scene`; se espera la resolución de cada emisión y se comprueba si se solicitó finalizar Play. Tras estos callbacks se reconcilian nuevamente las páginas. Este orden describe esa parte de `_start`, no la totalidad de la inicialización del motor.

## Ciclo de vida de los nodos

Un nodo almacenado en un proyecto no equivale necesariamente a un nodo activo. El ciclo de vida utiliza la representación ya montada en `SceneGraph`, el árbol validado y la activación efectiva. Durante la edición el ciclo de vida permanece inactivo.

Al iniciar o sincronizar el ciclo se determina qué nodos montados están activos. Los padres preceden a sus descendientes en el orden de recorrido. Antes de emitir las primeras señales de entrada, se preparan los scripts de todos los nuevos nodos. Esto permite establecer las conexiones persistentes de `tree_entered` antes de su primera emisión.

![El script del ejemplo en la ventana Código. La lista lateral muestra sus callbacks del ciclo de vida, como _ready y _process.](/img/script-editor-es.png)

1. Preparar scripts de los nuevos nodos.
2. Sincronizar conexiones de `tree_entered`.
3. Ejecutar `_enter_tree` y emitir `tree_entered` para cada nuevo nodo, con padres antes que descendientes.
4. Sincronizar las restantes conexiones, incluyendo métodos publicados durante la entrada.
5. Ejecutar `_ready` y emitir `ready` inmediatamente después del callback, con descendientes antes que padres, solo cuando corresponde a una nueva preparación.
6. Reconstruir los registros de procesamiento periódico y reintentar conexiones sin volver a emitir `ready`.

### Qué callback utilizar

| Callback | Responsabilidad y momento |
| --- | --- |
| `_enter_tree` | Entrada al árbol activo. Un padre puede entrar antes que sus hijos. |
| `_ready` | Preparación posterior a la entrada. Los descendientes se preparan antes que sus padres. |
| `_process` | Trabajo periódico del nodo en el paso de simulación asociado a un fotograma. |
| `_physics_process` | Trabajo periódico dentro de cada intervalo fijo de física, antes del paso Jolt. |
| `_exit_tree` | Salida del árbol, mientras el script todavía participa en el ciclo de salida. |

Los callbacks anteriores están reconocidos por `NodeScriptRuntime`. Los registros de procesamiento incluyen únicamente nodos con trabajo nativo o callbacks de script correspondientes. No se reconstruyen en cada fotograma. Se omite el procesamiento cuando el ciclo está inactivo o el intervalo recibido no es finito o es negativo. Si una sincronización cambia la versión de despacho durante el recorrido, se detiene ese recorrido; por tanto, no se debe asumir que todos los callbacks restantes se ejecutarán en el mismo despacho.

### Reorganización y salida

El cambio de padre, identidad de objeto, tipo o lista de scripts puede provocar una salida y nueva entrada. Cuando cambia un padre, su subárbol también se incorpora al conjunto afectado. La salida se realiza en orden inverso al recorrido de entrada. El mecanismo ejecuta el callback de salida, emite `tree_exiting`, elimina la pertenencia lógica y emite `tree_exited` antes de completar el desmontaje del script.

Al cambiar únicamente la pertenencia jerárquica de un objeto conservado, no se elimina necesariamente su marca de preparación; por ello no se debe utilizar `_ready` como notificación universal de reparentado. La eliminación real del nodo o el cambio de identidad, tipo o lista de scripts invalida la marca de preparación según la rama de sincronización correspondiente. Al finalizar la sesión, se recorren los nodos en orden inverso y se limpian los registros de entrada, preparación y procesamiento.

## Orden por fotograma

El callback del viewport invoca `GameRuntime.frame(dt)` mientras no haya una finalización en curso o un fallo de fotograma registrado. `dt` representa el intervalo que recibe esa llamada. Si Play no está activo, retorna sin simular. Durante la transición de escena, restauración física o inicialización previa a la disponibilidad de señales, el procesamiento ordinario se omite.

![El ejemplo en marcha en el Modo de juego. La secuencia siguiente se ejecuta en cada uno de estos fotogramas.](/img/play-mode-es.png)

El fotograma restaura primero el desplazamiento visual de Camera Shake, de modo que los sistemas de juego trabajen sobre la pose sin esa perturbación. Actualiza el aspecto de cámara, sincroniza el documento de entrada y foco cuando corresponde, procesa la entrada y sincroniza los propietarios de widgets y la interfaz cuando existe una sesión de juego.

### Paso de simulación y paso físico

En el camino ordinario, la simulación avanza si el juego no está pausado, la interfaz no solicita detener la simulación y no se está restaurando la física. El paso manual constituye una excepción explícita a la condición ordinaria. La película tiene una rama separada de paso fijo de 60 Hz; no debe confundirse con la configuración física normal del juego.

El camino normal limita el intervalo del fotograma a 0,05 segundos y acumula tiempo para ejecutar un número entero de intervalos físicos. La duración `fdt` procede de la configuración física. El acumulador conserva el resto para el siguiente fotograma y calcula un factor de interpolación limitado entre 0 y 1. Un paso manual usa un intervalo de 1/60 segundos.

Por ejemplo, con un intervalo físico de 1/60 segundos, un fotograma de aproximadamente 1/120 segundos puede producir cero pasos físicos; uno de aproximadamente 1/30 segundos puede producir dos, según el resto acumulado. No son mediciones de rendimiento: ilustran el funcionamiento del acumulador.

Dentro de `_simStep`, el orden observado es:

| Fase | Orden de llamadas y responsabilidad |
| --- | --- |
| Preparación | Temporizadores, Timeline, sincronización de sus brushes, `game.update`, procesamiento periódico de nodos. |
| Presentación lógica | Escritura progresiva de diálogo y título de nivel, si existen. |
| Física (0..n veces) | Sincronización de pose/desplazamiento de fluidos, paso del agua si corresponde, `game.fixedUpdate`, procesamiento físico de nodos, preparación de muestras de movimiento, velocidad de Events, paso Jolt y resolución de muestras/saltos. |
| Sistemas | Perfiles, luces, animación y sincronización de Navigation. |
| Events y entrada | Actualización de Events y disparadores de entrada. |
| Mundo | Actualización de cuerpos, publicación periódica de superficie de agua si procede, renderización lógica de líquidos, efectos de agua y percepción. |
| Finalización del paso | `game.lateUpdate` y mantenimiento del control final de cuerpos horneados por Timeline. |

Los fluidos se actualizan antes de los consumidores físicos del mismo paso; las aportaciones solicitadas durante `fixedUpdate` se aplican en el paso siguiente según el comentario de implementación. La física de Jolt se solicita una vez por intervalo fijo, incluso cuando no hay un personaje controlado, si existe un mundo físico.

### Después de la simulación

El fotograma todavía realiza trabajo fuera de `_simStep`: callback de película (cuando existe), cámara, audio, volúmenes de perfiles, interacción, indicadores, acciones mantenidas, widgets espaciales, LOD y actualización de streaming cuando se alcanza el intervalo correspondiente. El desplazamiento visual de Camera Shake se aplica después de estos sistemas y, al final, se capturan recursos de scripts. La pausa del paso de simulación no equivale a suprimir todos los trabajos del fotograma. Cada consumidor puede añadir sus propias condiciones de actualización.

## Consideraciones para scripts y gameplay

- Utiliza callbacks periódicos para responsabilidades que realmente deban actualizarse periódicamente. No supongas que un paso de física equivale a un fotograma renderizado.
- No uses el orden de presentación visual como prueba de que ya se ha actualizado la lógica de juego.
- Distingue el control de Timeline sobre cuerpos horneados de la actualización física general.
- No deduzcas la prioridad interna de dos operaciones de Events únicamente a partir de la posición de `_events` en el fotograma. Esa prioridad depende de su scheduler y de los disparadores correspondientes.

## Fallos y finalización

Si la ejecución de `frame` lanza una excepción, el wrapper del viewport registra el fallo y solicita finalizar Play. Si la recuperación falla, el error permanece registrado. Al finalizar Play se cierra el streaming, se detiene el ciclo de vida de los nodos antes de invalidar referencias de sesión, se limpian las representaciones de runtime, se cierran salidas, se retiran entradas y se reinician Timeline, cámaras y animaciones. Después se cancelan ejecuciones del juego, se finalizan recursos de física, agua y audio, y se limpian las presentaciones y recursos importados. El desmontaje completo y sus rutas de error requieren contrastar todos sus consumidores antes de documentar garantías de recuperación.
