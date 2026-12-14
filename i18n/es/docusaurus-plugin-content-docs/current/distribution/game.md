---
title: "Exportar un juego"
sidebar_position: 2
---

![Flujo de configuración y salida de Build.](/img/export-flow-es.svg)

La exportación construye un player independiente desde escenas y recursos seleccionados. Exportar una escena a otro motor es diferente: el exportador Godot 4 está obsoleto y no recibe nuevas funciones de gameplay.

| Destino en selector | Disponibilidad según política inspeccionada |
| --- | --- |
| Linux x86-64 | Host desktop Linux correspondiente con capacidad de exportar; AppImage. |
| Windows x86-64 | Host desktop Windows correspondiente con capacidad de exportar y plantilla disponible; carpeta ejecutable. |
| macOS | Destino enumerado, no habilitado por esta política. |
| Web | Destino enumerado, no habilitado por esta política desktop. Web Runtime interno no acredita exportación Web pública. |

Abre el diálogo de exportación del juego. Elige destino compatible, incluye escenas a distribuir y coloca primero la escena inicial. Configura título, versión del juego, modo de ventana, ancho y alto cuando corresponda, icono y splash. La primera escena inicia el juego; incluye dependencias de recursos y escenas. Resuelve diagnósticos antes de exportar. En Windows verifica la plantilla; distribuye la carpeta ejecutable completa con sus dependencias. En Linux, el player es AppImage; el paquete deb del editor no es formato de exportación del juego.

Después de exportar, prueba un inicio nuevo fuera del editor. Comprueba arranque, movimiento, interacciones, guardado/carga, audio, UI y salida. Prueba en el sistema de destino. Play satisfactorio no acredita el artefacto exportado. El manual no afirma una compilación de plataforma satisfactoria sin evidencia.
