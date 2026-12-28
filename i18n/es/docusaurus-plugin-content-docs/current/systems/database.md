---
title: "Database y estado narrativo"
sidebar_position: 10
---

Database describe registros reutilizables del juego, no el estado actual de cada instancia. Un registro de objeto puede definir una llave, mientras el inventario registra si el grupo actual posee esa llave. Un interruptor puede expresar que una puerta está desbloqueada sin modificar el registro del objeto.

![Base de datos: el objeto llave del ejemplo.](/img/database-es.png)

| ID de sección | Propósito |
| --- | --- |
| `actors`, `classes` | Personajes y definiciones de progresión. |
| `skills`, `items` | Habilidades y registros consumibles o utilizables. |
| `weapons`, `armors` | Definiciones de equipo. |
| `enemies`, `states` | Enemigos y estados. |
| `commonEvents` | Lógica narrativa reutilizable. |
| `quests`, `lore` | Definiciones de misiones y documentos. |

Interruptores y variables globales pertenecen al estado lógico; los auto-interruptores se dirigen a un Event particular. Los nombres se resuelven mediante datos del proyecto. Los mensajes y nombres del autor no se traducen automáticamente al cambiar el idioma del editor. Localización posee sus propias claves de texto.

System incluye título, oro inicial, moneda, grupo inicial, máximo de objetos (99 inicial), ranuras (20 inicial, rango 1–99), interfaz de guardado y autoguardado opcional al cambiar de escena. La ranura 0 corresponde al autoguardado. Guardar recursos del proyecto y guardar una partida son operaciones distintas.

World Settings guarda, por escena, qué personaje de Database representa al jugador. Sin elegirlo, nadie lo representa y las habilidades de un NPC no tienen a quién afectar.

Los combates entre personajes y enemigos se controlan con [`game.battle`](../reference/api/database-battle.md) o con el comando [Combate de Database](../reference/events/databaseBattle.md).

En Localización, **Traducir lo que falta** rellena con Google o DeepL las traducciones vacías. Necesita una clave del proveedor, nunca sustituye un texto existente y marca lo traducido para que lo revises.

### Diseñar una recogida de llave

Crea un registro de objeto para la llave. Configura un Event o Gameplay Object apropiado para referenciarlo. Al recoger, utiliza un comando de inventario y un interruptor o auto-interruptor para registrar la interacción única; una página posterior puede mostrar otro estado. Prueba primera interacción y repetición; la segunda no debe otorgar otra llave salvo que sea intencional.

Consulta [Events](events.md), [guardado](persistence.md) y [referencia de comandos](../reference/events/index.md).
