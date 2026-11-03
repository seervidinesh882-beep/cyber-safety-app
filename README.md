# 🛡️ Citizen Cyber Safety & Digital Fraud Awareness App

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Course](https://img.shields.io/badge/VTU%20Course-1BCP308-red.svg)](#academic-alignment)

> An explainable AI platform designed to protect senior citizens, students, and first-time smartphone users against social engineering frauds, phishing links, and deceptive messaging.

---

## 📌 Problem Overview & Societal Relevance

While digital adoption (UPI, net banking, smartphone usage) has expanded rapidly across India, cyber literacy has lagged behind. Cybercriminals increasingly bypass technical firewalls by exploiting psychological triggers:
* **Senior Citizens:** Targeted through fear-based compliance vectors such as **"Digital Arrest"** impersonations, fake electricity disconnection warnings, and deceptive remote-access APKs (AnyDesk/TeamViewer).
* **Students:** Targeted through financial ambition vectors such as **Telegram task scams**, fake part-time jobs, unauthorized instant loan apps, and fraudulent scholarship links.

Traditional spam blockers rely on reactive crowd-sourced blacklists that fail against newly generated numbers or spoofed headers. This project provides an **educational, intelligent, and proactive ecosystem** to bridge this literacy gap.

---

## 🏛️ System Architecture

The platform operates across three coordinated pillars:

```text
               +--------------------------------------------------+
               |        Citizen / End-User Interface              |
               |             (Streamlit Web App)                  |
               +--------------------------------------------------+
                                        |
         +------------------------------+------------------------------+
         |                              |                              |
         v                              v                              v
+------------------+         +---------------------+        +--------------------+
|   Pillar 1:      |         |     Pillar 2:       |        |     Pillar 3:      |
| Scam Awareness   |         |   AI Risk Analyzer  |        |  Incident Helper   |
+------------------+         +---------------------+        +--------------------+
| - Case Studies   |         | - TF-IDF Vectorizer |        | - 1930 Helpline    |
| - Scenario Cards |         | - ML Classifier     |        | - Golden Hour SOP  |
| - Interactive    |         | - Urgency Heuristics|        | - Asset Freeze     |
|   Spot-the-Fake  |         | - Link Validation   |        |   Checklist        |
|   Quiz Module    |         | - Explainable Flags |        | - Evidence Logger  |
+------------------+         +---------------------+        +--------------------+
```

### 🧠 Explainable NLP Threat Detection Pipeline

Rather than serving as an opaque black box, the system decomposes text into syntactic and semantic risk markers:

```text
[ Raw Text / SMS / URL ]
           │
           ▼
[ Text Preprocessing ] ────► Lowercasing, Regex Filtering, Tokenization
           │
           ├───► [ Heuristics Engine ] ────► Urgency Score, Financial Lures, Shortened Domains
           │
           ▼
[ TF-IDF Vectorizer ]  ────► Unigram & Bigram Feature Extraction
           │
           ▼
[ ML Classifier ]      ────► Predicts probability score ($P_{\text{scam}}$)
           │
           ▼
[ Composite Risk Engine ] ──► Balanced Score: (0.50 × ML) + (0.50 × Heuristics)
           │
           ▼
[ Explainable Output ] ────► Threat Level + Highlighted Keywords + Domain Risks
```

---

## ✨ Core Features

1. **AI-Powered Risk Analyzer:** Evaluates user-submitted SMS texts, WhatsApp messages, or emails in real time. Generates a composite risk score ($0 - 100$) and itemizes detected urgency keywords, financial lures, and suspicious URL structures.
2. **Interactive Education & Quizzes:** Step-by-step case studies demystifying common Indian fraud vectors alongside interactive quizzes to train user reflexes.
3. **Emergency Incident Response ("The Golden Hour"):**
   * Direct one-tap routing to the **National Cyber Crime Helpline (1930)**.
   * Emergency checklists to freeze bank accounts, lock UPI IDs, and disable compromised SIM cards within the critical first 60 minutes.
   * Guidance for logging complaints on `cybercrime.gov.in`.

---

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Frontend / UI:** Streamlit
* **Machine Learning & NLP:** Scikit-learn, NLTK, spaCy
* **Data Handling:** Pandas, NumPy, Joblib
* **Version Control & Hosting:** Git, GitHub, Streamlit Community Cloud

---

## 📁 Project Directory Structure

```text
cyber-safety-app/
├── data/
│   └── scam_dataset.csv            # Labeled SMS & phishing training corpus
├── models/
│   ├── tfidf_vectorizer.joblib     # Pre-trained TF-IDF vectorizer
│   └── scam_classifier.joblib     # Serialized classifier model
├── src/
│   ├── modules/
│   │   ├── __init__.py
│   │   ├── awareness.py            # Pillar 1: Quizzes & case studies
│   │   ├── risk_analyzer.py        # Pillar 2: Composite scoring engine
│   │   └── incident_helper.py      # Pillar 3: Emergency response protocols
│   └── utils/
│       ├── __init__.py
│       └── heuristics.py           # Regex-based syntax and link checkers
├── app.py                          # Main Streamlit web application
├── train_model.py                  # Model training and artifact export script
├── requirements.txt                # Project dependencies
├── .gitignore                      # Git ignored files & environments
└── README.md                       # Documentation
```

---

## 🚀 Getting Started

Follow these steps to run the application locally on your machine.

### 1. Clone the Repository
```bash
git clone https://github.com/seervidinesh882-beep/cyber-safety-app.git
cd cyber-safety-app
```

### 2. Set Up a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Train / Export the NLP Model
```bash
python train_model.py
```
*(This generates the serialized files in the `models/` directory).*

### 5. Launch the Application
```bash
streamlit run app.py
```
The application will launch in your browser at `http://localhost:8501`.

---

## 🎓 Academic Alignment

* **Institution:** CMR Institute of Technology, Bengaluru
* **Department:** Artificial Intelligence & Machine Learning
* **Course:** Community Project / Societal Project (`1BCP308`, Scheme 2025/2026)
* **Syllabus Topic:** Sl. No. 67 — *Cyber Safety and Digital Fraud Awareness App*
* **Program Outcomes (POs):** **PO 6** (The Engineer and Society)
* **Sustainable Development Goals (SDGs):** **SDG 16** (Peace, Justice, and Strong Institutions)

---

## 👥 Team & Contact

* **Lead Maintainer:** Dinesh Seervi ([@seervidinesh882-beep](https://github.com/seervidinesh882-beep))
* **Department:** AIML, CMR Institute of Technology
