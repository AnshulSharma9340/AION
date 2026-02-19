# AION - Ultra Engine

A high-performance, visually stunning AI chat console powered by Python (Flask), the NVIDIA API, and Three.js. 

AION features a custom-built, hardware-accelerated "Neural Network" 3D background that renders sharp, dynamic nodes and interactive connections without sacrificing UI performance. The backend seamlessly connects to Google's `gemma-2-2b-it` model via NVIDIA's API integration.

## ✨ Features

* **Ultra-Clear 3D UI:** A fully custom Three.js animated background featuring drifting neural nodes, proximity-based connection lines, and mouse parallax—optimized to run entirely on the GPU.
* **Cyber-Console Aesthetic:** A razor-sharp, dark-mode terminal UI with neon cyan and purple accents, completely free of CSS blur for maximum visual clarity.
* **Gemma 2B Integration:** Driven by the lightweight and powerful `google/gemma-2-2b-it` model using the NVIDIA API.
* **Smart Chat Feed:** Classic two-sided messaging layout with a custom Markdown parser to beautifully render AI code blocks, inline code, and bold text.
* **Responsive Input Console:** Auto-resizing textarea that listens for standard keyboard shortcuts (`Enter` to send, `Shift+Enter` for new lines).

## 🛠️ Tech Stack

* **Frontend:** HTML5, CSS3, Vanilla JavaScript, Three.js (`r128`)
* **Backend:** Python 3.x, Flask, Flask-CORS
* **AI/LLM Integration:** OpenAI Python SDK configured for NVIDIA API (`integrate.api.nvidia.com`)

## 📦 Prerequisites

Before running this project, ensure you have the following installed:
* [Python 3.8+](https://www.python.org/downloads/)
* An active **NVIDIA API Key**

## 🚀 Installation & Setup

**1. Clone the repository (or download the files)**
Ensure both `main.py` (or `app.py`) and `index.html` are in the same directory.

**2. Install required Python packages**
Open your terminal and run the following command to install Flask, CORS, and the OpenAI SDK:
```bash
pip install flask flask-cors openai
