---
title: "Crear modelos, texturas y shaders con Claude"
sidebar_position: 7
---

La ventana **Blender MCP** crea contenido a partir de una descripción y lo deja en tu proyecto. Ábrela en **Juego → Crear modelos, texturas y shaders (Blender MCP)…**. Solo está disponible en el editor de escritorio.

![Ventana Blender MCP antes de empezar una conversación.](/img/blender-window-es.png)

| Puedes pedir | Se guarda en |
| --- | --- |
| Modelos, con piezas móviles y animaciones | `Assets/Models/Blender` y la escena |
| Texturas, imágenes con transparencia y cielos | `Assets/Textures` y `Assets/Materials` |
| Shaders de superficie | `Assets/Shaders` y `Assets/Materials` |

Los modelos necesitan **Blender** instalado. Si Century no lo encuentra, elige su ubicación en Ajustes. Las texturas y los shaders los dibuja el propio editor.

## Dos formas de usarla

**Desde la ventana.** Necesita tu clave de la API de Claude, que se añade en Ajustes. La clave se guarda cifrada en tu equipo, fuera del proyecto. Cada petición envía a Anthropic tu texto, las imágenes de referencia y vistas del modelo, y se cobra a esa clave.

**Desde Claude Desktop u otro cliente MCP.** No necesita clave en Century:

1. En Ajustes, abre **Usarlo desde otro cliente MCP** y pulsa **Copiar configuración**.
2. Pégala en la configuración de servidores MCP de tu cliente y reinícialo si lo pide.
3. Mantén abierta la ventana Blender MCP mientras trabajas. Si está cerrada, las texturas y los shaders no se pueden dibujar y la herramienta te pide abrirla.

## Pedir, revisar y corregir

Describe el objeto, sus medidas y su uso. Puedes adjuntar hasta 16 imágenes; un vídeo aporta hasta 8 fotogramas. El visor muestra el resultado con la misma navegación que el editor.

Para corregir, sigue en la misma conversación: una versión nueva con el mismo nombre sustituye a la anterior en la escena y conserva su posición. Cada corrección de un modelo crea otro archivo GLB; borra los que no necesites. Los chats se guardan en los datos del editor, no en el proyecto ni en el juego.

Pide las animaciones junto con el modelo («una nevera con la puerta que se abre»). Después reprodúcelas por su nombre:

```js
node.playAnimation('Abrir')
```

No se pueden añadir animaciones a un GLB ajeno. Cada guion de Blender tiene un límite de 180 segundos y solo puede modelar: no accede a archivos, red ni programas.

> **Sin verificar.** La conexión se ha probado con un cliente MCP de prueba, no dentro de Claude Desktop. Las peticiones con clave se han probado con respuestas simuladas, no con la API real.
