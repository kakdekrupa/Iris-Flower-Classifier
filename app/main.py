from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import joblib
import numpy as np
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "model", "model.pkl")
model = joblib.load(MODEL_PATH)

app = FastAPI(
    title="Iris Classifier API",
    description="Predicts iris flower species from measurements.",
    version="1.0.0"
)

class IrisInput(BaseModel):
    sepal_length: float = Field(..., gt=0, le=15, description="Sepal length in cm")
    sepal_width: float = Field(..., gt=0, le=15, description="Sepal width in cm")
    petal_length: float = Field(..., gt=0, le=15, description="Petal length in cm")
    petal_width: float = Field(..., gt=0, le=15, description="Petal width in cm")

class PredictionOutput(BaseModel):
    predicted_class: int
    class_name: str
    confidence: float

CLASS_NAMES = ["setosa", "versicolor", "virginica"]

@app.get("/")
def read_root():
    return {"message": "Iris Classifier API is running. Go to /docs to test it."}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictionOutput)
def predict(data: IrisInput):
    try:
        features = np.array([[
            data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        ]])
        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]
        confidence = float(np.max(probabilities))

        return PredictionOutput(
            predicted_class=int(prediction),
            class_name=CLASS_NAMES[int(prediction)],
            confidence=round(confidence, 4)
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction failed: {str(e)}")
    
