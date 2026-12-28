---
title: "Grafos de animación"
sidebar_position: 46
---

AnimationTree controla la evaluación de los recursos BlendTree asociados. El recurso principal se elige por identidad. Un nodo de mezcla combina fuentes de animación; la salida es el resultado final. Los puertos dinámicos siguen las muestras, estados o transiciones configurados. Estos son los tipos registrados, no operaciones de Widget Blueprint.

![Editor de BlendTree: dos fuentes de animación, un Blend2 y la salida.](/img/blend-tree-es.png)

| ID | Entradas | Parámetro, valor inicial y rango | Propósito |
| --- | --- | --- | --- |
| `animation` | — | `—` | Fuente de animación |
| `blend2` | Entrada; Mezcla | `blend_amount: 0 [0,1]` | Dos entradas |
| `blend3` | Negativa; Centro; Positiva | `blend_amount: 0 [-1,1]` | Tres entradas |
| `blendSpace1D` | Dynamic | `blend_position: 0 [-10000,10000]` | Espacio de muestras unidimensional |
| `blendSpace2D` | Dynamic | `blend_position: [0,0] [-10000,10000]` | Espacio de muestras bidimensional |
| `timeSeek` | Entrada | `seek_request: -1 [-1,100000]` | Solicitud de tiempo |
| `transition` | Dynamic | `—` | Grafo de transición |
| `stateMachine` | Dynamic | `—` | Máquina de estados |
| `add2` | Base; Aditiva | `add_amount: 0 [0,1]` | Mezcla aditiva |
| `add3` | Negativa; Base; Positiva | `add_amount: 0 [-1,1]` | Mezcla aditiva con signo |
| `sub2` | Base; Sustractiva | `sub_amount: 0 [0,1]` | Mezcla sustractiva |
| `timeScale` | Entrada | `scale: 1 [-16,16]` | Escala temporal |
| `oneShot` | Base; Shot | `—` | Entrada de disparo único |
| `output` | Entrada | `—` | Animación final |

Las transiciones usan @entry, @any y @exit como identidades especiales. Las condiciones admiten operadores relacionales, grupos lógicos AND, OR, XOR, NAND, NOR y XNOR y proyecciones vectoriales. Los límites declarados son 16 hojas, 16 grupos y profundidad 8. Inspecciona el recurso activo y la vinculación del parámetro antes de modificarlo desde Events. Consulta [AnimationTree](../nodes/animationtree.md) y [tipos de scripting](animation-tree-types.md).
