# Frontend del Sistema de Pronóstico Energético

Interfaz construida con `React`, `Vite` y `TypeScript` para consumir el backend FastAPI del proyecto.

## Estructura

```text
frontend/
  src/
  public/
  package.json
  vite.config.ts
  Dockerfile
```

## Configuración

En desarrollo, el frontend usa el proxy de Vite para evitar problemas de CORS con FastAPI.

Para builds fuera de desarrollo, define la URL base del backend:

```bash
VITE_API_BASE_URL=http://localhost:8000
VITE_BACKEND_PROXY_TARGET=http://127.0.0.1:8000
```

Puedes copiar `frontend/.env.example` a `frontend/.env`.

## Instalar y ejecutar

```bash
cd frontend
npm install
npm run dev
```

La aplicación se sirve normalmente en:

```bash
http://localhost:5173
```

En Docker Compose, el proxy interno apunta automáticamente a `http://backend:8000`.

## Funcionalidades

- Estado del backend.
- Resumen del dataset.
- Entrenamiento de modelos `RNN` y `LSTM`.
- Evaluación de modelos entrenados.
- Generación de predicciones.
- Visualización en gráfica y tabla.
