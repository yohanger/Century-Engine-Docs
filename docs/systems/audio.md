---
title: "Audio and multimedia"
sidebar_position: 13
---

Audio nodes support spatial 3D sources and UI/non-spatial sources. Use a spatial source for a sound belonging to the world; use a non-spatial source for interface feedback or music that should not attenuate with listener distance. Import a clip and assign it to the intended source; a node name alone is not a clip reference.

![Audio Mixer with the groups of a new project.](/img/audio-mixer-en.png)

The audio resource filter recognizes `mp3`, `wav`, `ogg`, `oga`, `flac`, `m4a`, `aac`, `opus` and `weba`. Recognition does not certify decoder availability for every platform or file encoding.

The default mixer groups are master, music, sfx, voice, ambient and ui. Groups use decibel volume; 0 dB is unity gain and the conversion returns silence at or below -80 dB. Mute, solo and effects belong to the audio group model. The effect registry includes three-band EQ, low-pass, high-pass, compressor, limiter, reverb, echo and distortion.

### Add an ambient sound

Assign a legally usable loop to an Audio node. Select the spatial mode and position it near the desired source; choose the ambient group and adjust attenuation. Test at two distances and with the group muted. For a UI click, use a non-spatial source and a suitable group. Avoid changing master volume just to balance one source.

Events can issue sound, soundStop and audioGroup commands. The `wait` option is meaningful only where the command supports waiting. Widget AudioSource and VideoSurface are separate media controls; a Waveform can refer to an AudioSource in the same Widget instance. See [Audio node](../reference/nodes/audio.md) and [AudioSource](../reference/widgets/AudioSource.md).
