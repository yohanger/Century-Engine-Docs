---
title: "Arquitectura del motor"
sidebar_position: 4
---

Century utiliza un monolito modular en capas. Los módulos no son microservicios: un límite modular no implica aislamiento de procesos ni ejecución asíncrona.

| Capa | Responsabilidad |
| --- | --- |
| Bootstrap | Entrada mínima y composición diferida del editor. |
| Foundation | Ciclo de vida y contratos de datos compartidos; sin dependencia del editor o runtime. |
| Project Hub | Biblioteca de proyectos, preferencias y solicitudes de apertura. |
| Editor | Herramientas de autoría y edición de escenas mediante el host. |
| Runtime | Ejecución de escenas, simulación e integración gráfica. |
| Proceso principal de escritorio | IPC, ventanas y recuperación acotada del renderer. |

## Dos programas y un motor común

| Parte | Carpeta | Responsabilidad |
| --- | --- | --- |
| Century-Editor | `apps/century-editor` | El programa con el que se crea el juego. |
| Century-Runtime | `apps/century-runtime` | El programa que ejecuta el juego exportado. |
| Motor | `engine` | Común a ambos; no depende de ninguno. |

`GameRuntime` es la partida en marcha. La usan el botón Play del editor y el juego exportado. «Play Mode» nombra solo el panel del editor.

El Hub no necesita cargar todo el motor gráfico para enumerar proyectos. El editor y el runtime exportado comparten capacidades mediante hosts explícitos. Un host adapta las necesidades del motor al entorno; el runtime no importa código de autoría ni del Hub.

Events es responsable de compilar y ejecutar eventos cooperativamente, no de implementar cuerpos físicos o cámaras. Blueprint proporciona infraestructura de grafos tipados; Widgets es un consumidor. TriangHor simplifica geometría y LOD selecciona representaciones; los recursos GPU pertenecen al consumidor gráfico.

Una operación fallida y un renderer que se cierra inesperadamente son dominios de fallo distintos. La recuperación del renderer es acotada; no garantiza recuperación de GPU, sistema operativo, proceso principal o agotamiento de memoria. No interpretes los imports diferidos como aislamiento entre procesos.

Consulta la [ejecución del runtime](execution-order.md) y la [integración y scripting](../systems/scripting.md).
