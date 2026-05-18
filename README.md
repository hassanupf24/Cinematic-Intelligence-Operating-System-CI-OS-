# 🎬 Cinematic Intelligence Operating System (CI-OS)

## 🌌 Overview
The **Cinematic Intelligence Operating System (CI-OS)** is a production-grade, multi-agent cognitive architecture. It operates not merely as a recommender system, but as a civilization-level narrative layer designed to decode the human psyche through cinema. 

By calculating the divergence between a user's *declared intellectual taste* and their *actual viewing habits under acute stress*, CI-OS acts as an offline-first philosophical analyst and a non-clinical therapeutic engine. It leverages Graph RAG, Computer Vision (Psycho-Aesthetic Extractor), and Local Large Language Models to deliver deep catharsis or philosophical challenges through cinema.

---

## 🧠 Core Architecture & Paradigms

### 1. Multi-Agent Orchestration (LangGraph)
CI-OS is driven by an autonomous state-machine utilizing LangGraph to route user psychology:
- **🗣️ The Deep Interview Agent:** Utilizes Socratic conversational memory to gently extract the user's existential deadlocks.
- **👁️ Persona Modeling Agent:** Calculates the **Cognitive Dissonance Coefficient (CDC)**—measuring the cosine similarity between the user's aspirational values ($V_{declared}$) and their panic-driven consumption ($V_{actual}$).
- **📚 Philosophical Analyst Agent (CDC ≤ 0.6):** Triggered during cognitive stability. Deploys Graph RAG to challenge the user with structural, post-colonial, and existential cinema (e.g., *Ousmane Sembène*, *Youssef Chahine*).
- **🏥 Therapeutic Design Agent (CDC > 0.6):** Triggered during acute structural stress. Bypasses intellectualization to craft a comforting, cathartic cinematic exit route.

### 2. Offline-First "Black-Site" Ecosystem
Designed to operate in edge environments, CI-OS ensures absolute privacy for psychological data:
- **Local LLMs:** Integrates directly with [Ollama](https://ollama.com/) (e.g., Llama 3) for 100% offline text synthesis.
- **Graph Topology:** Employs a local **Neo4j** instance to map the sociological relationships between `(:Film)`, `(:PhilosophicalFramework)`, and `(:EmotionalState)`.
- **Vector Semantics:** Uses **ChromaDB** for local embeddings of cinematic theory and film analysis.

### 3. The Deep Taste Fingerprint (Computer Vision)
The integrated **Psycho-Aesthetic Extractor** utilizes OpenCV and offline HuggingFace `CLIP` models to sample local video frames, computing a 512-D vector that captures the dominant color grading, kinetic pacing, and lighting—quantifying aesthetic taste into mathematical data.

---

## 🚀 Getting Started

### Prerequisites
- Docker & Docker Compose (for Neo4j & ChromaDB)
- Python 3.10+
- [Ollama](https://ollama.com/) (running a local model, e.g., `llama3` or `mistral`)

### 1. Infrastructure Bootstrapping
Start the local databases (Graph & Vector):
```bash
cd ci-os-backend
docker-compose up -d
```

### 2. Install Dependencies & Ingest Knowledge
```bash
cd ci-os-backend
pip install -r requirements.txt
```
Populate the local databases with real Global South cinema theory and TMDB data:
```bash
python src/services/knowledge_ingestion.py
python src/services/tmdb_pipeline.py
```

### 3. Start the CI-OS Brain (FastAPI Backend)
```bash
uvicorn main:app --reload --port 8000
```

### 4. Launch the Psycho-Aesthetic Dashboard (Streamlit Frontend)
In a new terminal:
```bash
cd ci-os-frontend
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Features & UI
- **The Socratic UI:** A chat interface that performs dynamic, multi-turn psychological extraction.
- **Habitus Dashboard:** Real-time **Plotly** visualizations of the CDC Gauge and Psycho-Aesthetic Vector Alignment (Radar Chart).
- **Desktop Packager:** A built-in `build_desktop_app.py` script to compile the FastAPI server and Streamlit frontend into a single standalone executable using `pywebview` and `PyInstaller`.

## 🛡️ Privacy & Philosophy
CI-OS treats user psychology with profound respect. All aesthetic vectorization, cognitive mapping, and text generation happen exclusively on-device. The system does not harvest data; it merely reflects the user's cognitive state back to them through the medium of global cinema.
