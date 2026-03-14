import ollama
import json
from pytrends.request import TrendReq
import pandas as pd
import sys
import time

def get_trending_keywords():
    """
    Fetches real-time trending keywords with multiple fallback levels.
    """
    print("[1/3] Fetching Google Trends...")
    fallbacks = ["AI Agents", "Passive Income", "Coding with LLMs", "Nvidia Stock", "Automated Workflows"]
    
    try:
        pytrends = TrendReq(hl='en-US', tz=360, timeout=(5, 10))
        trending_df = pytrends.trending_searches(pn='united_states')
        if not trending_df.empty:
            trends = trending_df[0].head(5).tolist()
            print(f"| Success: Found {len(trends)} trends.")
            return trends
    except Exception as e:
        print(f"| Trends failed ({e}). Using fallbacks.")

    return fallbacks

def load_config():
    print("[2/3] Loading configuration...")
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
            print(f"| Using model: {config.get('model')}")
            return config
    except Exception as e:
        print(f"| Config failed ({e}). Using default.")
        return {"model": "qwen3.5:4b"}

def generate_hooks(topic: str):
    """
    Generates 5 viral, high-retention YouTube video hooks.
    """
    trends = get_trending_keywords()
    config = load_config()
    model = config.get("model", "qwen3.5:4b")
    
    print(f"\n[3/3] Prompting Local LLM ('{model}')...")
    print(f"| Topic: '{topic}'")
    
    trends_str = ", ".join(trends)
    prompt = f"Topic: {topic}. Trends: {trends_str}. Task: Generate 5 viral YouTube hooks. Format: 1 to 5. No intro. No thinking."
    
    start_time = time.time()
    try:
        print("| Model is generating (this may take a few seconds)...")
        response = ollama.chat(
            model=model,
            messages=[{'role': 'user', 'content': prompt}],
            options={"temperature": 0.7}
        )
        
        elapsed = time.time() - start_time
        output = response.get('message', {}).get('content', '').strip()
        
        if output:
            print(f"\n=== THE 5 VIRAL HOOKS (Generated in {elapsed:.2f}s) ===\n")
            print(output)
            print("\n" + "="*40)
        else:
            print(f"| Warning: Model returned an empty response after {elapsed:.2f}s.")
            
    except Exception as e:
        print(f"| Ollama Error: {e}")

if __name__ == "__main__":
    # Ensure prints show up immediately
    sys.stdout.reconfigure(line_buffering=True)
    
    boring_topic = "AI coding tutorial"
    generate_hooks(boring_topic)
