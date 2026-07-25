# Iris Classifier — MLOps Capstone

A production-style ML web app: FastAPI backend + Streamlit frontend, containerized with Docker, deployed on Render.

## Live Demo
- API docs: https://iris-flower-classifier-zwa6.onrender.com/
- Frontend: https://iris-flower-classifier-cpaw9cuv9oexuebhnuhh2d.streamlit.app/

## Project Structure
- `/model` — trained model (.pkl)
- `/app/main.py` — FastAPI backend
- `/app/dashboard.py` — Streamlit frontend
- `Dockerfile` — container build instructions
- `requirements.txt` — Python dependencies

## Run Locally

1. Clone the repo and create a virtual environment:
   git clone https://github.com/kakdekrupa/Iris-Flower-Classifier.git
   cd Iris-Flower-Classifier
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate

2. Install dependencies:
   pip install -r requirements.txt

3. Run the backend:
   uvicorn app.main:app --reload --port 8000

4. In a second terminal, run the frontend:
   streamlit run app/dashboard.py

## Run With Docker

   docker build -t iris-api .
   docker run -d -p 8000:8000 iris-api

## API Usage

POST /predict
Request body:
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}

Response:
{
  "predicted_class": 0,
  "class_name": "setosa",
  "confidence": 0.98
}
