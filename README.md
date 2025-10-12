# The Tokenizer

A text encoding/decoding server built using FastAPI and Python.

## Setup

### Requirements

1. uv package manager
2. Python >= 3.12
3. Docker (Optional)

### Development Instructions

1. Clone the repository

```bash
git clone git@github.com:tanayvaswani/the-tokenizer.git
```

2. Checkout the directory

```bash
cd the-tokenizer/
```

3. Install all the dependencies

```bash
uv sync
```

4. Start the development server

```bash
uv run fastapi dev
```

### Production Instructions (Using Docker)

> [!IMPORTANT]
> These instructions require Docker.

1. Build the docker image

```bash
docker build -t the-tokenizer -f Dockerfile
```

2. Run the docker container

```bash
docker run the-tokenizer
```

### Development Instructions (Using Docker Compose)

1. Start the app with hot reloading

```bash
docker compose up --watch
```

2. Stop all the services

```bash
docker compose down -v
```

3. Access the shell of a service

```bash
docker compose run the-tokenizer /bin/bash
```

### Production Instructions (Using Docker Compose)

1. Start the app with hot reloading

```bash
docker compose up -d
```

2. Stop all the services

```bash
docker compose down -v
```
