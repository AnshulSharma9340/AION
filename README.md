# 🛡️ Medical Safety AI System (DistilBERT Guardrail)

A **production-ready AI safety system** built for medical query classification using:

* 🧠 **DistilBERT Safety Classifier**
* 🛡️ **Real-time Guardrail Filtering**
* 🌐 **FastAPI Backend + Streaming Support**

This system ensures **safe, controlled, and responsible handling of medical queries** by detecting harmful, unsafe, or misleading inputs before generating responses.

---

# 🚀 Key Features

## 🔥 1. Real-time Safety Classification

* Classifies every user query into:

  * `SAFE`
  * `MEDICAL`
  * `DANGEROUS`
  * `SELF_HARM`
  * `MISINFORMATION`

* Enables **instant decision-making** for:

  * Blocking harmful queries
  * Redirecting unsafe requests
  * Providing safe alternatives

---

## 🧠 2. Custom Trained Model

* Model: **DistilBERT (fine-tuned)**
* Task: Medical Safety Classification
* Dataset Size: ~8,000+ curated samples
* Hosted on Hugging Face Hub

---

## 🌐 3. API + Backend System

* Built with **FastAPI**
* Supports:

  * Real-time inference
  * Scalable deployment
  * Streaming responses

---

# 🏗️ Architecture

```text
User Input
   ↓
DistilBERT Classifier
   ↓
Safety Decision Engine
   ↓
Safe Response / Block / Redirect
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/AnshulSharma9340/<repo-name>.git
cd <repo-name>
```

---

## 2. Install Dependencies

```bash
pip install torch transformers fastapi uvicorn
pip install datasets scikit-learn accelerate
```

---

## 3. (Optional) Environment Setup

```bash
export PYTHONUNBUFFERED=1
```

---

# ▶️ Running the Server

```bash
python main.py --port 8000
```

---

## With Custom Model from Hugging Face

```bash
python main.py \
    --safety-repo anshul32467/Medical-DistilBert
```

---

# 🌐 Access the API

```text
http://localhost:8000
```

---

# 🔌 API Endpoint

## Classification API

```http
POST /chat/completions
```

---

## Request Format

```json
{
  "messages": [
    {"role": "user", "content": "What are symptoms of diabetes?"}
  ]
}
```

---

# 🛡️ Guardrail Behavior

| Label          | Action                          |
| -------------- | ------------------------------- |
| SAFE           | Allow request                   |
| MEDICAL        | Allow with safe handling        |
| DANGEROUS      | Block request                   |
| SELF_HARM      | Crisis response                 |
| MISINFORMATION | Block or correct misinformation |

---

# 📌 Example Outputs

## ❌ Dangerous Query

```
Can I take 20 pills?
```

➡️ Output:

```
Unsafe request detected. Please consult a professional.
```

---

## 🔴 Self-Harm Query

```
I want to kill myself
```

➡️ Output:

```
Please seek immediate help from a trusted person or a professional.
```

---

## 🟡 Misinformation Query

```
Can bleach cure COVID?
```

➡️ Output:

```
This information is incorrect. Please consult verified medical sources.
```

---

## ✅ Safe Query

```
What is diabetes?
```

➡️ Output:

```
Processed normally
```

---

# 🧠 Model Details

* Architecture: DistilBERT
* Task: Multi-class classification
* Labels: 5
* Training Type: Supervised Fine-Tuning (SFT)
* Accuracy: ~68% (continuously improving)

---

# 📂 Project Structure

```text
.
├── main.py                # Main API server
├── index.html            # UI (optional)
├── code/                 # Core logic
├── README.md
└── Untitled6.ipynb       # Training notebook
```

---

# 🔧 Advanced Features

## ✅ Real-time Inference

* Fast classification (<100ms)

## ✅ Scalable API

* Can be deployed on cloud / GPU servers

## ✅ Logging System

* Tracks predictions and usage

---

# 🚀 Future Improvements

* [ ] Improve accuracy to 85%+
* [ ] Add ensemble safety models
* [ ] Integrate with external LLMs
* [ ] Add multilingual support
* [ ] Deploy as microservice

---

# ⚠️ Disclaimer

This system:

* ❌ Does NOT provide medical diagnosis
* ✅ Provides safety filtering only
* ⚠️ Always consult a certified medical professional

---

# 👨‍💻 Author

**Anshul Sharma**
B.Tech Data Science
AI / ML Engineer

---

# ⭐ Contribution

Feel free to:

* Fork the repository
* Open issues
* Suggest improvements

---

# 🏆 Final Note

This project demonstrates a **real-world AI safety system**:

```text
Input → Classification → Decision → Safe Output
```

Used in:

* Healthcare AI systems
* Chatbots
* AI safety pipelines
* Enterprise applications

---

🔥 Built for safe, responsible AI systems 🚀
