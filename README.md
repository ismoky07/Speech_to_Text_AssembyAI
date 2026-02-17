# Speech to Text + AI Agent

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?logo=streamlit&logoColor=white)
![AssemblyAI](https://img.shields.io/badge/AssemblyAI-Universal--3--Pro-0052CC)
![Agno](https://img.shields.io/badge/Agno-Agent_Framework-000000)
![Mistral](https://img.shields.io/badge/LLM-Mistral_Large-FF7000)

Application web de transcription audio avec analyse intelligente par agents IA.

> **Uploadez un audio → AssemblyAI transcrit → Un agent IA résume ou explique → Export PDF**

---

## Fonctionnalités

- **Transcription audio** — Speech-to-text via AssemblyAI (universal-3-pro + universal-2) avec détection automatique de langue
- **Agent Résumeur** — Agent Agno + Mistral Large pour produire des résumés clairs et concis
- **Agent Explicateur** — Agent Agno + Mistral Large pour des explications détaillées
- **Export PDF** — Téléchargement de la transcription et du résultat de l'agent en PDF
- **Multilingue** — Réponse dans la même langue que la transcription

---

## Stack technique

| Couche | Technologie |
|---|---|
| **Interface** | Streamlit |
| **Transcription** | AssemblyAI (universal-3-pro, universal-2) |
| **Agents IA** | Agno Framework |
| **LLM** | Mistral Large via Agno `MistralChat` |
| **Export** | FPDF |

---

## Flux de l'application

```
🎵 Upload Audio ──► 🎙️ Transcription AssemblyAI ──► 📝 Texte Brut ──┬──► 🔍 Agent Résumer ──► 📄 PDF
                                                                      │
                                                                      └──► 📖 Agent Expliquer ──► 📄 PDF
```

---

## Structure du projet

```
Transcription_AssembAI/
├── app.py                 # Interface Streamlit (frontend)
├── speech_to_text.py      # Classe AudioAgent (logique métier + agents Agno)
├── .env                   # Clés API (non versionné)
├── AUDIO/                 # Fichiers audio exemples
└── README.md
```

---

## Démarrage rapide

### Prérequis

- **Python 3.11+**
- Clé API **AssemblyAI** ([assemblyai.com](https://www.assemblyai.com))
- Clé API **Mistral** ([mistral.ai](https://mistral.ai))

### 1. Cloner

```bash
git clone <repository-url>
cd Transcription_AssembAI
```

### 2. Installer les dépendances

```bash
pip install streamlit assemblyai agno mistralai fpdf2 python-dotenv
```

### 3. Configurer

Créer un fichier `.env` à la racine :

```env
ASSEMBLY_API_KEY=votre_cle_assemblyai
MISTRAL_API_KEY=votre_cle_mistral
```

### 4. Lancer

```bash
streamlit run app.py
```

---

## Utilisation

1. Uploader un fichier audio (`.mp3` ou `.wav`)
2. Attendre la transcription automatique
3. Télécharger la transcription en PDF (optionnel)
4. Choisir entre **Résumer** ou **Expliquer en détail**
5. Télécharger le résultat de l'agent en PDF

---

## Agents IA

| Agent | Description | Instructions |
|---|---|---|
| **Summarizer** | Résume la transcription | Points clés, idées principales, même langue |
| **Explainer** | Explique en détail | Décompose les idées complexes, même langue |

Les deux agents utilisent le modèle `mistral-large-latest` via le framework Agno.

---

## Exemples de questions traitées

```
Audio d'un podcast économique → Résumé des tendances mentionnées
Audio d'un cours universitaire → Explication détaillée des concepts
Audio d'une réunion → Synthèse des décisions prises
Audio d'une interview → Points clés de la discussion
```
