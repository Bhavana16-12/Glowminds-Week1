
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found!")

client = genai.Client(api_key=api_key)

sentences = [
    "I love learning Artificial Intelligence.",
    "I enjoy studying AI and Machine Learning.",
    "I like playing cricket.",
]

print("GENERATING TEXT EMBEDDINGS")
print("=" * 50)

embeddings = []

for sentence in sentences:
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=sentence
    )

    vector = result.embeddings[0].values
    embeddings.append(vector)

    print("\nSentence:", sentence)
    print("Vector dimensions:", len(vector))
    print("First 5 values:", vector[:5])

print("\n" + "=" * 50)
print("EMBEDDING GENERATION COMPLETED!")
