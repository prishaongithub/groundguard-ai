from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from app.config import EMBEDDING_MODEL_NAME


class SimilarityChecker:

    def __init__(self):

        self.model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    def compute_similarity(self, context, answer):

        embeddings = self.model.encode([context, answer])

        sim = cosine_similarity(
            [embeddings[0]],
            [embeddings[1]]
        )[0][0]

        return float(sim)