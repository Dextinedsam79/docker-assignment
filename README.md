# Docker Assignment – Love Calculator

## Project Overview

The Love Calculator is a simple web application built with Python and Flask. It accepts two names, generates a compatibility percentage, and saves each calculation in an SQLite database.

The application is containerized using Docker and deployed using Docker Compose.

## Technology Stack

- Python 3.12
- Flask 3.1.2
- SQLite
- Docker
- Docker Compose

## Project Structure

```text
docker-assignment/
├── README.md
└── love-calculator/
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── compose.yaml
    └── screenshots/
```

## Running the Application

Clone the repository:

```bash
git clone https://github.com/Dextinedsam79/docker-assignment.git
cd docker-assignment/love-calculator
```

Build and start the application:

```bash
docker compose up --build -d
```

Open the application in your browser:

```text
http://localhost:5000
```

Check the running container:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f
```

Stop the application:

```bash
docker compose down
```

## Docker Hub Image

The Docker image is published on Docker Hub.

**Repository:** https://hub.docker.com/r/solubah79/love-calculator

Pull the image:

```bash
docker pull solubah79/love-calculator:1.0
```

## Docker Volumes and Data Persistence

The application uses a named Docker volume called `love_data`, mounted at `/app/data` inside the container.

The SQLite database is stored in this directory.

This ensures that calculation records remain available even when the application container is stopped, removed, or recreated.

The volume is preserved when using:

```bash
docker compose down
```

To remove the volume and its stored data, use:

```bash
docker compose down -v
```

## Docker Networking

The application uses a custom Docker bridge network named `love-network`.

Docker Compose creates and manages this network, allowing services attached to it to communicate using their service names.

The current application has one service attached to the network. The network configuration allows additional services to be added later.

## Docker Compose Services

The Compose configuration defines one service:

- **love-calculator:** Builds and runs the Flask application.
- **Port mapping:** Host port 5000 maps to container port 5000.
- **Volume:** `love_data` persists application data.
- **Network:** `love-network` provides container networking.
- **Restart policy:** `unless-stopped`.

## Screenshots

The `love-calculator/screenshots/` directory contains evidence of the Docker implementation:

1. `docker-images.png` – Docker images.
2. `dockerhub-repository.png` – Published Docker Hub repository.
3. `docker-volumes.png` – Docker volume configuration.
4. `docker-network.png` – Docker network configuration.
5. `docker-compose.png` – Docker Compose deployment.

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Building Docker images using a Dockerfile.
- Running containerized applications.
- Publishing and pulling images from Docker Hub.
- Creating persistent storage with Docker volumes.
- Configuring Docker bridge networks.
- Managing application services with Docker Compose.

---

**GitHub Repository:** https://github.com/Dextinedsam79/docker-assignment

**Docker Hub:** https://hub.docker.com/r/solubah79/love-calculator
