---
title: "Crear el primer proyecto"
sidebar_position: 2
---

Las plantillas de Century crean el contenido inicial y los ajustes del juego. No te limitan a un género: después de crear el proyecto, sus ajustes y recursos son la autoridad.

![Diálogo Nuevo proyecto del Hub.](/img/new-project-es.png)

| Plantilla | Contenido inicial | Cuándo utilizarla |
| --- | --- | --- |
| Empty | Sin objetos, cámara, registros de ejemplo ni asignaciones de entrada | Aprender la composición desde cero o incorporar gameplay propio. |
| First Person | Luz direccional, prefab del jugador y recursos de presentación nativos | Construir un juego narrativo en primera persona. |
| Vacío clásico (compatibilidad) | Luz direccional y cámara principal | Comprender proyectos anteriores. No es el inicio recomendado para este tutorial. |

Para el [primer juego narrativo](../tutorials/narrative.md), utiliza First Person. Abre el Hub, crea un proyecto, elige la plantilla y un renderer. Elige una ubicación adecuada y confirma la creación. Cuando abra el editor, inspecciona la jerarquía y guarda el proyecto inicial antes de modificar recursos. Conserva una copia independiente del proyecto guardado antes de probar cambios destructivos.

Empty está vacío intencionalmente. Un viewport sin objetos o una acción sin asignación no demuestran un fallo de renderizado o física. First Person trae una estructura nativa de jugador; no añadas otro jugador ni un Spawn de compatibilidad solo para empezar a jugar.

La configuración de distribución del repositorio contempla Windows x86-64 (instalador NSIS o editor portable) y Linux x86-64 (AppImage o deb). No acredita requisitos mínimos de RAM/GPU ni instalación en todos los sistemas. Utiliza una distribución existente del motor correspondiente a tu sistema operativo. Consulta [distribución del juego](../distribution/game.md) para distinguir las capacidades de exportación.
