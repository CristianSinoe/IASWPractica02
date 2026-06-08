# Entrenamiento

Esta carpeta concentra los insumos y artefactos persistentes del modelo:

- `data/`: dataset de entrada.
- `models/`: modelos `.keras`, escaladores `.pkl` y metadatos `.json`.

El backend ahora reutiliza un modelo ya entrenado cuando encuentra artefactos con la misma configuración de entrenamiento.
