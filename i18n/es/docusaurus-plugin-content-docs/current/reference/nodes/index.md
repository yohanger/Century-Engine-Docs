---
title: "Referencia de nodos"
sidebar_position: 1
---

Elige un nodo por su responsabilidad, no por la forma de su icono. Se distinguen registros de compatibilidad y flujos especializados de creación.

## Estructura

| Nodo | Identificador base | Propósito |
| --- | --- | --- |
| [Node](node.md) | `-` | Organiza lógica, señales, scripts e hijos sin transformación espacial. Usa Node3D cuando la jerarquía necesite una posición en el espacio. |
| [Node3D](node3d.md) | `node` | Agrupa objetos bajo una transformación local compartida. El contenedor no crea por sí mismo una malla ni un cuerpo físico. |
| [Scene instance](sceneInstance.md) | `node3d` | Vincula otra escena como subárbol. Edita el contenido vinculado en su escena fuente; los ciclos no son válidos. |
| [Spatial group](group.md) | `node3d` | Agrupación espacial anterior conservada para escenas existentes. Usa Node3D para jerarquías espaciales nuevas o grupos editoriales para organizar. |
| [Marker](marker.md) | `node3d` | Ancla de escena con clave lógica para puntos de NPC, rutas y cámaras. No tiene geometría ni colisión en el juego. |

## Física

| Nodo | Identificador base | Propósito |
| --- | --- | --- |
| [StaticBody3D](staticbody3d.md) | `node3d` | Proporciona un cuerpo físico a geometría inmóvil. Añade un CollisionShape3D compatible. Las fuerzas no desplazan un cuerpo estático como un cuerpo rígido. |
| [RigidBody3D](rigidbody3d.md) | `node3d` | Representa objetos dinámicos afectados por masa, gravedad y fuerzas. Usa formas compatibles; la física controla su movimiento durante el juego. |
| [CharacterBody3D](characterbody3d.md) | `node3d` | Representa el movimiento controlado de personajes, incluyendo velocidad, pendientes y escalones. Necesita una forma compatible y lógica de movimiento, no simulación libre de cuerpo rígido. |
| [Area3D](area3d.md) | `node3d` | Detecta solapamientos físicos con cuerpos y otras áreas mediante señales nativas. Configura la monitorización y máscaras; añade una forma. A diferencia de Trigger, su autoridad es el solapamiento físico. |
| [CollisionShape3D](collisionshape3d.md) | `node3d` | Define la geometría de colisión de un cuerpo o Area3D sin crear otro cuerpo. Requiere un padre físico compatible; una malla triangular se restringe a cuerpos estáticos con malla fuente. |

## Geometría

| Nodo | Identificador base | Propósito |
| --- | --- | --- |
| [Primitive](primitive.md) | `node3d` | Geometría procedural anterior conservada para escenas existentes. Para objetos nuevos usa Mesh3D con Mesh Filter en lugar de crear un nodo Primitive. |
| [Substract](subtract.md) | `node3d` | Define una región de corte para geometría constructiva. Requiere geometría compatible intersectada; el cortador no es geometría sólida del nivel. |
| [Mesh Substract](meshSubtract.md) | `node3d` | Usa una malla como cortador geométrico. Asigna una malla fuente válida y edita dicha fuente para cambiar el corte. |
| [3D model](model.md) | `node3d` | Instancia un recurso de modelo 3D importado. Asigna un modelo válido. Usa Mesh Filter para la autoría unificada con Mesh3D cuando corresponda. |
| [Mesh3D](mesh.md) | `node3d` | Representa geometría 3D editable mediante Mesh Filter, recursos compartidos y materiales. Elige una primitiva o malla importada; la física depende de la colisión y del cuerpo propietario. |
| [Road](road.md) | `node3d` | Crea una superficie de carretera a partir de puntos de control editables. Proporciona una ruta válida y ajusta ancho y recorrido en el editor de carreteras. |

## Renderizado

| Nodo | Identificador base | Propósito |
| --- | --- | --- |
| [Light](light.md) | `node3d` | Ilumina la escena mediante luz directa con energía, sombras y efectos configurables. El alcance y movilidad dependen de la variante y renderer. Hornea iluminación estática cuando el flujo seleccionado lo requiera. |
| [SkyMap](skyMap.md) | `node3d` | Define el cielo y sus fases ambientales, con sincronización celeste opcional. Sky Light es la fuente separada de iluminación ambiental. |
| [Sky Light](skyLight.md) | `node3d` | Proporciona iluminación ambiental desde un cubemap o SkyMap. Selecciona fuente e intensidad; no sustituye las luces directas ni define por sí sola el cielo. |
| [Sphere Reflection Capture](sphereReflectionCapture.md) | `node3d` | Define una región esférica de influencia de reflexión. Configura límites, mezcla y prioridad; la calidad depende del renderer. |
| [Box Reflection Capture](boxReflectionCapture.md) | `node3d` | Define una región rectangular de influencia de reflexión, útil en habitaciones. Configura límites, mezcla y prioridad; no es un colisionador. |
| [Lightmass Importance Volume](lightmassImportanceVolume.md) | `node3d` | Prioriza una región durante la construcción de Lightmass. Afecta el horneado, no emite luz ni bloquea el movimiento. |
| [PostProcessVolume](postvolume.md) | `node3d` | Aplica perfiles de postprocesado con influencia espacial y mezcla. Asigna un perfil y configura su influencia; los efectos dependen del renderer y la vista activa. |
| [Decal](decal.md) | `node3d` | Proyecta una textura sobre superficies para marcas o detalles. Requiere textura y geometría receptora compatible; no es una superficie física independiente. |
| [3D text](text.md) | `node3d` | Muestra texto configurable en el mundo 3D. Define contenido y apariencia; el texto en pantalla pertenece al sistema UI. |
| [Sprite3D](sprite3d.md) | `node3d` | Muestra una imagen plana o lienzo de píxeles en el mundo 3D. Configura textura, lienzo y orientación; no es geometría volumétrica. |
| [VFX 3D](vfx.md) | `node3d` | Emite efectos visuales 3D configurables. Asigna recurso y parámetros, y controla la activación en ejecución; no es un volumen físico sólido. |

## Gameplay

| Nodo | Identificador base | Propósito |
| --- | --- | --- |
| [Spawn](spawn.md) | `node3d` | Representa un punto de aparición consumido por el sistema correspondiente, no un controlador de personaje. Se conserva para leer proyectos existentes; no se ofrece para nuevas altas. |
| [Camera](camera.md) | `node3d` | Define un punto de vista y una proyección para gameplay o cinemáticas. El sistema de cámaras selecciona la cámara activa; una cámara no mueve personajes por sí sola. |
| [Camera Shake Base](cameraShake.md) | `node3d` | Configura la sacudida de cámara y su influencia espacial. Requiere cámara y flujo de activación o efecto correspondiente; no sustituye a la cámara. |
| [Trigger](trigger.md) | `node3d` | Ejecuta acciones configuradas al cumplirse condiciones espaciales como entrar, salir o mirar. Configura región, condiciones y acciones; está orientado al gameplay y no equivale a Area3D. |
| [Navigation](navigation.md) | `node3d` | Hornea muestras transitables y rutas en una región delimitada. Requiere geometría de colisión o terreno apropiados. Hornea nuevamente al cambiar las entradas; la vista verde es un NavGrid muestreado, no una malla continua exacta. |
| [Event](event.md) | `node3d` | Define una entidad de gameplay con páginas, gráficos, condiciones y comandos. Configura condiciones y disparadores; el gráfico por sí solo no ejecuta el evento. |
| [Gameplay Object](gameplayObject.md) | `node3d` | Representa un objeto interactuable asociado a registros de datos configurados. Selecciona el registro y configura la interacción; no es un nodo genérico de física o renderizado. |
| [Critter cluster](critters.md) | `node3d` | Distribuye pequeños animales visuales con movimiento y distribución configurables. No sustituye un controlador general CharacterBody3D. |
| [NPC](npc.md) | `node3d` | Vincula una ficha de Database con un cuerpo de la escena, sus puntos y su batiente. Es un controlador de agente, no el personaje visible: asigna el cuerpo que gobierna. |
| [Smart Object](smartObject.md) | `node3d` | Objeto del mundo que anuncia a los agentes sus slots de interacción. Las reservas las concede el runtime. |

## Animación

| Nodo | Identificador base | Propósito |
| --- | --- | --- |
| [AnimationTree](animationtree.md) | `mesh` | Especializa Mesh3D para controlar animación mediante grafos de estados y recursos de mezcla. Asigna malla, clips y recurso AnimationTree compatibles; las transiciones requieren parámetros configurados. |

## Entorno

| Nodo | Identificador base | Propósito |
| --- | --- | --- |
| [Water](water.md) | `node3d` | Representa superficies de agua: gotero, océano, lago, estanque, río o charco. Configura forma y parámetros; una superficie no es un recipiente FluidContainer3D. |
| [Fluid container](fluidcontainer3d.md) | `node3d` | Representa un recipiente y su contenido líquido. Configura dimensiones y volumen de llenado; se destina a líquido contenido, no a océanos ni agua de terreno. |
| [Terrain](terrain.md) | `node` | Crea y edita relieve mediante las herramientas de terreno. El nodo aporta identidad al árbol; el renderer pertenece a la autoridad de terreno. Respeta resolución y límites de piezas. |
| [Nature](nature.md) | `node3d` | Coloca vegetación procedural individual o rocas. Elige una variante y configura viento o sombras según soporte. Es distinto del follaje pintado en terreno. |
| [Cloud](cloud.md) | `node3d` | Dibuja un único cielo de nubes con volumen, movido por el viento común de la escena, con rayos solo en tormenta. Se dibuja sobre SkyMap y no lo sustituye; la posición del nodo no influye. |

## Audio

| Nodo | Identificador base | Propósito |
| --- | --- | --- |
| [Audio source](audio.md) | `node3d` | Reproduce clips mediante fuentes espaciales o audio UI no espacial. Asigna un clip válido y configura reproducción; la atenuación por distancia corresponde al modo espacial. |

## Interfaz

| Nodo | Identificador base | Propósito |
| --- | --- | --- |
| [Canvas (Sprite2D)](canvas.md) | `node3d` | Presenta una interfaz con resolución de referencia y orden de presentación. Configura contenido y presentación UI; no es malla física ni disparador. |
| [Widget](widget.md) | `node3d` | Presenta uno o varios recursos Widget reutilizables en pantalla o mundo. Añade una entrada con recurso .widget y configura cámara, espacio de presentación y entrada. |
| [Sprite2D](sprite2d.md) | `node3d` | Muestra una imagen en pantalla o un lienzo de píxeles editable. Proporciona textura o contenido; usa Sprite3D para una imagen en el mundo. |

## Red

| Nodo | Identificador base | Propósito |
| --- | --- | --- |
| [Network Spawner](networkSpawner.md) | `node3d` | Declara los prefabs replicables y el límite de instancias del contenedor destino. |
| [Network Synchronizer](networkSynchronizer.md) | `node3d` | Declara los campos replicables de su objeto raíz mediante un recurso ReplicationConfig. |
