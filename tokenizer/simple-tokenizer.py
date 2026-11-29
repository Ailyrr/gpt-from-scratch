# Simple Tokenizer
# Authored nov 29 2026

class SimpleTokenizer:
    def __init__(self, training_text):
        self.token_to_id: dict[str, int] = {}
        self.id_to_token: dict[int, str] = {}

    def tokenize(self, text: str):
        # For the simple tokenizer, we use a simple middle ground between whitespace separations
        # and BPE (Byte Pair Encoding) where we split at whitespace and punctuation.
        with open(text, 'r', encoding='utf-8') as f:
            # We read each line
            for line in f:
                print(line)


        raise NotImplementedError

    def encode(self, text: str):
        raise NotImplementedError

    def decode(self, text: str):
        raise NotImplementedError