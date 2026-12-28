---
title: "Century Blueprint"
sidebar_position: 4
---

Blueprint es infraestructura de grafos tipados. En esta revisión el consumidor Widget proporciona sus operaciones, referencias y eventos. El núcleo no necesita conocer cómo Widget Designer dibuja un control.

![Grafo de eventos del Widget del ejemplo.](/img/widget-blueprint-es.png)

## Ejecución y datos

Los pins de flujo describen control de ejecución. Los pins de datos transportan valores tipados. Las operaciones puras producen valores; los efectos modifican estado externo; las operaciones latentes pueden suspender la ejecución. Una conexión debe respetar tipos: un tipo de datos serializable puede conectarse a JSON, color puede conectarse a string y una referencia de control debe satisfacer el conjunto permitido por el destino. Otras conversiones requieren operaciones explícitas.

Las referencias vivas identifican instancias, animaciones o controles. No son valores JSON serializables ordinarios. Una referencia a un recurso es distinta de una referencia a una instancia montada.

## Compilación y planificación

La compilación valida identidades de grafos, firmas y conexiones, y reporta diagnósticos con contexto de grafo, nodo y pin. Un planificador cooperativo ejecuta el programa. En el runtime inspeccionado sus valores predeterminados son 2048 instrucciones por presupuesto, 256 contextos y 1.000.000 de instrucciones por ejecución. Un tick avanza el tiempo y despierta esperas elegibles. Las llamadas síncronas no pueden exceder el presupuesto restante; la cancelación separa continuaciones pendientes. Se rechaza la ejecución reentrante en los casos comprobados por el planificador.

## Conectar un evento

Por ejemplo, un evento de Button puede llamar un setter de propiedad Widget. La salida de flujo del evento se conecta a la entrada de ejecución del setter, y una referencia al control destino se conecta a Target. El valor debe tener el tipo de la propiedad. No utilices un recurso Widget arbitrario como control destino. El ejemplo es un grafo conceptual; no se ha probado su autoría ni ejecución aquí.

Consulta la [referencia de operaciones estáticas y derivadas](../reference/blueprint/index.md) y las [operaciones dependientes de recursos](../reference/blueprint/dynamic.md).
