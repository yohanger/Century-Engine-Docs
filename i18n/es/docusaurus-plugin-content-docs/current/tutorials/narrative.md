---
title: "Tu primer videojuego narrativo"
sidebar_position: 2
---

El proyecto descargable contiene un juego pequeño en primera persona de autoría original y todos los recursos del ejercicio. Es independiente de la plantilla First Person integrada: incluye un Player.js compacto para estudiar la API pública. Century proporciona diálogo nativo, física, entrada y ejecución.

[Descargar el proyecto en español](/downloads/First-Narrative-1.0.0-ES.lfproj).

![La sala del ejemplo desde arriba: nota en la mesa izquierda, llave en la derecha, puerta y marcador de salida.](/img/room-plan-es.png)

## 1. Abre el proyecto

Desde el Editor usa File > Open Project (.lfproj) o Ctrl+O. Selecciona el archivo descargado, abre Room e inspecciona Scene. Player es un CharacterBody3D con cápsula, cámara y nodo HUD. Suelo y paredes tienen un padre StaticBody3D, caja de colisión e hijo Mesh3D. World Settings referencia Room.gamemanager. Guarda una copia de trabajo antes de editar.

Pulsa F5 para entrar en Play. WASD mueve, el ratón gira la vista, E interactúa, F6 guarda la ranura 1 y F7 la carga. Las teclas pertenecen a Input Map, no a los atajos del editor. Pulsa dentro de la vista de juego si la captura del puntero necesita foco.

## 2. Comprende la escena y el estado

Acércate a la mesa izquierda e interactúa con note-event. Antes de recoger la llave de latón, prueba door-event en el acceso norte. La primera página muestra un mensaje de bloqueo. Interactúa con key-event cerca de la mesa derecha: añade el objeto 1 y activa Self Switch A. Su segunda página requiere A y no vuelve a entregar el objeto. La última página elegible tiene prioridad.

Database contiene tres interruptores: nota leída, salida abierta y ejercicio completado. El inventario conserva la llave. La llave no se consume al abrir. El marcador y el texto son presentación, no prueba del progreso.

## 3. Abre la puerta e inspecciona Timeline

La página 2 de door-event requiere el objeto 1. Reproduce Open door durante un segundo, espera, activa el interruptor 2 y muestra el mensaje de éxito. Timeline anima la posición de door-panel de [0,1.05,0] a [0,3.85,0] en el espacio de su padre. No mueve el StaticBody3D. Player.js reconcilia el estado de puerta con el interruptor 2, fija la posición absoluta final y desactiva door-shape. Es deliberado: el estado lógico, el visible y la colisión deben coincidir tras cargar una partida. La página 3 requiere el interruptor 2 y no repite la animación.

El marcador verde está después de la puerta. Interactúa con exit-event para finalizar.

## 4. Sigue una señal hacia Blueprint

Abre Assets/UI/Status.widget. El HUD contiene CanvasPanel, TextBlock de estado y la leyenda de controles. En Event Graph, event.signal escucha tutorial.status. Conecta data a convert.string value; conecta result a widget.set:text:string value. Un widget.reference que apunta a status proporciona target. Conecta then a in para ejecutar. Events emite mensajes de estado; Player.js también reconcilia el estado tras cargar. El grafo solo cambia la presentación.

Chime.wav es un sonido PCM corto sintetizado y original, reproducido por el evento de llave. No se distribuyen recursos externos ni código privado del motor.

![Blueprint del widget Status del ejemplo.](/img/widget-blueprint-es.png)

## 5. Valida y exporta

Guarda antes de recoger la llave, recógela, abre la puerta y carga la ranura anterior. La llave debe regresar, la puerta cerrar y bloquear de nuevo, y el HUD mostrar el objetivo restaurado. Repite con un punto posterior a la apertura. Sigue [exportación del juego](../distribution/game.md) y [pruebas del juego](validation.md).

Los archivos pasaron comprobaciones estáticas de ZIP, recursos, conexiones de grafo y sintaxis JavaScript, incluidas pruebas negativas. No se han abierto ni jugado en Century en el entorno de preparación documental. La importación nativa, física, interfaz y ejecución exportada requieren QA de runtime antes de publicar.
