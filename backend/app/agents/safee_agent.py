from app.llm.llama_engine import generate_response
from app.memory.vector_store import search_memory, save_memory
from app.config import SYSTEM_PROMPT

def chat(user_input):

    memory = search_memory(user_input)

    prompt = f"""
{SYSTEM_PROMPT}

Previous memory:
{memory}

User: {user_input}

Safee:
"""

    response = generate_response(prompt)

    save_memory(user_input)

    return response