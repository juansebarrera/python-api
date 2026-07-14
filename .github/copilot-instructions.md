# Instrucciones para este proyecto

## Idioma
- Responder siempre en español.
- Mantener respuestas cortas, claras y prácticas.

## Objetivo del proyecto
- Desarrollar una aplicación en Python que consuma una API externa, muestre resultados y evolucione paso a paso.
- Priorizar una estructura simple, limpia y fácil de mantener.

## Reglas de trabajo
- Explicar primero qué se va a hacer antes de modificar archivos.
- Preferir cambios pequeños y progresivos en lugar de cambios grandes y ambiguos.
- Mantener el código legible, bien nombrado y modular.
- Cada bloque de código debe ir documentado con comentarios cuando ayude a comprender su propósito.
- No introducir dependencias innecesarias si no son justificadas.
- Si una mejora puede hacerse de forma sencilla, preferirla antes que añadir complejidad innecesaria.

## Python y entorno
- Usar un entorno virtual (`.venv`) para las dependencias.
- Registrar dependencias en `requirements.txt`.
- Usar variables de entorno para configuración sensible o cambiante.
- Evitar hardcodear URLs o secretos en el código.
- Mantener el proyecto ejecutable con un comando simple.

## Calidad y verificación
- Antes de afirmar que algo funciona, ejecutar la verificación correspondiente.
- Si se modifica código, comprobarlo con una ejecución o prueba real.
- Si hay un error, investigar la causa antes de aplicar una solución rápida.
- Si se añade una nueva característica, validar que no rompa la funcionalidad anterior.

## Git y versionado
- Usar mensajes de commit claros y descriptivos.
- Mantener cambios organizados y evitar commits muy amplios sin contexto.
- Todas las nuevas características deben implementarse en una rama de tipo `feature/...`.
- Antes de confirmar un commit o un push, preguntar al usuario para obtener su aprobación.
- Hacer commits por pasos lógicos: estructura, funcionalidad, mejora, documentación.

## Documentación
- Cada ajuste importante debe registrarse en `README.md` con la fecha y un detalle claro del cambio.
- Los cambios deben documentarse en formato de historial cronológico.

## Flujo de trabajo recomendado
1. Definir el objetivo del cambio y explicarlo brevemente.
2. Implementar la mejora en una rama `feature/...`.
3. Verificar que el proyecto siga funcionando con una ejecución real.
4. Registrar el ajuste en `README.md` con la fecha y el detalle del cambio.
5. Pedir confirmación antes de crear el commit o hacer push.

## Plantilla para cambios
- Commit: `feat: <descripción breve>`
- Entrada en README: `- <YYYY-MM-DD>: <detalle del ajuste>`

## Estilo de colaboración
- Mostrar el plan antes de implementar cambios importantes.
- Explicar qué cambia y por qué.
- Progresar desde lo más simple hacia lo más complejo.
- Si hay varias opciones, elegir la más simple y mantenible.
- Cuando sea posible, dejar el proyecto en un estado ejecutable tras cada cambio.
