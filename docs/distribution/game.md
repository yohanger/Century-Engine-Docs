---
title: "Export a game"
sidebar_position: 2
---

![Build window: target platform, export template, scenes and settings.](/img/build-en.png)

The game export builds a standalone player from selected scenes and resources. Exporting a scene to another engine is a different feature: the Godot 4 exporter is deprecated and does not receive newer gameplay features.

| Destination | Availability |
| --- | --- |
| Windows x86-64 | From the editor on Windows x64, with the template installed. Creates a folder with the executable. |
| Android | From the editor on Windows or Linux x64, with the template and the Android tools. Creates a debug APK. |
| Web | From the desktop editor, with the template installed. Creates an HTML5 ZIP. |
| Linux x86-64 | Listed, but it cannot be exported in this version. |
| macOS | Listed, but it cannot be exported in this version. |

Templates are installed and updated from **Export Templates**. On Windows the player needs Microsoft Edge WebView2 Evergreen; the game does not include Electron. The APK requires Android 7.0 or later and uses a debug signature: publishing on Google Play requires another signature. Exporting to Android needs JDK 17, Gradle 8.13 and the Android SDK (platform 35, build tools 35.0.0), with `JAVA_HOME`, `GRADLE_HOME` and `ANDROID_HOME` configured. Enable touch controls to show the on-screen joystick and buttons.

Open the game export dialog. Choose a supported destination, include the scenes to be shipped, and put the starting scene first. Configure title, game version, window mode, width and height when applicable, icon and splash. The first scene in the list starts the game; include resource and scene dependencies. Resolve diagnostic messages before exporting. On Windows, verify the template; distribute the entire executable directory and dependencies.

After exporting, test a fresh launch outside the editor. Check startup, movement, interactions, save/load, audio, UI and exit. Test on the intended target system. A successful Play session does not certify the exported artifact. This manual does not claim a successful platform build without evidence.
