
import os
import math
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

sentences = [
    "I love learning Artificial Intelligence.",
    "I enjoy studying AI and Machine Learning.",
    "I like playing cricket."
]

vectors = []

for sentence in sentences:
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=sentence
    )
    vectors.append(result.embeddings[0].values)


def cosine_similarity(a, b):
    dot_product = sum(x * y for x, y in zip(a, b))
    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(y * y for y in b))

    return dot_product / (magnitude_a * magnitude_b)


print("\nSEMANTIC SIMILARITY RESULTS")
print("=" * 50)

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        score = cosine_similarity(vectors[i], vectors[j])

        print(f"\nSentence 1: {sentences[i]}")
        print(f"Sentence 2: {sentences[j]}")
        print(f"Similarity Score: {score:.4f}")

print("\nSimilarity comparison completed!")
