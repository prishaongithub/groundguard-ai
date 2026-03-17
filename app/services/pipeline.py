from app.services.nli_checker import NLIChecker
from app.services.similarity_checker import SimilarityChecker
from app.services.scorer import HybridScorer
from app.services.claim_splitter import ClaimSplitter


class HallucinationPipeline:

    def __init__(self):

        self.nli = NLIChecker()
        self.sim = SimilarityChecker()
        self.scorer = HybridScorer()
        self.splitter = ClaimSplitter()

    def verify_claim(self, context, claim):

        entailment_prob = self.nli.predict(context, claim)

        similarity_score = self.sim.compute_similarity(context, claim)

        label, score = self.scorer.compute(
            entailment_prob,
            similarity_score
        )

        return {
            "text": claim,
            "label": label,
            "confidence": score
        }

    def analyze(self, context, answer):

        claims = self.splitter.split_into_claims(answer)

        results = []

        for claim in claims:

            result = self.verify_claim(context, claim)

            results.append(result)

        supported = sum(1 for r in results if r["label"] == "SUPPORTED")

        if supported == len(results):
            overall = "SUPPORTED"
        else:
            overall = "NOT_SUPPORTED"

        return {
            "overall_label": overall,
            "claims": results
        }