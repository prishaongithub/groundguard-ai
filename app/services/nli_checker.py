from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

from app.config import NLI_MODEL_NAME


class NLIChecker:

    def __init__(self):

        self.tokenizer = AutoTokenizer.from_pretrained(NLI_MODEL_NAME)
        self.model = AutoModelForSequenceClassification.from_pretrained(NLI_MODEL_NAME)

        self.model.eval()

    def predict(self, premise, hypothesis):

        inputs = self.tokenizer(
            premise,
            hypothesis,
            return_tensors="pt",
            truncation=True,
            padding=True
        )

        with torch.no_grad():

            outputs = self.model(**inputs)
            probs = torch.softmax(outputs.logits, dim=1)

        entailment_prob = probs[0][2].item()

        return entailment_prob