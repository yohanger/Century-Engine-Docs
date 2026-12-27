---
title: "NPC"
sidebar_position: 46
---

Vincula una ficha de Database con un cuerpo de la escena, sus puntos y su batiente. Es un controlador de agente, no el personaje visible: asigna el cuerpo que gobierna.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `npc` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Gameplay |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.bodyNodeId` | `""` | Cuerpo de la escena que gobierna |
| `props.record` | `{"collection":"actors","id":0}` | Ficha de Database |
| `props.combat` | `"none"` | Participación en combate |
| `props.points` | `{}` | Puntos con nombre |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Marker](marker.md), [Smart Object](smartObject.md), [CharacterBody3D](characterbody3d.md).
