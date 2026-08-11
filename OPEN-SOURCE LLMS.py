import requests
import pandas as pd

models = [
    "tinyllama",
    "qwen3:0.6b",
    "phi3:mini"
]

prompts = [
    "What is the capital of India?",
    "Classify the sentiment: 'The movie was absolutely fantastic!'",
    "If a train travels 60 km in 1 hour, how long will it take to travel 150 km?",
    "Write a Python function to check whether a number is prime.",
    "Write a short motivational story about hard work."
]

results = []

for model in models:

    print(f"\n==============================")
    print(f"Testing Model: {model}")
    print("==============================")

    for prompt in prompts:

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()

        answer = data["response"]

        response_time = data["total_duration"] / 1_000_000

        print("\nPrompt:")
        print(prompt)

        print("\nResponse:")
        print(answer)

        print(f"\nLatency: {response_time:.2f} ms")

        quality = int(input("Enter Manual Quality Rating (1-5): "))

        results.append({
            "Model": model,
            "Prompt": prompt,
            "Response": answer,
            "Latency(ms)": round(response_time, 2),
            "Quality": quality
        })

df = pd.DataFrame(results)

print("\nBenchmark Summary\n")
print(df)

df.to_csv("benchmark_results.csv", index=False)

print("\nResults saved to benchmark_results.csv")
