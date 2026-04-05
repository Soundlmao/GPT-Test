Overview

This project implements a simplified version of a Generative Pretrained Transformer (GPT) using PyTorch. It trains on raw text data at the character level and learns to generate coherent sequences using self-attention.

The goal is to understand the core mechanics of transformer-based language models without unnecessary complexity.

---

Features

- Character-level language modeling
- Transformer architecture (self-attention + feedforward layers)
- Training and text generation scripts
- Minimal and readable codebase

---

Project Structure

- train.py         -> training loop
- generate.py      -> text generation script
- bigram.py        -> baseline bigram model
- gpt.py           -> GPT model implementation
- input.txt        -> training dataset
- V1/V2/V3 outputs -> sample generated text

---

Requirements

- Python 3.8+
- PyTorch

Install dependencies:

pip install torch

---

Usage

1. Train the model:

python train.py

2. Generate text:

python generate.py

---

Example Output

The model generates Shakespeare-style text after training. Sample outputs are included in:

- V1sample-output.txt
- V2sample-output.txt
- V3sample-output.txt

---
