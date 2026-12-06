# software-project

[English](README.md) · Español

Skill en español para llevar una idea de software hasta una entrega verificable o continuar un repositorio existente. Sirve para aplicaciones, servicios, bibliotecas, herramientas de línea de comandos y automatizaciones. El proceso se adapta al riesgo y al tamaño del cambio.

## Uso

Descarga [**software-project-es.zip**](https://github.com/Daniijs/software-project-skill/releases/latest/download/software-project-es.zip) o copia la carpeta [software-project](software-project). Contiene las instrucciones y sus referencias. Funciona sin dependencias de ejecución, cuentas externas ni un stack predeterminado.

- **Claude Code:** copia la carpeta en `.claude/skills/` del proyecto.
- **Codex:** copia la carpeta en `.agents/skills/` del proyecto.
- **Otros asistentes, incluidos Antigravity y ChatGPT:** si tu entorno permite importar skills, utiliza la carpeta o el ZIP según su interfaz. En un chat con acceso a archivos, adjunta el contenido e indica «Sigue SKILL.md y consulta las referencias cuando corresponda». Este modo depende de que el asistente pueda leer los archivos.
- Si el asistente ya tiene acceso al clon, basta con señalarle `software-project/SKILL.md`.

## Ejemplos

- «Quiero una herramienta para organizar fotografías. Define la primera entrega que pueda probar en una carpeta de ejemplo».
- «Retoma este servicio de reservas y añade cancelaciones. Revisa primero las reglas y pruebas existentes».
- «La API responde al health check pero el usuario no puede completar una compra. Ayúdame a localizar el fallo y verificar la recuperación».

## Comprobar el comportamiento

Con el primer ejemplo, busca una prueba reversible sobre archivos de muestra. Con el segundo, comprueba que el agente identifica quién puede cancelar, el estado persistido y el comportamiento al repetir la operación. Con el tercero, espera evidencia del flujo de compra antes de declarar la recuperación. Si solo se solicita un plan, la respuesta debe mantenerse en planificación.

Las mejoras se pueden proponer mediante issues o pull requests. Incluye una situación reproducible y qué decisión debería tomar mejor el asistente. Licencia MIT.
