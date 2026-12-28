## Getting started (Docker)

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (includes Docker Compose)

### AI key (optional)
The game uses the Groq API for its AI agents. To use the real AI, create a file called `.env` in the root folder with:

```
GROQ_API_KEY=your_groq_key
```

You can get a free key at [console.groq.com](https://console.groq.com). **Never commit this file** (it is already in `.gitignore`). Without a key the project still starts, and the tests use a fake AI.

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

### Stop the project
Press `Ctrl + C` in the terminal, then run:

```bash
docker compose down
```