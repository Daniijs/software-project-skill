# Implementación, pruebas y operación

Reproduce el flujo con un ejemplo representativo. Identifica el criterio de aceptación de mayor riesgo y elige una prueba que pueda fallar si ese comportamiento se rompe.

| Riesgo | Comprobación adecuada |
|---|---|
| Regla de cálculo o límite | Prueba unitaria con valores justo por debajo, en el límite y por encima. |
| Desacuerdo entre componentes | Prueba de integración desde el consumidor hasta la dependencia o su contrato. |
| Permisos por cuenta | Comprueba con datos sintéticos el acceso del propietario y el rechazo a otra cuenta. |
| Duplicados y reintentos | Repite una petición e intercala dos operaciones. Verifica el resultado persistido. |
| Flujo visible o experiencia confusa | Recorre el caso en la interfaz real, incluidos el error y la recuperación. |
| Tiempo de respuesta | Mide el recorrido con el volumen y entorno acordados. |

Ejecuta la compilación, análisis y tests que correspondan al stack existente. Interpreta cobertura junto a los escenarios comprobados. Registra versión, entorno y resultado. Distingue superado, fallido, bloqueado y pendiente. Tras una corrección, repite el caso original antes de declararlo superado.

Para un cambio generado con IA revisa decisiones, dependencias, nombres de campos y compatibilidad contra el proyecto real. Una prueba generada a partir del mismo supuesto erróneo puede pasar: contrasta al menos el comportamiento crítico con un ejemplo aportado por el usuario o con el contrato acordado.

En CI ejecuta las comprobaciones reproducibles y conserva el resultado asociado al commit. Si el encargo incluye despliegue, identifica configuración por entorno, migraciones y señal de éxito. Comprueba después una operación representativa. Un endpoint de salud puede responder mientras la integración principal falla.

Ejemplo: si una consulta a un proveedor devuelve un error genérico, separa la autenticación del usuario de la autenticación entre servicios. Consulta el estado devuelto por el proveedor y la traza de esa operación. Tras corregir configuración, repite la consulta con datos de prueba. La verificación concluye al recibir el resultado esperado del flujo completo.
