# Viral YouTube Hook Generator 🚀

Transform "boring" topics into viral, high-retention YouTube hooks instantly using real-time Google Trends and local AI.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **AI Engine:** Ollama (Local LLM)
- **Model:** `qwen3.5:4b`
- **Trends API:** `pytrends` (Google Trends)
- **Data Handling:** `pandas`

## ⚙️ Setup
1. **Install Ollama:** Download from [ollama.com](https://ollama.com).
2. **Pull the Model:**
   ```bash
   ollama pull qwen3.5:4b
   ```
3. **Install Dependencies:**
   ```bash
   pip install ollama pytrends pandas
   ```

## 🚀 How to Run
Run the script to see the AI transform a boring topic into viral hooks using current trends:
```bash
python hook.py
```

## ✨ New Features
- **Trend Awareness:** Automatically fetches top Google Trends to contextualize your hooks.
- **Configurable:** Settings managed via `config.json`.
- **Think Disabled:** Optimized prompt for direct, punchy output.

## 🎯 Use Cases
- **Content Creators:** Stay ahead of the curve by riding current wave of trends.
- **Scriptwriters:** Generate high-CPM hooks for tech and AI niches.

## 🔮 Future Features
- [ ] Support for specific country-based trends.
- [ ] Integration with YouTube search volume data.
- [ ] Streamlit UI for viral hook dashboard.
