# Dice-and-Knowledge

## Getting started (Docker)

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (includes Docker Compose)

### Run the project
From the root folder of the repository:

```bash
docker compose up --build
```

The first run takes a few minutes (Docker downloads Python and installs the dependencies). Later runs are much faster.

### Available services
| Service | URL |
|---|---|
| Backend API | http://localhost:8000 |
| Health check | http://localhost:8000/health |
| API documentation | http://localhost:8000/docs |

### Stop the project
Press `Ctrl + C` in the terminal, then run:

```bash
docker compose down
```