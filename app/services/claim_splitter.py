import re


class ClaimSplitter:

    def split_into_claims(self, text: str):

        if not text:
            return []

        sentences = re.split(r'(?<=[.!?]) +', text)

        claims = [s.strip() for s in sentences if s.strip()]

        return claims