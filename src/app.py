#!/bin/env python3
# tai_chatbot/app.py - implements a simple chatbot with hardcoded messages

import gradio as gr
from argparse import ArgumentParser
import logging

logging.basicConfig( level=logging.INFO )
logger = logging.getLogger(__name__)

# hardcoded chatbot questions and associated answers
hardcoded = [
        {
            "question": "What does the eligibility verification agent (EVA) do?",
            "answer": "EVA automates the process of verifying a patient’s eligibility and benefits information in real-time, eliminating manual data entry errors and reducing claim rejections."
        },
        {
            "question": "What does the claims processing agent (CAM) do?",
            "answer": "CAM streamlines the submission and management of claims, improving accuracy, reducing manual intervention, and accelerating reimbursements."
        },
        {
            "question": "How does the payment posting agent (PHIL) work?",
            "answer": "PHIL automates the posting of payments to patient accounts, ensuring fast, accurate reconciliation of payments and reducing administrative burden."
        },
        {
            "question": "Tell me about Thoughtful AI's Agents.",
            "answer": "Thoughtful AI provides a suite of AI-powered automation agents designed to streamline healthcare processes. These include Eligibility Verification (EVA), Claims Processing (CAM), and Payment Posting (PHIL), among others."
        },
        {
            "question": "What are the benefits of using Thoughtful AI's agents?",
            "answer": "Using Thoughtful AI's Agents can significantly reduce administrative costs, improve operational efficiency, and reduce errors in critical processes like claims management and payment posting."
        }
]


def get_args():
    p = ArgumentParser()
    p.add_argument('--backend',choices=['ollama','anthropic'])
    return p.parse_args()

is_ollama = False
backend = None
history = []

from copy import deepcopy

# gradio callback trigged on user message from frontend
def handle_response( message:str, gr_history: list[dict]) -> str:
    logger.info(f"Message is {message}")

    # handle hardcoded.
    if message in map( lambda hc: hc["question"], hardcoded ):
        # synthesize as conversation to ensure context for LLM messages.
        history.append({"role":"user","content":message})
        response=next(filter(lambda hc: hc["question"] == message , hardcoded))["answer"]
        history.append({"role":"assistant","content":response})
    else:

        if is_ollama:
            history.append({"role":"user", "content":message})

            ollama_result = backend.chat(
                    stream=False,
                    model="llama3.1:latest",
                    messages=history,
                    think=False
                    )
            response = ollama_result.message.content
            history.append({"role":"assistant","content":response})
        else:
            history.append({"role":"user", "content":message})
            anthropic_result = backend.messages.create(
                    model="claude-sonnet-4-5-20250929",
                    max_tokens=1024,
                    system="You are an assistant for Thoughtful AI",
                    messages = history
                    )
            response = anthropic_result.content[0].text
            history.append({"role":"assistant","content":response})


    logger.info(f"Response is {response}")
    yield response 

with gr.Blocks(title="Thoughtful AI Customer Support Chatbot",
        theme=gr.themes.Glass()) as tai_chatbot:
    chat = gr.ChatInterface(
            fn=handle_response,
            type="messages",
            examples=["Help me with Thoughtful AI",
            "What can you tell me about Thoughtful AI?"],
            cache_examples=False
    )


if __name__ == "__main__":
    args = get_args()

    if args.backend == 'ollama':
        import ollama
        backend = ollama
        is_ollama = True
    else:
        import anthropic
        backend = anthropic.Anthropic()

    tai_chatbot.launch(server_port=8090)

