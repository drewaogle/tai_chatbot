#!/bin/sh
# run.sh - build and run tai chatbot
ARGS=$(getopt -o oa -- "$@")
if [[ $? -ne 0 ]]; then
    exit 1
fi

vars=()

USE_OLLAMA=0
USE_ANTHROPIC=0
eval set -- "$ARGS"
while [ : ]; do
  case "$1" in
      -o )
        USE_OLLAMA=1
        shift 1
        ;;
      -a | --bucket)
        USE_ANTHROPIC=1
        shift 2
        ;;
    *)
        break;;
  esac
done

if [ "$USE_OLLAMA" -eq "$USE_ANTHROPIC" ]; then
    echo "Must Select one provider"
    exit 1;
fi

if [ "$USE_ANTHROPIC" -eq 1 ]; then
    if [[ "${ANTHROPIC_API_KEY}z" == "z" ]]; then
        echo "ANTHROPIC_API_KEY not set"
        exit 1;
    fi
    vars+=( -e ANTHROPIC_API_KEY="$ANTHROPIC_API_KEY" )
fi

echo "🤖 Settings Established, Checking Build"

sh ./build.sh

if [ $? -eq 0 ]; then
    echo "🤖 Built, running!"
else
    echo "🤖 Build failed!"
    exit 1
fi


vars+=(-e TAI_OLLAMA=$USE_OLLAMA )
vars+=(-e TAI_ANTHROPIC=$USE_ANTHROPIC )
# expose service on 8090
vars+=(-p 8090:8090 )
vars+=(--name  tai_chatbot )
# use local cache of images (optional)
#vars+=(-v /usr/share/ollama/.ollama:/root/.ollama )

docker run --rm -it "${vars[@]}" drewaogle/tai_chatbot:1.0
