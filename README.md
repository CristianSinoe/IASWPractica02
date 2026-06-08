# Sistema de Pronóstico de Consumo Energético

El proyecto quedó organizado alrededor de tres carpetas principales:

```text
backend/        API FastAPI, lógica de entrenamiento y pruebas
frontend/       Interfaz React + Vite
entrenamiento/  Dataset y artefactos persistentes del modelo
```

## Estado actual

- `backend/` expone:
  - `GET /api/health`
  - `GET /api/dataset/summary`
  - `POST /api/models/train`
  - `GET /api/models/evaluate`
  - `POST /api/predictions`
- `frontend/` consume esos endpoints y ofrece páginas para dashboard, entrenamiento y predicción.
- `entrenamiento/data/` contiene el dataset.
- `entrenamiento/models/` contiene los modelos ya entrenados.

## Cambio importante en entrenamiento

El backend ya no reentrena siempre. Ahora, si encuentra un modelo previo con la misma configuración:

- `model_type`
- `window_size`
- `epochs`
- `batch_size`
- `train_split`
- `dataset_file`

reutiliza ese artefacto y responde con `reused_existing: true`.

## Ejecución local

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Swagger:

```text
http://localhost:8000/docs
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Aplicación:

```text
http://localhost:5173
```

## Docker Compose

Levantar todo:

```bash
docker compose up --build
```

Servicios:

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`

Detener:

```bash
docker compose down
```

El `docker-compose.yml` de la raíz monta `./entrenamiento` dentro del contenedor del backend, así que los modelos entrenados permanecen en disco y no se pierden al recrear contenedores.
