\# Docker FastAPI Demo



A simple FastAPI application containerized using Docker.



\## 🚀 Project Overview



This project demonstrates how to:



\- Build a FastAPI REST API

\- Create a Docker image

\- Run a FastAPI application inside a Docker container

\- Expose the application on port 8000

\- Use FastAPI Swagger documentation

\- Add a health-check endpoint



\## 🛠️ Technologies Used



\- Python 3.12

\- FastAPI

\- Uvicorn

\- Docker

\- Docker Desktop

\- WSL 2



\## 📁 Project Structure



```text

docker-fastapi-demo/

│

├── app.py

├── Dockerfile

├── requirements.txt

├── README.md

└── .gitignore
Home
GET /

Response:

{
  "message": "Docker Demo API is running"
}
Health Check
GET /health

Response:

{
  "status": "healthy"
}
Swagger Documentation
GET /docs

Open:

http://localhost:8000/docs
🐳 Docker Setup
Build the Docker image
docker build -t docker-demo-api .
Run the container
docker run -d --name docker-demo-api-container -p 8000:8000 docker-demo-api
Check running containers
docker ps
Stop the container
docker stop docker-demo-api-container
Start the container again
docker start docker-demo-api-container
View container logs
docker logs docker-demo-api-container
🌐 Access the Application

After starting the container:

Application:

http://localhost:8000

Health Check:

http://localhost:8000/health

Swagger UI:

http://localhost:8000/docs


