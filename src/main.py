import json
from extract_text import extract_papers
from preprocess import clean_text
from embed import get_embeddings
from cluster import cluster_papers
from summarize import summarize_text

DATA_PATH = "data/papers"

papers = extract_papers(DATA_PATH)
file_names = list(papers.keys())

clean_texts = [clean_text(t) for t in papers.values()]
embeddings = get_embeddings(clean_texts)
labels = cluster_papers(embeddings, k=3)

cluster_data = {}

for i, label in enumerate(labels):
    cluster_data.setdefault(label, []).append(file_names[i])

output = []

for cluster_id, files in cluster_data.items():
    combined_text = " ".join([papers[f] for f in files])[:2000]
    summary = summarize_text(combined_text)

    output.append({
        "topic_id": cluster_id+1,
        "papers": files,
        "summary": summary
    })

with open("output/topics_output.json", "w") as f:
    json.dump(output, f, indent=4)

print("Done! Results saved in output/topics_output.json")
