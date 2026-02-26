#!/bin/bash
# curl -fsSL https://ollama.com/install.sh | sh

if [ ! -d ./.venv ]; then
    python -m venv .venv
else 
    echo ".venv already exists!"
fi

docker-compose up -d