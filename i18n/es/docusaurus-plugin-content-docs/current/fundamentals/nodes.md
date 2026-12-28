---
title: "Nodos, escenas y prefabs"
sidebar_position: 2
---

## Composición

Node organiza la identidad, los hijos, los scripts y las señales. Node3D añade transformación espacial. La relación padre-hijo organiza objetos de escena; no equivale a la herencia de un tipo registrado. Por ejemplo, AnimationTree especializa Mesh3D, pero puede colocarse en otra jerarquía de escena.

![Ventana Añadir nodo: tipos de nodo, búsqueda e información.](/img/add-node-es.png)

Utiliza un cuerpo físico con CollisionShape3D compatible para colisiones y Mesh3D para geometría visible. Una malla visible no equivale automáticamente a una forma física. Area3D monitoriza solapamientos físicos, mientras que Trigger activa acciones de gameplay configuradas.

## Escenas vinculadas y prefabs

Una instancia de escena vinculada apunta a una escena fuente; edita el contenido vinculado en origen. Las referencias cíclicas no son válidas. Los prefabs son recursos reutilizables con una raíz única. Prefab Mode suspende la escena activa y monta el árbol del prefab en el mismo editor. No crea otra escena persistente. Al regresar restaura el contexto, las cámaras y la selección válida.

El borrador del prefab tiene un historial de edición independiente. Publicar una revisión puede reiniciar el historial de la escena suspendida para no recuperar estados obsoletos. Play y las operaciones exclusivas de escena o terreno se restringen en Prefab Mode. Arrastrar otro prefab incorpora su árbol en vez de establecer un vínculo anidado; se rechaza la autorreferencia.

El catálogo editorial proyecta las definiciones productivas de nodos. Las categorías no son tipos de nodo. Algunos tipos anteriores siguen siendo legibles sin aparecer en Add Node: `group`, `primitive` y `spawn`. El terreno y las instancias de escena utilizan rutas especializadas de creación.

## Datos del proyecto

El proyecto utiliza un manifiesto `project.lfproj` y recursos independientes. La publicación incremental de la copia de trabajo y la persistencia confirmada del proyecto son responsabilidades distintas. Evita editar identificadores o formatos mediante suposiciones; utiliza las herramientas del editor correspondientes.

Consulta la [referencia de nodos](../reference/nodes/index.md) y el [orden de ejecución](execution-order.md).
