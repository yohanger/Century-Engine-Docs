---
title: "Audio y multimedia"
sidebar_position: 13
---

Los nodos de audio admiten fuentes espaciales 3D y fuentes UI no espaciales. Usa una espacial para un sonido que pertenece al mundo; una no espacial para feedback de interfaz o música que no debe atenuarse con la distancia. Importa un clip y asígnalo a la fuente; el nombre del nodo no es una referencia de clip.

![Mezclador de audio con los grupos de un proyecto nuevo.](/img/audio-mixer-es.png)

El filtro reconoce `mp3`, `wav`, `ogg`, `oga`, `flac`, `m4a`, `aac`, `opus` y `weba`. Reconocer una extensión no acredita la disponibilidad del decodificador en toda plataforma o codificación.

Los grupos predeterminados del mixer son master, music, sfx, voice, ambient y ui. Los grupos utilizan decibelios; 0 dB es ganancia unitaria y la conversión devuelve silencio a partir de -80 dB hacia abajo. Mute, solo y efectos pertenecen al modelo del grupo. El registro incluye ecualizador de tres bandas, paso bajo, paso alto, compresor, limitador, reverb, eco y distorsión.

### Añadir sonido ambiental

Asigna un bucle con permisos de uso a un nodo Audio. Selecciona modo espacial y posiciónalo cerca de la fuente deseada; elige ambient y ajusta atenuación. Prueba dos distancias y el grupo silenciado. Para un clic de interfaz utiliza fuente no espacial y grupo adecuado. Evita cambiar el volumen master solo para balancear una fuente.

Events admite sound, soundStop y audioGroup. `wait` solo tiene sentido donde el comando admite espera. AudioSource y VideoSurface de Widget son controles multimedia diferentes; Waveform puede referenciar AudioSource en la misma instancia Widget. Consulta [nodo Audio](../reference/nodes/audio.md) y [AudioSource](../reference/widgets/AudioSource.md).
