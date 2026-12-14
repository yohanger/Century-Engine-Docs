---
title: "Glosario"
sidebar_position: 5
---

**Nodo.** Entidad de escena con comportamiento registrado. Node3D añade transformación espacial. No todo nodo es malla o cuerpo físico.

**Escena.** Árbol guardado de objetos de autoría y configuración propia de escena. Abrir o instanciar una escena no equivale a abrir un proyecto.

**Prefab.** Jerarquía de objetos reutilizable. Una instancia en Runtime tiene identidad propia y puede destruirse sin eliminar su fuente.

**Asset.** Recurso referenciado por el proyecto, como una malla, material, audio, script o Widget.

**Handle.** Referencia viva expuesta a scripting. Su validez depende de la sesión y del objeto montado.

**Página de Event.** Conjunto de condiciones, disparador, gráfico, comportamiento y comandos. La última página elegible tiene prioridad.

**Señal.** Notificación distribuida por una autoridad de señales definida. Emitirla no equivale a invocar otra operación del motor.

**Widget / control.** Widget es un recurso con posibles instancias en Runtime; un control pertenece a su árbol. Un nodo Widget de escena monta presentaciones.

**Slot.** Registro de layout que pertenece al padre de un control. Puede determinar geometría independientemente del tamaño deseado por el hijo.

**Pin de Blueprint.** Extremo tipado de datos o ejecución. Una conexión es válida solo si dirección y tipos son compatibles.

**Host.** Adaptador que proporciona entorno y operaciones del mundo a un sistema de Runtime reutilizable.

**Paso fijo.** Intervalo de actualización física independiente de la tasa de fotogramas mostrados.

**Chunk.** Unidad espacial delimitada de un sistema, como streaming de escenas o procesamiento geométrico. Los distintos sistemas de chunks no tienen identidades intercambiables.
