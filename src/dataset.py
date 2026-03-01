import torch
from torch.utils.data import Dataset

class TransliterationDataset(Dataset):
    def __init__(self, pairs, src_tokenizer, tgt_tokenizer):
        self.pairs = pairs
        self.src_tok = src_tokenizer
        self.tgt_tok = tgt_tokenizer

    def __len__(self):
        return len(self.pairs)

    def __getitem__(self, idx):
        src, tgt = self.pairs[idx]
        return {
            "src": torch.tensor(self.src_tok.encode(src)),
            "tgt": torch.tensor(self.tgt_tok.encode(tgt))
        }