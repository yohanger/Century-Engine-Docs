---
title: "Marker"
sidebar_position: 48
---

Ancla de escena con clave lógica para puntos de NPC, rutas y cámaras. No tiene geometría ni colisión en el juego.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `marker` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Estructura |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.key` | `""` | Clave lógica |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[NPC](npc.md), [Camera](camera.md).
