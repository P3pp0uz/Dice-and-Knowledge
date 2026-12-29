# Dice & Knowledge

An educational board game with an AI Game Master: roll the d20, face events and answer questions to reach the boss.

## Getting started (Docker)

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (includes Docker Compose)

### AI key (optional)
The game uses the Groq API for its AI agents. To use the real AI, create a file called `.env` in the root folder with:

```
GROQ_API_KEY=your_groq_key
```

You can get a free key at [console.groq.com](https://console.groq.com). **Never commit this file** (it is already in `.gitignore`). Without a key the project still starts and uses a fake AI.

### Run the project
From the root folder of the repository:

```bash
docker compose up --build
```

The first run takes a few minutes (Docker downloads Python and Node.js and installs the dependencies). Later runs are much faster.

### Available services
| Service | URL |
|---|---|
| Game (frontend) | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| Health check | http://localhost:8000/health |
| API documentation | http://localhost:8000/docs |

### Run the tests

```bash
docker compose run --rm backend python -m pytest -v
```

The tests always use the fake AI and an in-memory database (see `backend/tests/conftest.py`), so they are fast and free even if a Groq key is set.

### Live reload
The source folders are shared with the containers: when you save a file, the backend restarts and the page reloads by itself. Run `docker compose up --build` again only after changing `requirements.txt`, `package.json` or a Dockerfile.

### Stop the project
Press `Ctrl + C` in the terminal, then run:

```bash
docker compose down
```