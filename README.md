LangBot 🗣️

LangBot is a lightweight chatbot application packaged with Docker for easy deployment.
It runs with both a backend (FastAPI / Uvicorn) and a Streamlit UI.

🚀 Getting Started
1. Prerequisites

Install Docker
 on your system.

Make sure Docker Desktop (or the Docker daemon) is running.

2. Pull the Docker Image

Get the latest LangBot image from Docker Hub:

docker pull urguy01/langbot_docker:latest

3. Run the Container
Option A: Use the same ports (recommended)
docker run -d -p 8000:8000 -p 8501:8501 urguy01/langbot_docker:latest


Backend → http://localhost:8000

Streamlit UI → http://localhost:8501

Option B: Use custom ports

You can map container ports (8000, 8501) to any local ports you prefer:

docker run -d -p 5000:8000 -p 6000:8501 urguy01/langbot_docker:latest


Backend → http://localhost:5000

Streamlit UI → http://localhost:6000

4. Stopping the Container

Check running containers:

docker ps


Stop it:

docker stop <container_id>

5. Build Locally (Optional)

If you want to build the image from source instead of pulling:

git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
docker build -t langbot_docker .
docker run -d -p 8000:8000 -p 8501:8501 langbot_docker