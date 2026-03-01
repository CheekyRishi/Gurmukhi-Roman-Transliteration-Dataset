import torch
import torch.nn as nn

class Seq2SeqTransformer(nn.Module):
    def __init__(
        self,
        src_vocab_size,
        tgt_vocab_size,
        emb_size=256,
        nhead=8,
        num_layers=4,
        dim_feedforward=512,
        dropout=0.1,
    ):
        super().__init__()

        self.src_emb = nn.Embedding(src_vocab_size, emb_size)
        self.tgt_emb = nn.Embedding(tgt_vocab_size, emb_size)

        self.transformer = nn.Transformer(
            d_model=emb_size,
            nhead=nhead,
            num_encoder_layers=num_layers,
            num_decoder_layers=num_layers,
            dim_feedforward=dim_feedforward,
            dropout=dropout,
        )

        self.fc_out = nn.Linear(emb_size, tgt_vocab_size)

    def forward(self, src, tgt):
        src_emb = self.src_emb(src)
        tgt_emb = self.tgt_emb(tgt)

        output = self.transformer(src_emb, tgt_emb)
        return self.fc_out(output)