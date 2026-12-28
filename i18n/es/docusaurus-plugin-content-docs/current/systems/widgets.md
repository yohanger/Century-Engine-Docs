---
title: "Century Widgets"
sidebar_position: 3
---

![Preajustes de anclaje del control seleccionado en Detalles.](/img/widget-anchors-es.png)

## Recurso e instancia

Un recurso `.widget` describe un árbol de controles. Un nodo Widget presenta recursos mediante entradas; cada presentación tiene su propia instancia de ejecución. El recurso no es un nodo de escena por sí mismo. Esta distinción importa al referenciar un control desde Blueprint o cambiar la visibilidad de una instancia.

El recurso predeterminado tiene una raíz CanvasPanel, resolución de diseño 1280 × 720, escalado fit, escala 1 y márgenes de zona segura en cero. Los controles contenedores organizan otros controles; los controles hoja no aceptan hijos. Consulta la [referencia de controles](../reference/widgets/index.md).

## Autoridad del layout

Un slot describe cómo un padre organiza a un hijo. Los anchors de Canvas son coordenadas normalizadas entre 0 y 1; los offsets describen colocación o dimensiones según la configuración de anchors. La alineación y auto-size modifican el resultado. Las dimensiones fijas de un slot Canvas sin auto-size pertenecen al slot, no a un campo width competidor en el hijo. Los paneles pueden controlar el tamaño final; cambiar el ancho deseado del hijo no siempre permite redimensionarlo.

HorizontalBox y VerticalBox pueden utilizar slots auto o fill con pesos. GridPanel utiliza filas, columnas y extensiones; UniformGridPanel fija las extensiones en uno. La raíz y el layout padre determinan el rectángulo resultante.

## Presentación en gameplay

Los nodos Widget admiten presentación en pantalla y en el mundo. Las entradas tienen identidades estables, referencias de recursos, selección de cámara, visibilidad, opacidad, modo de entrada y ajustes de pausa. La entrada predeterminada no es interactiva, utiliza entrada de juego y no pausa. La superficie mundial tiene por defecto resolución de dibujo 1024 × 576, tamaño mundial 1,6 × 0,9, pivote centrado, una cara y distancia de interacción 5. El modelo normaliza dimensiones, pero la visibilidad y elegibilidad de entrada en ejecución dependen del host.

Los modos de cámara seleccionan presentación activa, específica o global. Un recurso puede existir sin ser visible en la cámara actual. Una instancia puede destruirse mientras su recurso continúa disponible.

## Ejemplo de layout

Para un menú que deba permanecer centrado, coloca un contenedor dentro de CanvasPanel raíz y configura anchors y alineación según su posición. Utiliza VerticalBox para organizar botones en lugar de posicionar cada botón independientemente. Comprueba el layout final en varias resoluciones. Es un ejemplo de diseño, no un proyecto validado.

Utiliza [Blueprint](blueprint.md) para conectar un evento de control con su comportamiento sin confundir la definición del recurso con una instancia.

## Esquinas y puntero

`corners` indica qué lados usan `borderRadius`: `all`, `top`, `bottom`, `left` o `right`. Con `clip` activado, el contenido también se recorta con esa forma. `hoverBackground` define el fondo al pasar el puntero.

Los roles de presentación incluyen `gameOver` (fin de partida), `phoneNotification` (notificación del móvil) y `book` (libro). Consulta [Móvil y PC del juego](devices.md).
