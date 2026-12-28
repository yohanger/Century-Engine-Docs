---
title: "Flujo de Navigation"
sidebar_position: 4
---

Navigation deriva regiones transitables de la geometría física. Un suelo visible sin colisionador compatible no se vuelve transitable por asignarle un material.

![Navegación horneada en la sala del ejemplo. La zona verde es transitable y deja fuera las mesas y las paredes.](/img/navigation-es.png)

1. Coloca Mesh3D y CollisionShape3D debajo de StaticBody3D, o utiliza Terrain. Para una superficie triangulada importada utiliza una fuente TriMesh compatible explícita en un cuerpo estático. Decide qué formas afectan la navegación.
2. Añade Navigation y cubre la zona donde necesitas rutas. Su AABB mundial incluye la transformación heredada; no es un cuerpo de colisión.
3. En Agent, ajusta radio, altura, escalón y pendiente al personaje. En Generation, ajusta resolución y capas. Celdas más pequeñas requieren más consultas y memoria.
4. Ejecuta Bake Navigation. El recurso `.navmesh` queda en Assets/Navigation. Clear desvincula sin borrar su asset. P alterna visibilidad; no hornea. Walkable es la superficie muestreada, Clearance señala rechazos y Cells muestra celdas y conexiones.
5. Hornea de nuevo cuando la firma de entradas deje de ser válida. Un mapa antiguo sin la firma necesaria no se acredita vigente. Ámbar puede indicar datos obsoletos; no lo interpretes como un mapa vigente utilizable.

## Generación en Runtime

| Modo | Responsabilidad |
| --- | --- |
| Static | Asset horneado fijo. |
| Dynamic Modifiers Only | Ocupación temporal; modo predeterminado. |
| Dynamic | Regeneración localizada durante el juego. |

Affect Navigation y Participation determinan si cuerpos y formas compatibles aportan geometría estática u obstáculos dinámicos. Una caja móvil no exige necesariamente otro horneado completo; su ocupación puede cambiar durante el juego. El preview editorial no acredita la superficie regenerada en vivo. En Move To con modo Navigation, elige Exact o Nearest Reachable; el último tiene radio inicial de 2 m y rango 0.5–10 m. El destino original se conserva y puede producirse rechazo si no existe ruta completa.

No hornees dentro del borrador de Prefab Mode ni una instancia de escena vinculada. Utiliza la escena fuente editable. Consulta [nodo Navigation](../reference/nodes/navigation.md) y [API de navegación](../reference/api/navigation.md).

## Cuando una caja se mueve durante Play

La política Runtime Generation del Navigation Volume distingue Static, Dynamic Modifiers Only (predeterminada) y Dynamic. Un obstáculo físico puede actualizar ocupación sin reconstruir todas las regiones; Dynamic admite regeneración localizada. Una malla visual sin colisión no basta para bloquear la navegación. La vista editorial no representa todas las superficies regeneradas en vivo. Ante un fallo de ruta, inspecciona dimensiones del agente, política de destino y Asset horneado vigente antes de reconstruir.
