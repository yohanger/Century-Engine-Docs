---
title: "Orientarse en el editor"
sidebar_position: 3
---

Al abrir un proyecto aparece la ventana principal del editor. Durante la construcción de un nivel trabajarás principalmente con el Viewport, el árbol de la escena y el Inspector. La figura siguiente permite localizar estas áreas en la distribución inicial de escritorio. Los paneles son acoplables: una distribución guardada puede ser distinta.

![Figura 1. El editor con el proyecto de ejemplo abierto: herramientas a la izquierda, vista en el centro, Escena e Inspector a la derecha y Proyecto abajo.](/img/editor-workspace-es.png)

## Leer el espacio de trabajo

**1. Barra de menús.** File y Edit agrupan operaciones de documentos; Create permite acceder a las herramientas de creación; Game y Scripting reúnen las herramientas de juego y código. Window permite acceder a las herramientas del espacio de trabajo.

**2. Barra de herramientas y controles de vista.** Aquí eliges la herramienta activa y la distribución de vistas. El manipulador de transformación actúa sobre el objeto seleccionado; cambiar la cámara del Viewport no equivale a mover una Camera3D de la escena.

**3. Viewport.** Es la vista del nivel. La cuadrícula y los ejes espaciales de colores ayudan a localizar el origen del mundo. Los marcadores y las guías de colisión permiten seleccionar e inspeccionar objetos; no forman parte de los gráficos exportados.

**4. Scene.** El panel Scene contiene la jerarquía. La sangría indica una relación padre-hijo. Selecciona una fila para trabajar sobre ese objeto, o expande un padre para ver sus descendientes. Cambiar un hijo de padre modifica su relación con la jerarquía.

**5. Inspector.** El Inspector sigue la selección actual. Muestra las propiedades del nodo o recurso seleccionado. Dos nodos del mismo tipo pueden tener valores diferentes.

**6. Project y Console.** Project es el explorador de recursos y documentos, como mallas, materiales, scripts y widgets. Console contiene mensajes y diagnósticos. Comparten la región inferior en la distribución inicial; cambia la pestaña activa para alternar las herramientas.

## Ejercicio: seleccionar, inspeccionar, modificar

Abre un proyecto First Person. Localiza la raíz del jugador en Scene y selecciónala. Observa el Inspector antes de cambiar nada. Expande el jugador y selecciona su hijo Camera3D; ahora el Inspector muestra las propiedades de la cámara en lugar de las del cuerpo. Selecciona la luz direccional desde el árbol. Observa sus propiedades de transformación e iluminación. Vuelve a la raíz del jugador. Así cooperan el árbol, la selección y el Inspector.

Cuando desplazas un panel desde su cabecera estás editando el espacio de trabajo, no el juego. Si falta algún panel, utiliza Window para localizarlo o restaura la distribución predeterminada. La figura 1 muestra la distribución predeterminada con un proyecto abierto, no todas las configuraciones posibles.

Continúa con [tu primera escena](first-scene.md). Para las herramientas especializadas consulta [Widget Designer](../editor/widgets.md), [Blueprint](../editor/blueprint.md) y [Event Editor](../editor/events.md).
