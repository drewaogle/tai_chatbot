#!/bin/sh
# build.sh - build tai chatbot
mkdir -p docker/src
cp -r src docker/src
docker build -f docker/Dockerfile docker -t drewaogle/tai_chatbot:1.0
