---
title: "Diagnóstico del proyecto"
sidebar_position: 5
---

Comienza reproduciendo un solo problema en una copia guardada del proyecto. Mantén identificados escena inicial, acción de entrada y recursos. No cambies simultáneamente perfil de render, forma física y script de gameplay: la prueba resultante no distingue qué cambio causó la mejora.

![Panel Consola con sus filtros de origen, avisos y errores.](/img/console-es.png)

| Síntoma | Comprobaciones iniciales |
| --- | --- |
| Jugador inmóvil | Raíz del prefab, cámara, cuerpo activo, acción, foco y modo de control. |
| Personaje atraviesa el suelo | Autoridad del cuerpo, forma, dimensiones y configuración de colisión. |
| Evento no se ejecuta | Página activa, elegibilidad, disparador, ejecución foreground y objetivo válido. |
| Falla Compile de Blueprint | Recurso, grafo, nodo y pin; comprueba tipos e identidad de referencia. |
| Widget no responde | Cámara, visibilidad, modo de entrada e instancia de control real. |
| Export deshabilitado | Plataforma del host, arquitectura, escenas y plantilla de Windows. |

Un guardado correcto no equivale a una compilación correcta. Compilar correctamente no acredita una sesión de juego. Un auxiliar visible del editor no es un objeto renderizado o físico en el juego distribuido. Una referencia vigente debe pertenecer a la sesión activa. Lee Console antes de modificar el proyecto.

Utiliza [orden de ejecución](../fundamentals/execution-order.md) para investigar comportamiento temporal. Para rendimiento, consulta [diagnóstico de rendimiento](../systems/optimization.md) en vez de cambiar todos los ajustes a la vez.
