from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
from app.config import MODEL_NAME

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.bfloat16,
    device_map="auto"
)

def generate_response(prompt):

    inputs = tokenizer(prompt, return_tensors="pt").to("cuda")

    output = model.generate(
        **inputs,
        max_new_tokens=300,
        temperature=0.7
    )

    return tokenizer.decode(output[0], skip_special_tokens=True)