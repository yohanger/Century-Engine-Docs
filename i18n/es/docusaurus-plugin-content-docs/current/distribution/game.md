---
title: "Exportar un juego"
sidebar_position: 2
---

![Ventana Build: plataforma de destino, plantilla de exportación, escenas y ajustes.](/img/build-es.png)

La exportación construye un player independiente desde escenas y recursos seleccionados. Exportar una escena a otro motor es diferente: el exportador Godot 4 está obsoleto y no recibe nuevas funciones de gameplay.

| Destino | Disponibilidad |
| --- | --- |
| Windows x86-64 | Desde el editor en Windows x64, con la plantilla instalada. Crea una carpeta con el ejecutable. |
| Android | Desde el editor en Windows o Linux x64, con la plantilla y las herramientas de Android. Crea una APK de depuración. |
| Web | Desde el editor de escritorio, con la plantilla instalada. Crea un ZIP HTML5. |
| Linux x86-64 | Aparece en la lista, pero no se puede exportar en esta versión. |
| macOS | Aparece en la lista, pero no se puede exportar en esta versión. |

Las plantillas se instalan y actualizan desde **Export Templates**. En Windows, el jugador necesita Microsoft Edge WebView2 Evergreen; el juego no incluye Electron. La APK requiere Android 7.0 o posterior y usa una firma de depuración: publicar en Google Play exige otra firma. Exportar a Android necesita JDK 17, Gradle 8.13 y el SDK de Android (plataforma 35, build tools 35.0.0), con `JAVA_HOME`, `GRADLE_HOME` y `ANDROID_HOME` configurados. Activa **Controles táctiles** para mostrar el joystick y los botones en pantalla.

Abre el diálogo de exportación del juego. Elige destino compatible, incluye escenas a distribuir y coloca primero la escena inicial. Configura título, versión del juego, modo de ventana, ancho y alto cuando corresponda, icono y splash. La primera escena inicia el juego; incluye dependencias de recursos y escenas. Resuelve diagnósticos antes de exportar. En Windows verifica la plantilla; distribuye la carpeta ejecutable completa con sus dependencias.

Después de exportar, prueba un inicio nuevo fuera del editor. Comprueba arranque, movimiento, interacciones, guardado/carga, audio, UI y salida. Prueba en el sistema de destino. Play satisfactorio no acredita el artefacto exportado. El manual no afirma una compilación de plataforma satisfactoria sin evidencia.
