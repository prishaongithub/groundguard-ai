from app.config import (
    NLI_WEIGHT,
    SIMILARITY_WEIGHT,
    SUPPORTED_THRESHOLD,
    LABEL_SUPPORTED,
    LABEL_NOT_SUPPORTED
)


class HybridScorer:

    def compute(self, entailment_prob, similarity_score):

        score = (
            NLI_WEIGHT * entailment_prob +
            SIMILARITY_WEIGHT * similarity_score
        )

        if score >= SUPPORTED_THRESHOLD:

            label = LABEL_SUPPORTED

        else:

            label = LABEL_NOT_SUPPORTED

        return label, score