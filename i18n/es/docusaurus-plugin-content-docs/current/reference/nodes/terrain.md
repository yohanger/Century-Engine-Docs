---
title: "Terrain"
sidebar_position: 36
---

Crea y edita relieve mediante las herramientas de terreno. El nodo aporta identidad al árbol; el renderer pertenece a la autoridad de terreno. Respeta resolución y límites de piezas.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `terrain` |
| Tipo base | [Node](node.md) |
| Categoría | Entorno |

**Creación:** utiliza el flujo especializado de vínculo de escena o terreno, sin asumir una operación genérica de alta.

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.affectNavigation` | `true` | Participación en Navigation |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Road](road.md), [Nature](nature.md), [Navigation](navigation.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface TerrainHandle extends NodeHandle {
  readonly type: 'terrain'
}
interface TerrainNodeScriptHandle extends NodeScriptHandle, TerrainHandle {
  readonly type: 'terrain'
}
```

[NodeHandle](../api/node.md).
