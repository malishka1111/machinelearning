from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
line = "Build APIs using Node.js and Express."

embedding = model.encode(line)
print(embedding.shape)
