---
title: "Network Spawner"
sidebar_position: 49
---

Declara los prefabs replicables y el límite de instancias del contenedor destino.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `networkSpawner` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Red |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.prefabCatalog` | `[]` | Prefabs replicables |
| `props.maxInstances` | `16` | Límite de instancias |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Network Synchronizer](networkSynchronizer.md).
