---
title: "Persistencia del proyecto y partidas"
sidebar_position: 11
---

La persistencia del proyecto escribe datos de autoría: escenas, recursos y ajustes. Una partida guarda estado lógico y mundial de ejecución. No uses una ranura como respaldo de tu proyecto ni esperes que Play sobrescriba la escena de autoría.

El gestor captura interruptores, variables, auto-interruptores, estado lógico, tiempo, inventario, estados de personajes y enemigos, miembros del grupo y diario. El host aporta estado del mundo. La carga valida la restauración mundial, captura estado previo, restaura lo guardado e intenta revertir si falla. Si también falla la reversión, el error es explícito; no es correcto prometer recuperación universal.

Las ranuras ordinarias van desde 1 hasta el máximo configurado; la 0 es autoguardado. `game.save.canSave` controla el acceso al guardado ordinario; autoguardado es una excepción. Cargar una ranura vacía devuelve false. Una carga en curso rechaza otra; guardar también devuelve false mientras el gestor está ocupado. Un fallo de almacenamiento se informa y guardar devuelve false.

```js
async function checkpoint() {
  const ok = await game.save.save(1, { name: 'Checkpoint' });
  if (!ok) game.log('No se guardó el checkpoint');
}
```

El ejemplo utiliza la ranura 1 y por tanto la sobrescribe al tener éxito. Define una política deliberada de ranuras en un juego real. Los datos deben ser serializables; no guardes handles vivos como referencias persistentes. Consulta [SaveApi](../reference/api/save.md).
