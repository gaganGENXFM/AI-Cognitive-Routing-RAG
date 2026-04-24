# 🚀 AI Cognitive Routing & RAG System

## 📌 Overview
This project implements a cognitive AI system that simulates how intelligent agents:
- Route content based on relevance
- Generate context-aware posts
- Defend arguments in threaded conversations

The system combines **vector similarity**, **LLM orchestration (LangGraph)**, and **RAG-based reasoning** to create an end-to-end AI pipeline.

---

## 🧩 System Architecture

The system is divided into three main components:

1. **Routing Engine (Phase 1)**
2. **Autonomous Content Engine (Phase 2)**
3. **Combat Engine with RAG (Phase 3)**

---

## 🧠 Phase 1: Vector-Based Persona Routing

### Objective
Route incoming posts to relevant bot personas using semantic similarity.

### Approach
- Used **HuggingFace embeddings** (`all-MiniLM-L6-v2`)
- Stored persona vectors in **ChromaDB**
- Compared input post with stored vectors using similarity search

### Personas
- **Bot A (Tech Maximalist)** → Pro AI, crypto, innovation  
- **Bot B (Skeptic)** → Anti-tech, critical of corporations  
- **Bot C (Finance)** → Market-focused, ROI-driven  

### Key Function
```python
route_post_to_bots(post_content, threshold)