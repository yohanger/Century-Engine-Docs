---
title: "Física y construcción de niveles"
sidebar_position: 8
---

## Separar geometría visual de simulación

Utiliza StaticBody3D para geometría de colisión inmóvil, RigidBody3D para objetos simulados dinámicamente y CharacterBody3D para movimiento controlado. CollisionShape3D pertenece a un cuerpo compatible o Area3D; no es otro cuerpo. La colisión de malla triangular requiere un cuerpo estático y malla fuente.

El sistema físico avanza en intervalos fijos. Los scripts de juego que utilizan `_physics_process` se ejecutan antes del paso Jolt. El trabajo que deba ocurrir con la frecuencia de simulación pertenece a ese callback en lugar de depender de la frecuencia visual. Consulta el [orden de ejecución](../fundamentals/execution-order.md).

Area3D monitoriza solapamientos físicos. Trigger es una región de acciones de gameplay configuradas. Estos sistemas pueden colocarse junto a una misma puerta, pero tienen responsabilidades distintas.

## Diseño de niveles

Mesh3D representa geometría visible editable mediante Mesh Filter. Subtract y Mesh Subtract definen cortes, no objetos sólidos. Decals proyecta imágenes sobre superficies compatibles. Las herramientas de terreno son responsables de los datos del relieve, Road utiliza puntos de control y Nature representa vegetación procedural individual o rocas.

Las superficies Water y los recipientes FluidContainer3D son entidades distintas. La primera admite variantes océano, rectangular, circular y río; la segunda representa líquido contenido en un recipiente. No utilices un recipiente como sustituto de una superficie de agua a escala de terreno.

Para restricciones individuales consulta la [referencia de nodos](../reference/nodes/index.md).
