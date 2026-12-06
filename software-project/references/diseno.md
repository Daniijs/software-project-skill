# Diseño y decisiones

Empieza por el recorrido crítico y marca las fronteras entre usuario, aplicación, almacenamiento y servicios externos. Dibuja el contexto o los contenedores C4 cuando la conversación requiera entender qué se despliega y quién se comunica con quién. Usa una secuencia para mostrar esperas, reintentos o fallos parciales. Un diagrama de estados sirve cuando el orden de los cambios importa.

En una interfaz identifica el camino principal y qué ve el usuario cuando no hay datos, falta un permiso o falla una operación. En una CLI o biblioteca esto equivale a ejemplos de entrada, salida, errores y compatibilidad. Un prototipo pequeño puede aclarar una decisión antes de construirla.

Para cada dato compartido concreta propietario, identificador estable, ciclo de vida y reglas que deben mantenerse incluso con dos operaciones simultáneas. Decide dónde se garantizan. Ejemplo: una restricción de unicidad en la base de datos puede impedir una doble reserva aunque dos clientes vean libre el mismo horario.

Registra un ADR si la decisión afecta a varios componentes, cuesta deshacerla o requiere explicar una renuncia. Compara alternativas viables con restricciones reales de carga, personal y operación. Indica qué señal justificaría revisar la elección.

En proyectos existentes inventaría consumidores conocidos y datos históricos. Para cambios incompatibles prevé un periodo de convivencia, una verificación de los datos migrados y el punto a partir del cual revertir requiere restauración. En sistemas con datos sensibles, delimita quién puede leer, modificar y exportar cada recurso.
