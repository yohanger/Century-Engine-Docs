---
title: "Widget Designer"
sidebar_position: 2
---

Un recurso Widget es un árbol reutilizable de controles. Designer edita ese recurso, mientras que un nodo Widget monta presentaciones en una escena. Mantén ambas responsabilidades separadas.

![Widget Designer: Jerarquía a la izquierda, lienzo en el centro y Detalles a la derecha.](/img/widget-designer-es.png)

## Construir un panel sencillo

Crea o abre un recurso Widget desde Project. Selecciona su raíz CanvasPanel. Shift+A o el botón + de Hierarchy abre el diálogo Add nativo; elige un control compatible con el padre. Añade VerticalBox y, dentro, TextBlock y Button. Selecciona cada control y modifica sus valores en Details. Usa el layout del padre para distribuir hijos en vez de mantener coordenadas absolutas para cada botón.

Elige un preajuste de Anchors para VerticalBox. Inspecciona su posición y tamaño en varias resoluciones de diseño. Los slots fijos de Canvas poseen su dimensión; los estirados utilizan el intervalo de anclajes y offsets. Los paneles de layout deciden la geometría final de sus hijos. Una traslación visual no reemplaza el layout.

| Herramienta | Utilización |
| --- | --- |
| Q / G / R / S | Selección, desplazamiento, rotación, escala. |
| Grid, Snap | Referencia visual y ajuste. Shift suspende temporalmente Snap; Ctrl lo fuerza durante el gesto. |
| Fit, Pan, Zoom | Navegar por la superficie sin cambiar el contenido. |
| Panels | Restaurar u organizar paneles. |
| Details | Editar propiedades reales y restaurar valores. |

El gesto se confirma al soltar; Escape cancela. Un padre incompatible o un control bloqueado no debe sortearse silenciosamente. En GridPanel edita filas, columnas y spans; UniformGridPanel utiliza celdas individuales. En layouts horizontales/verticales, reordena hijos y utiliza las reglas de tamaño admitidas.

## Montar y probar

Añade un nodo Widget de escena y crea una entrada que refiera el recurso. Elige cámara y política de entrada: un HUD no interactivo no debe consumir entrada de gameplay. Si el panel es interactivo, configura su modo de entrada y pausa. Entra en Play y comprueba layout, visibilidad y foco. Prueba una segunda instancia de forma independiente en vez de asumir que cambiar una instancia cambia el recurso.

Para animación, crea un clip interno en Animations, añade un track para un control y elige una propiedad animable explícita. Modifica claves, previsualiza y guarda. Preview no ejecuta el script Widget. Utiliza [autoría de Blueprint](blueprint.md) para la conducta del grafo; la [referencia de controles](../reference/widgets/index.md) describe capacidades y valores iniciales.
