# Iris Classifier - Docker Deployment

Este proyecto demuestra cómo desplegar un modelo de Machine Learning usando Docker. Incluye un clasificador Random Forest entrenado con el dataset Iris, exportado a formato ONNX y servido mediante una API REST con Flask.

## 📋 Descripción

El proyecto consta de tres componentes principales:

1. **Entrenamiento del modelo** (`train.py`): Entrena un Random Forest con el dataset Iris y lo exporta a ONNX
2. **API de inferencia** (`app.py`): Servidor Flask que expone el modelo mediante un endpoint REST
3. **Containerización** (`Dockerfile`): Configuración Docker para despliegue

## 🛠️ Tecnologías

- Python 3.13
- scikit-learn
- ONNX Runtime
- Flask
- Docker

## 📁 Estructura del Proyecto

```
iris-classifier-docker/
├── train.py                 # Script de entrenamiento
├── app.py                   # API Flask
├── Dockerfile              # Configuración Docker
├── requirements.txt        # Dependencias Python
├── model_artifacts/        # Modelos exportados
│   └── rf_iris.onnx
├── sample_payload.json     # Ejemplo de request
└── metrics.json           # Métricas del modelo
```

## 🚀 Uso

### Construcción de la imagen Docker

```bash
docker build -t iris-classifier .
```

# Ejecutar con --rm (auto-limpieza)
```
docker run --rm -p 8080:8080 iris-classifier
```

### Ejecución del contenedor

```bash
docker run -p 8080:8080 iris-classifier
```

### Realizar predicciones

```bash
curl -X POST http://localhost:8080/invocations -H "Content-Type: application/json" -d @sample_payload.json
```

```powershell
curl.exe -X POST http://localhost:8080/invocations -H "Content-Type: application/json" -d "@sample_payload.json"
```

## 📊 Respuesta Esperada

```json
{
  "prediction":[2,0,2,1,0,0,2,2,0,1,0,2,0,0,0,2,2,0,2,0,1,2,2,2,1,1,1,1,1,1,2,2,0,0,1,2,2,2],
  "model_accuracy": "89.47%"
}
```

## 🔧 Desarrollo Local

### Instalación de dependencias

```bash
pip install -r requirements.txt
```

### Entrenar el modelo

```bash
python train.py
```

### Ejecutar la API localmente

```bash
python app.py
```

## 📝 Notas

- El modelo se entrena con el dataset Iris (clasificación de flores en 3 especies)
- El formato ONNX permite portabilidad entre diferentes frameworks
- La API corre como usuario no-root por seguridad
- El endpoint `/invocations` acepta datos en formato JSON

## 📄 Licencia

Este es un proyecto de demostración para propósitos educativos.