"""Experimental Phantom byte-level causal language model; random initialization."""
import random
import torch
from torch import nn
from torch.nn import functional as F

BOS, EOS, SEP, VOCAB = 256, 257, 258, 259

def encode(s):
    return list(s.encode('utf-8'))

def decode(ids):
    return bytes(i for i in ids if 0 <= i < 256).decode('utf-8', errors='replace')

def example(question, answer):
    prompt = [BOS] + encode(question.strip()) + [SEP]
    seq = prompt + encode(answer.strip()) + [EOS]
    return seq[:-1], [-100]*(len(prompt)-1) + seq[len(prompt):]

def batch(examples, count, context):
    rows = random.choices(examples, k=count)
    n = min(context, max(len(x) for x, _ in rows))
    xs, ys = [], []
    for x, y in rows:
        x, y = x[-n:], y[-n:]
        xs.append(x + [EOS]*(n-len(x)))
        ys.append(y + [-100]*(n-len(y)))
    return torch.tensor(xs), torch.tensor(ys)

class Block(nn.Module):
    def __init__(self, width, heads):
        super().__init__()
        self.heads = heads
        self.norm = nn.LayerNorm(width)
        self.qkv = nn.Linear(width, width*3)
        self.proj = nn.Linear(width, width)
        self.ff = nn.Sequential(nn.LayerNorm(width), nn.Linear(width, width*4), nn.GELU(), nn.Linear(width*4, width))
    def forward(self, x):
        b, t, d = x.shape
        q, k, v = self.qkv(self.norm(x)).reshape(b,t,3,self.heads,d//self.heads).permute(2,0,3,1,4).unbind()
        a = F.scaled_dot_product_attention(q,k,v,is_causal=True)
        x = x + self.proj(a.transpose(1,2).reshape(b,t,d))
        return x + self.ff(x)

class Transformer(nn.Module):
    def __init__(self, width=96, heads=4, layers=2, context=384):
        super().__init__()
        self.config = dict(width=width,heads=heads,layers=layers,context=context)
        self.context = context
        self.token = nn.Embedding(VOCAB,width)
        self.position = nn.Embedding(context,width)
        self.blocks = nn.Sequential(*(Block(width,heads) for _ in range(layers)))
        self.norm = nn.LayerNorm(width)
        self.head = nn.Linear(width,VOCAB,bias=False)
        self.head.weight = self.token.weight
        self.apply(self.init_weights)
    @staticmethod
    def init_weights(m):
        if isinstance(m,(nn.Embedding,nn.Linear)):
            nn.init.normal_(m.weight,std=.02)
            if isinstance(m,nn.Linear) and m.bias is not None: nn.init.zeros_(m.bias)
    def forward(self, ids):
        if ids.size(1)>self.context: raise ValueError('Context exceeded')
        return self.head(self.norm(self.blocks(self.token(ids)+self.position(torch.arange(ids.size(1),device=ids.device)))))
    def loss(self, x, y):
        return F.cross_entropy(self(x).reshape(-1,VOCAB),y.reshape(-1),ignore_index=-100)

@torch.inference_mode()
def generate(model, prompt, max_new=160, temperature=0.0):
    model.eval()
    ids = [BOS] + encode(prompt.strip()) + [SEP]
    new = []
    device = next(model.parameters()).device
    for _ in range(max_new):
        logits = model(torch.tensor([ids[-model.context:]],device=device))[0,-1].clone()
        logits[BOS] = logits[SEP] = -torch.inf
        token = int(logits.argmax()) if temperature<=0 else int(torch.multinomial((logits/temperature).softmax(-1),1))
        if token==EOS: break
        ids.append(token); new.append(token)
    return decode(new)
