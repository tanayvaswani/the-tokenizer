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

> **Required Docker**

1. Build the docker image

```bash
docker build -t the-tokenizer -f Dockerfile
```

2. Run the docker container

```bash
docker run the-tokenizer
```
