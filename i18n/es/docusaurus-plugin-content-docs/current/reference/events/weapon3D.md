---
title: "Arma equipada 3D"
sidebar_position: 32
---

Solicita equipar, usar o desequipar un arma 3D y el rig u objetivo configurado.

Código: `weapon3D`.

Categoría: Personajes e inventario.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `rig` | `node` | — |
| `action` | `select` | `equip`, `use`, `unequip` |
| `actor` | `ref` | — |
| `node` | `node` | — |
| `slot` | `slot` | — |
| `targetType` | `select` | `default`, `actor`, `enemy` |
| `targetActor` | `ref` | — |
| `targetEnemy` | `ref` | — |
| `msg` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
