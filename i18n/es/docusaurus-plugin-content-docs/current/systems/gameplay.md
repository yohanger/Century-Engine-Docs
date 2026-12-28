---
title: "Gameplay en primera persona y navegación"
sidebar_position: 6
---

La plantilla First Person utiliza un prefab ordinario con CharacterBody3D como raíz. CollisionShape3D, Camera3D y Widget de pantalla son hijos directos. El cuerpo físico es la raíz que se desplaza, no un envoltorio visual separado que permanece inmóvil. Los scripts identifican la cámara hija mediante su tipo, no por un nombre concreto.

![El ejemplo en marcha en el Modo de juego.](/img/play-mode-es.png)

HUD, Crosshair, Interaction Prompt y Held Actions son entradas de presentación asociadas a la cámara del jugador. Las entradas de cámara específica tienen prioridad sobre activa y luego global. Las entradas iniciales del jugador no capturan entrada ni pausan la simulación. Los proyectos existentes conservan sus recursos de autoría; abrir un proyecto no sustituye automáticamente su prefab de jugador.

Los proyectos Empty comienzan con acciones Input Map sin asignaciones. Los scripts FPS utilizan acciones con nombre como `move_forward`, `move_back`, `move_left`, `move_right`, `run`, `jump`, `crouch`, `interact`, `drop` y `throw`. Una acción sin binding no es un defecto de movimiento físico. Comprueba asignaciones, foco, captura de entrada, cámara y cuerpo activo al diagnosticar movimiento.

## Navegación

Navigation hornea muestras dentro de una región utilizando geometría adecuada e información física. La vista verde representa celdas NavGrid muestreadas, no una malla continua Recast. Pulsar `P` sin modificadores o utilizar Show cambia la visibilidad de la vista; no hornea. Cambiar las entradas del horneado invalida el resultado anterior. Los mapas antiguos sin firma requieren volver a hornearse antes de considerarse entradas verificadas.

Consulta [CharacterBody3D](../reference/nodes/characterbody3d.md) y [Navigation](../reference/nodes/navigation.md).


Para modos actuales de generación y obstáculos dinámicos consulta [flujo de Navigation](../editor/navigation.md).
