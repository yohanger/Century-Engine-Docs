---
title: "Referencia de controles Widget"
sidebar_position: 1
---

Un control Widget pertenece a la jerarquía de un recurso. Capacidad de hijos, valores específicos y firmas de eventos Blueprint son distintos del nodo Widget de escena. Consulta [layout de Widgets](../../systems/widgets.md).

| Control | Capacidad de hijos | Propósito |
| --- | --- | --- |
| [CanvasPanel](CanvasPanel.md) | Múltiples | Layout con anchors, offsets y alineación relativos al área padre. Una dimensión fija del canvas pertenece al slot del hijo. |
| [HorizontalBox](HorizontalBox.md) | Múltiples | Organiza hijos en el eje horizontal. Los slots eligen tamaño automático o relleno ponderado. |
| [VerticalBox](VerticalBox.md) | Múltiples | Organiza hijos en el eje vertical. Los slots eligen tamaño automático o relleno ponderado. |
| [Overlay](Overlay.md) | Múltiples | Coloca varios controles hijos sobre una misma región del padre. |
| [GridPanel](GridPanel.md) | Múltiples | Organiza hijos por fila y columna; los slots pueden abarcar varias filas o columnas. |
| [UniformGridPanel](UniformGridPanel.md) | Múltiples | Organiza hijos por fila y columna. Sus slots normalizados tienen rowSpan y columnSpan iguales a uno. |
| [WrapBox](WrapBox.md) | Múltiples | Agrupa hijos en un layout que distribuye elementos en varias líneas. El espaciado pertenece a este contenedor. |
| [ScrollBox](ScrollBox.md) | Múltiples | Aloja contenido con un desplazamiento de scroll no negativo. |
| [WidgetSwitcher](WidgetSwitcher.md) | Múltiples | Selecciona la presentación de un hijo mediante su índice activo. |
| [SizeBox](SizeBox.md) | 1 | Envuelve un control y participa en la autoridad de dimensiones. A diferencia de la mayoría de paneles con hijos, puede editar ancho y alto cuando el layout padre lo permite. |
| [ScaleBox](ScaleBox.md) | 1 | Envuelve un único hijo para presentación escalada. El layout padre sigue siendo relevante para editar dimensiones. |
| [NamedSlot](NamedSlot.md) | 1 | Proporciona un slot de composición para un único hijo. |
| [Border](Border.md) | 1 | Envuelve un hijo en un contenedor visual de borde. |
| [Button](Button.md) | 1 | Botón interactivo con texto y contenido hijo opcional. Su tipo admite foco de teclado. |
| [TextBlock](TextBlock.md) | 0 | Muestra texto. Usa propiedades de texto para la presentación, no controles hijos. |
| [RichTextBlock](RichTextBlock.md) | 0 | Muestra texto enriquecido. El modelo permite la propiedad followDialog específicamente en este tipo. |
| [Image](Image.md) | 0 | Muestra un recurso de imagen. Los valores fit compatibles son contain, cover, fill, none y scale-down; valores inválidos se normalizan a contain. |
| [CheckBox](CheckBox.md) | 0 | Representa una elección booleana mediante checked y texto opcional. Su tipo admite foco. |
| [Slider](Slider.md) | 0 | Representa un control numérico. El modelo fuerza max a ser al menos min, limita value a ese intervalo y normaliza step a un valor no negativo. |
| [AudioSource](AudioSource.md) | 0 | Proporciona una fuente de audio perteneciente al widget. El volumen se limita a 0–1; loop y muted son booleanos. No es un nodo Audio de escena. |
| [VideoSurface](VideoSurface.md) | 0 | Presenta vídeo con ajustes multimedia. Fit usa las opciones de imagen; el volumen se limita a 0–1. |
| [Waveform](Waveform.md) | 0 | Visualiza audio mediante un control fuente. El número de columnas se redondea y limita entre 16 y 512. La fuente Blueprint debe ser AudioSource de la misma instancia de widget. |
| [ProgressBar](ProgressBar.md) | 0 | Muestra progreso normalizado; value se limita al intervalo de cero a uno. |
| [EditableText](EditableText.md) | 0 | Control de texto editable con valor inicial y placeholder. Admite foco. |
| [EditableTextBox](EditableTextBox.md) | 0 | Caja de texto editable con valor inicial y placeholder. Admite foco. |
| [MultilineText](MultilineText.md) | 0 | Texto editable multilínea con placeholder. Admite foco. |
| [ComboBox](ComboBox.md) | 0 | Representa una selección entre opciones. El modelo convierte las opciones del array a cadenas; una entrada que no sea array se convierte en lista vacía. |
| [Spacer](Spacer.md) | 0 | Ocupa espacio del layout sin controles hijos. |
| [InventoryGrid](InventoryGrid.md) | 0 | Presenta ranuras de inventario. El modelo admite inventario local o del host. Los items del host no se editan mediante la propiedad local items. Slots se limita a 1–120, cellMin a 24–512 y gap a 0–64. |
| [ListView](ListView.md) | 0 | Presenta una colección con layout de filas o proyectado y plantilla opcional de elemento. RowHeight es al menos uno; selectedIndex se limita desde -1 hasta el último elemento. |
| [UserWidget](UserWidget.md) | 0 | Referencia un recurso Widget reutilizable. El recurso anidado posee sus controles; UserWidget no admite slots de hijos directos en este descriptor. |

[Propiedades comunes del modelo](common-properties.md)
