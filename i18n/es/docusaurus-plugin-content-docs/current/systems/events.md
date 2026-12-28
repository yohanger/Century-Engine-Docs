---
title: "Century Events"
sidebar_position: 2
---

## Events como lógica narrativa

Un Event combina páginas, condiciones, disparadores y comandos. Su representación gráfica no ejecuta una página por sí sola. Las condiciones determinan elegibilidad; los disparadores determinan si puede comenzar la ejecución. Utiliza interruptores para estados discretos, variables para valores y auto-interruptores para estados asociados a un evento.

![El evento de la llave del ejemplo en el Editor de eventos.](/img/event-editor-es.png)

| Disparador | Elegibilidad según las políticas inspeccionadas |
| --- | --- |
| Automático | Página disponible y sin ejecución de primer plano ocupando el turno. |
| Paralelo | Página disponible y no ejecutándose ya. |
| Señal | Página disponible, sin ejecución y nombre de señal coincidente (sin espacios extremos ni distinción de mayúsculas). |
| Entrada | Página disponible, entrada válida y requisito de mirada satisfecho. |
| Acción | Página disponible, origen habilitado, dentro del alcance y requisito de mirada satisfecho. |

Una página no está disponible si fue borrada, deshabilitada, sostenida, almacenada o no está habilitada. Los contactos de mirada y toque también consideran la duración de mirada y condiciones espaciales. Las condiciones incluyen interruptores, comparaciones numéricas de variables, auto-interruptores, posesión de objetos y actores, y expresiones de script. Los errores de expresiones de página se reportan y la condición resulta falsa.

## Compilación y ejecución cooperativa

Las listas editables se compilan en programas inmutables. Las instrucciones utilizan opcodes numéricos y referencias a un conjunto de constantes; la información de origen identifica el comando de autoría. La VM ejecuta instrucciones lógicas y delega operaciones del mundo al host. Una espera u operación del host puede suspender una ejecución mientras otros contextos avanzan.

El presupuesto de instrucciones se renueva en cada tick de la VM. No es un sandbox de seguridad JavaScript: no puede interrumpir código síncrono arbitrario del proyecto. La cancelación invalida las continuaciones pendientes; las operaciones externas deben cooperar para detenerse.

El presupuesto predeterminado de la VM Events es 2048 instrucciones. La inspección y los puntos de interrupción son programáticos; no implican un depurador visual. Compilar correctamente no prueba el efecto de un comando sobre una escena física concreta.

## Diseño de ejemplo: una puerta cerrada

Utiliza un interruptor para representar si se obtuvo la llave. Un evento de acción puede elegir entre mostrar un mensaje e iniciar la animación de la puerta. Si la animación debe terminar antes de la acción siguiente, utiliza la opción de espera del comando cuando sea compatible. Mantén coherentes la puerta visual y su colisionador mediante el sistema físico; no supongas que ocultar la malla desactiva la colisión.

Este ejemplo describe el diseño, no un proyecto de prueba ejecutado. Consulta la [referencia de comandos](../reference/events/index.md) para conocer identificadores y parámetros, y el [capítulo de ejecución](../fundamentals/execution-order.md) para conocer la actualización temporal.
