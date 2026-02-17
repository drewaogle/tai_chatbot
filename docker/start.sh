#!/bin/bash

if [ ! -z "$TAI_OLLAMA" ]; then
    echo "🤖 Using Ollama, starting server .. "
    ollama serve >/dev/null 2>&1  &
    sleep 2;
    # make sure it's running before ui is available
    ollama pull llama3.1:latest
    ollama run llama3.1:latest
    echo "🤖 Ok! Ollama ready"
    sleep 2;
elif [ ! -z "$TAI_ANTHROPIC"]; then
    echo "🤖 Using Anthoripic"
fi

. tai/bin/activate
python3 app.py

echo "🤖 Bye!"
