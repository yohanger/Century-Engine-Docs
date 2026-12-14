---
title: "Probar tu juego"
sidebar_position: 4
---

Utiliza la misma secuencia de prueba en Play y en el juego exportado. Registra el comportamiento observado en vez de marcar éxito solo porque abrió el proyecto.

| Prueba | Observación esperada |
| --- | --- |
| Inicio nuevo | Escena, jugador y cámara correctos; sin jugador duplicado. |
| Caminar y colisionar | El suelo sostiene; la pared bloquea. |
| Leer nota | Mensaje y cambio de estado una vez. |
| Intentar salir antes de recoger | Respuesta de bloqueo, sin salida exitosa. |
| Recoger llave dos veces | Inventario cambia según intención; sin duplicación accidental. |
| Abrir salida | Coinciden estados visual y físico. |
| Guardar y cargar | Progreso y mundo corresponden al checkpoint. |
| UI | Instancia, visibilidad, layout y autoridad de entrada correctas. |
| Presentación interrumpida | Sin interacción huérfana ni control bloqueado accidentalmente. |
| Inicio y salida exportados | Juego inicia y termina sin depender del editor. |

Son casos y expectativas de aceptación. No implican resultados PASS. Conserva versión exacta, hardware, plataforma, renderer y error observado al registrar resultados.
