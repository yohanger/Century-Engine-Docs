---
title: "Add PC File"
sidebar_position: 167
---

Crea o sustituye un archivo de texto, imagen o vídeo. Sin contenido crea una carpeta.

| Campo | Valor |
| --- | --- |
| Identificador | `pc.addFile` |
| Categoría | PC |
| Clase | `effect` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `path` | `string` | `""` |
| `text` | `string` | `""` |
| `key` | `string` | `""` |
| `image` | `asset:texture` | `""` |
| `video` | `asset:video` | `""` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
