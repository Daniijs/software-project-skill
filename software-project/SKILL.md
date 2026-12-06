---
name: software-project
description: Guía proyectos de software nuevos y existentes desde una necesidad hasta una entrega verificable. Úsala para definir alcance, planificar incrementos, decidir arquitectura, coordinar implementación y pruebas o preparar una entrega. Los cambios puntuales pueden seguir directamente el flujo habitual del repositorio.
---

# Ingeniería de proyectos de software

Trabaja en el idioma del usuario y conserva los nombres y convenciones del proyecto. Parte del resultado que alguien necesita obtener. La persona responsable decide los objetivos, los compromisos de producto y el riesgo aceptable. La IA aporta alternativas, ejecuta el trabajo autorizado y presenta evidencia comprobable.

## Encuentra el punto de entrada

- **Idea nueva.** Identifica usuario, situación, resultado observable y restricciones materiales. Resume una primera entrega que alguien pueda usar. Expón los supuestos reversibles y pregunta solo por decisiones cuya respuesta cambie el alcance o la viabilidad.
- **Proyecto en marcha.** Lee las instrucciones locales, README, gestor de tareas y configuración de build y CI disponibles. Sigue un recorrido desde su entrada hasta el almacenamiento o la salida. Contrasta documentación, implementación y pruebas. Distingue lo comprobado de lo inferido. Parte de la siguiente necesidad pendiente.
- **Proyecto bloqueado.** Identifica el último estado conocido que funcionaba y recoge evidencia en el punto de fallo. Busca primero una reproducción inocua con datos de prueba. Propón el cambio más pequeño que resuelva la causa y comprueba el recorrido original.
- **Petición acotada a una fase.** Entrega el análisis, diseño, plan o revisión solicitado. Una conversación sobre posibilidades mantiene ese alcance hasta que el usuario pida ejecución.

## Elige el siguiente incremento

1. Expresa quién podrá hacer qué y qué observación demostrará que funciona. Para una biblioteca, el usuario puede ser otro programa. Para un proceso por lotes, el resultado puede ser un archivo o un evento.
2. Elige un recorrido completo y pequeño. Ordena el resto por valor, dependencias, incertidumbre y coste de cambiar una decisión. Una prueba de viabilidad puede preceder a la implementación si resuelve una duda decisiva.
3. Enlaza la necesidad, la decisión relevante, el cambio y su prueba en las herramientas que ya usa el equipo. Una issue con ejemplos y un PR enlazado suelen bastar. Mantén cada dato en un lugar que alguien vaya a actualizar.
4. Adapta la profundidad al riesgo. Para una utilidad local comprueba ejemplos y recuperación ante errores. Para datos compartidos, operaciones irreversibles o dinero, explicita permisos, invariantes, concurrencia, migración y recuperación según correspondan.

## Ejecuta el recorrido acordado

- Para descubrir requisitos y dividir alcance, consulta [Producto y backlog](references/producto.md).
- Para definir interfaces, UX, datos, arquitectura o una migración, consulta [Diseño y decisiones](references/diseno.md).
- Para llevar un cambio hasta una entrega comprobada, consulta [Implementación, pruebas y operación](references/entrega.md).
- Usa las [plantillas breves](assets/plantillas.md) cuando el equipo necesite registrar una historia, decisión o entrega. Adapta sus campos a la decisión concreta.

Antes de modificar, identifica quién depende del comportamiento actual. Implementa a través de la entrada que usa realmente el consumidor. Reutiliza el flujo de ramas, revisión y pruebas del equipo. Si tienes acceso al entorno, ejecuta las comprobaciones pertinentes y recoge sus resultados. Si trabajas solo en chat, entrega contenido aplicable y distingue lo propuesto de lo ejecutado.

El permiso para trabajar en local y el permiso para publicar, desplegar o modificar servicios externos dependen del encargo. Respeta las autorizaciones ya dadas. Para una decisión con consecuencias irreversibles, concreta el efecto y el modo de recuperación antes de actuar.

Cierra con el resultado que puede usar el usuario, la evidencia y las limitaciones que afectan a la entrega. Si el trabajo continúa en otra sesión, conserva la decisión pendiente y el próximo paso en el lugar de seguimiento existente.
