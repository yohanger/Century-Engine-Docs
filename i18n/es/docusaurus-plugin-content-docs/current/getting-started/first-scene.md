---
title: "Construir la primera escena"
sidebar_position: 4
---

Comienza en el proyecto First Person. Conserva el prefab del jugador y la luz direccional. Construye una habitación pequeña con suelo y una pared antes de intentar un nivel completo.

![La forma de colisión de la puerta del ejemplo, seleccionada. El Inspector muestra su BoxShape3D y su tamaño.](/img/physics-body-es.png)

1. Crea un StaticBody3D con un nombre claro, por ejemplo Floor. Añade un hijo Mesh3D y selecciona una caja mediante Mesh Filter. La malla describe lo que ves.
2. Añade CollisionShape3D directamente debajo del cuerpo. Utiliza una caja con dimensiones correspondientes al suelo visible. La forma describe lo que bloquea al jugador. Coloca la superficie del suelo debajo del jugador; no sitúes al jugador dentro de la colisión.
3. Repite la estructura para una pared. Usa Node3D para organizar objetos independientes cuando necesites una transformación común, en vez de crear otro cuerpo físico solo para agrupar.
4. Guarda y entra en Play. Prueba el movimiento y el contacto con la pared. Detén Play antes de volver a modificar la escena.

![Panel Escena: cada cuerpo contiene su forma de colisión y su malla visible.](/img/scene-hierarchy-es.png)

Si el jugador cae, comprueba la forma, su cuerpo y su activación; no intentes reparar la colisión añadiendo otro material. Si no se mueve, revisa el jugador nativo, cámara activa, asignaciones y foco. Consulta [acciones de entrada](../systems/input.md) y [física](../systems/physics.md).

Este es un ejercicio editorial con un resultado esperado, no un informe de un proyecto ejecutado.
