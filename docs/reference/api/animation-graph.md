---
title: "Animation graphs"
sidebar_position: 46
---

AnimationTree owns the evaluation of associated BlendTree resources. The main resource is chosen by identity. A blend node combines animation sources; an output is the final graph result. Dynamic ports follow the configured samples, states or transitions. These are the registered node kinds, not Widget Blueprint operations.

![ BlendTree with two animation sources and a final output; schematic.](/img/blend-flow-en.svg)

| ID | Inputs | Parameter, default and range | Purpose |
| --- | --- | --- | --- |
| `animation` | — | `—` | Animation source |
| `blend2` | Entrada; Mezcla | `blend_amount: 0 [0,1]` | Two inputs |
| `blend3` | Negativa; Centro; Positiva | `blend_amount: 0 [-1,1]` | Three inputs |
| `blendSpace1D` | Dynamic | `blend_position: 0 [-10000,10000]` | One-dimensional sample space |
| `blendSpace2D` | Dynamic | `blend_position: [0,0] [-10000,10000]` | Two-dimensional sample space |
| `timeSeek` | Entrada | `seek_request: -1 [-1,100000]` | Time request |
| `transition` | Dynamic | `—` | Transition graph |
| `stateMachine` | Dynamic | `—` | State machine |
| `add2` | Base; Aditiva | `add_amount: 0 [0,1]` | Additive blend |
| `add3` | Negativa; Base; Positiva | `add_amount: 0 [-1,1]` | Signed additive blend |
| `sub2` | Base; Sustractiva | `sub_amount: 0 [0,1]` | Subtractive blend |
| `timeScale` | Entrada | `scale: 1 [-16,16]` | Time scale |
| `oneShot` | Base; Shot | `—` | One-shot input |
| `output` | Entrada | `—` | Final animation |

State transitions use @entry, @any and @exit as special identities. Conditions support relational operators, logical groups AND, OR, XOR, NAND, NOR and XNOR, and vector projections. The declared condition limits are 16 leaves, 16 groups and depth 8. Inspect the active resource and parameter binding before changing a value from Events. See [AnimationTree](../nodes/animationtree.md) and [scripting types](animation-tree-types.md).
