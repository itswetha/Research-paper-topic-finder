# Research Paper Topic Finder

An NLP system that clusters and summarizes research papers by topic using
unsupervised learning and transformer-based models.

## Features
- Extracts text from PDFs
- Generates embeddings
- Clusters similar papers
- Produces topic-wise summaries

## Tech Stack
- PyMuPDF
- SentenceTransformers
- Scikit-learn
- HuggingFace Transformers

## How to Run
1. Put PDF files in `data/papers/`
2. Install dependencies:
   pip install -r requirements.txt
3. Run:
   python src/main.py

Output will be saved in `output/topics_output.json`
