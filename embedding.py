import dotenv
from sentence_transformers import SentenceTransformer

dotenv.load_dotenv()

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

sentences = [
    "That is a happy person",
    "That is a happy dog",
    "That is a very happy person",
    "Today is a sunny day"
]

# similarities = model.similarity(embeddings, embeddings)
# print(similarities.shape)

def main():
    embeddings = model.encode(sentences)
    print(embeddings.shape)

if __name__ == '__main__':
    main()