# python-api

Aplicación en Python para consumir una API externa y mostrar resultados.

## Cómo ejecutar

### Opción 1: con Python local
```bash
.venv\Scripts\activate
python app/main.py
```

### Opción 2: con Docker
```bash
docker build -t python-api:latest .
docker run --rm python-api:latest
```

### Opción 3: con Docker Compose
```bash
docker compose up --build
```

## Historial de cambios

### 2026-07-13
- Se creó la estructura base del proyecto.
- Se configuró un entorno virtual con `.venv`.
- Se añadieron las dependencias básicas para consumir la API.
- Se implementó un primer script que consulta una API externa y muestra sus resultados.
- Se establecieron reglas de trabajo para desarrollo incremental, ramas `feature/*`, confirmación previa antes de commit/push y documentación de cambios en este README.
- Se añadió persistencia básica con SQLite para guardar los datos obtenidos de la API.
- Se incorporó una prueba sencilla para validar el almacenamiento en base de datos.
- Se añadió una función para mostrar los posts guardados desde la base de datos en la ejecución principal.
- Se añadió soporte para Docker mediante un `Dockerfile` y un `docker-compose.yml` para ejecutar la app de forma reproducible.
- Se añadió un `.dockerignore` para reducir el contenido enviado a la imagen y acelerar la construcción.
- Se configuró un volumen persistente para la carpeta `data` y así conservar la base de datos SQLite entre reinicios del contenedor.
