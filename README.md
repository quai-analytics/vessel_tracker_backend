# vessel_tracker_backend

Backend en FastAPI para capturar posiciones desde AIS Stream y exponerlas vía API para un frontend (Vite/Cloudflare).

## Variables de entorno

Copia el ejemplo y ajusta valores:

- `.env` (ver [.env.example](.env.example))

Requeridas:

- `AIS_STREAM_KEY`
- `MONGODB_URI`

## Ejecutar local

1. Crear entorno virtual e instalar dependencias.
2. Ejecutar:

`uvicorn app.main:app --reload`

La API estará disponible en `http://localhost:8000/api`.

## Endpoints

- `POST /api/capture?count=10` Captura N reportes desde el stream y guarda en MongoDB.
- `GET /api/ships/latest?limit=200` Última posición por MMSI.
- `GET /api/ships/{mmsi}?limit=100` Historial por MMSI.
- `GET /api/health`

## Cloud Run

Usa el Dockerfile incluido. Expone por defecto en el puerto `8080`.