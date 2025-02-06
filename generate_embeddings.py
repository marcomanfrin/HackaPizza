from sentence_transformers import SentenceTransformer
import json

# Inizializza il modello
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Legge il file unificato
with open("testo_unificato.txt", "r", encoding="utf-8") as f:
    testo = f.read()

# Dividere il testo in segmenti più piccoli (es. 3-5 frasi per embedding)
def chunk_text(text, chunk_size=512):
    sentences = text.split("\n")  # Dividiamo per righe o potremmo usare nltk per frasi
    chunks = []
    current_chunk = []
    current_length = 0

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue  # Salta righe vuote

        current_chunk.append(sentence)
        current_length += len(sentence)

        if current_length >= chunk_size:
            chunks.append(" ".join(current_chunk))
            current_chunk = []
            current_length = 0

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks

# Suddivide il testo in chunk
chunks = chunk_text(testo)

# Genera gli embedding per ogni chunk
embeddings = model.encode(chunks, show_progress_bar=True)

# Salva embedding in un file JSON
embedding_data = [{"text": chunk, "embedding": emb.tolist()} for chunk, emb in zip(chunks, embeddings)]

with open("embeddings.json", "w", encoding="utf-8") as f:
    json.dump(embedding_data, f, indent=4)

print("✅ Embedding generati e salvati in embeddings.json!")
