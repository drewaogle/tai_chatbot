#!/bin/bash

args=()

if [ "$TAI_OLLAMA" -ne 0 ]; then
    echo "🤖 Using Ollama, starting server .. "
    ollama serve >/dev/null 2>&1  &
    sleep 2;
    # make sure it's running before ui is available
    ollama pull llama3.1:latest
    ollama run llama3.1:latest "test"
    echo "🤖 Ok! Ollama ready"
    sleep 2;
    args+=( --backend ollama)
elif [ "$TAI_ANTHROPIC" -ne 0 ]; then
    echo "🤖 Using Anthoripic"
    args+=( --backend anthropic)
fi

# must serve on all interfaces for docker image
export GRADIO_SERVER_NAME="0.0.0.0"

. tai/bin/activate
python3 src/app.py "${args[@]}"

echo "🤖 Bye!"
