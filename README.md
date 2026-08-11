# Local-LLM-Benchmarker

## Project Overview

This project benchmarks multiple local Large Language Models (LLMs) running with Ollama.

The script runs the same five prompts across three different models, measures response latency, records the generated responses, allows manual quality scoring, and saves all results into a CSV file.

---

## Models Tested

- tinyllama
- qwen3:0.6b
- phi3:mini

---

## Prompt Categories

1. Factual Question
2. Sentiment Classification
3. Logical Reasoning
4. Code Generation
5. Creative Writing

---

## Technologies Used

- Python 3
- Ollama
- Requests
- Pandas

---

## Installation

### Clone Repository

```bash
git clone https://github.com/jeevangoli007/Local-LLM-Benchmarker.git
```

Move into the project folder

```bash
cd Local-LLM-Benchmarker
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download Ollama from:

https://ollama.com

Pull the required models

```bash
ollama pull tinyllama
ollama pull qwen3:0.6b
ollama pull phi3:mini
```

Start Ollama

```bash
ollama serve
```

---

## Run the Project

```bash
python benchmark.py
```

or

```bash
jupyter notebook
```

Run all notebook cells.

---

## Output

The program generates

```
benchmark_results.csv
```

containing

- Model Name
- Prompt
- Response
- Latency (ms)
- Manual Quality Rating

---

## Sample Output

| Model | Latency(ms) | Quality |
|--------|-------------|---------|
| tinyllama | 320 | 4 |
| qwen3:0.6b | 260 | 5 |
| phi3:mini | 580 | 5 |

---

## Author

Jeevan R Goli
