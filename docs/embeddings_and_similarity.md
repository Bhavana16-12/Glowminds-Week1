# Text Embeddings and Semantic Similarity

## 1. Text Embeddings

**Objective:** Convert text into numerical vectors using Gemini AI.

**Model:** `gemini-embedding-001`

**Concept:** Embeddings represent the semantic meaning of text as numerical vectors. Texts with related meanings often have vectors that are close in the embedding space.

**Practical:** Run `python exercises/embeddings_test.py`.

**Observed in the practical:**
- Generated embeddings for three sample sentences.
- Converted each sentence into a numerical vector.
- Displayed each vector's dimensions and first five values.

## 2. Semantic Similarity

**Objective:** Compare the meaning of two sentences.

**Technique:** Cosine similarity.

**Concept:** Cosine similarity compares the direction of two vectors. A higher score generally indicates greater semantic similarity.

**Practical:** Run `python exercises/similarity_test.py`.

**Observed in the practical:**
- Compared sentences with related meanings.
- Compared sentences with a different topic.
- Displayed pairwise similarity scores.

## Conclusion

Text embeddings convert text into numerical representations. Cosine similarity helps estimate how closely two pieces of text are related in meaning. The practical scripts demonstrate embedding generation and vector comparison using Gemini.
