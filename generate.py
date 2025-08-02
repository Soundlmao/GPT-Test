import torch
from gpt import GPTLanguageModel, encode, decode

# Load the text data to get the character mappings
with open('input.txt', 'r', encoding='utf-8') as f:
    text = f.read()
chars = sorted(list(set(text)))
stoi = { ch:i for i,ch in enumerate(chars) }
itos = { i:ch for i,ch in enumerate(chars) }

device = 'cuda' if torch.cuda.is_available() else 'cpu'
model = GPTLanguageModel()
model.load_state_dict(torch.load("gpt_shakespeare.pth"))  # Make sure this file exists
model.to(device)
model.eval()

# Generate text
context = torch.zeros((1, 1), dtype=torch.long, device=device)
print(decode(model.generate(context, max_new_tokens=500)[0].tolist()))