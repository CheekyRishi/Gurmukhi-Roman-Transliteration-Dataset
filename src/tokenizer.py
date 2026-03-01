class CharTokenizer:
    def __init__(self):
        self.char2idx = {}
        self.idx2char = {}
        self.special_tokens = ["<pad>", "<sos>", "<eos>"]

    def build_vocab(self, texts):
        chars = set()
        for text in texts:
            chars.update(list(text))

        all_chars = self.special_tokens + sorted(list(chars))
        self.char2idx = {ch: i for i, ch in enumerate(all_chars)}
        self.idx2char = {i: ch for ch, i in self.char2idx.items()}

    def encode(self, text):
        return [self.char2idx["<sos>"]] + \
               [self.char2idx[ch] for ch in text] + \
               [self.char2idx["<eos>"]]

    def decode(self, ids):
        return "".join([self.idx2char[i] for i in ids])