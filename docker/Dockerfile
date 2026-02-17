FROM ubuntu:24.04
RUN apt-get update
RUN apt-get install -y --no-install-recommends curl python3 python3-venv zstd
RUN curl -sSfL https://ollama.com/install.sh | sh
RUN mkdir /app
WORKDIR /app
RUN python3 -m venv tai
RUN . tai/bin/activate && pip install "gradio<6.0" anthropic ollama
COPY start.sh /
COPY src /app
ENTRYPOINT [ "bash", "/start.sh" ]
