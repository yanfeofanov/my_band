import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import Dataset, DataLoader
import math
import json
import os
import shutil

# ==========================================
# ИМПОРТЫ И КЛАССЫ МОДЕЛИ
# ==========================================
class CharTokenizer:
    def __init__(self, text):
        self.chars = sorted(list(set(text)))
        self.stoi = {c: i for i, c in enumerate(self.chars)}
        self.itos = {i: c for c, i in self.stoi.items()}
        self.vocab_size = len(self.chars)

    def encode(self, s):
        return [self.stoi[c] for c in s if c in self.stoi]

    def decode(self, ids):
        return ''.join(self.itos[i] for i in ids)

class TextDataset(Dataset):
    def __init__(self, data, block_size):
        self.data = data
        self.block_size = block_size

    def __len__(self):
        return len(self.data) - self.block_size

    def __getitem__(self, idx):
        chunk = self.data[idx: idx + self.block_size + 1]
        x = torch.tensor(chunk[:-1], dtype=torch.long)
        y = torch.tensor(chunk[1:], dtype=torch.long)
        return x, y

class CausalSelfAttention(nn.Module):
    def __init__(self, n_embd, n_head, block_size, dropout=0.1):
        super().__init__()
        assert n_embd % n_head == 0
        self.n_head = n_head
        self.head_dim = n_embd // n_head
        self.qkv = nn.Linear(n_embd, 3 * n_embd)
        self.proj = nn.Linear(n_embd, n_embd)
        self.dropout = nn.Dropout(dropout)
        self.register_buffer(
            "mask",
            torch.tril(torch.ones(block_size, block_size)).view(1, 1, block_size, block_size),
        )

    def forward(self, x):
        B, T, C = x.shape
        qkv = self.qkv(x)
        q, k, v = qkv.split(C, dim=2)
        q = q.view(B, T, self.n_head, self.head_dim).transpose(1, 2)
        k = k.view(B, T, self.n_head, self.head_dim).transpose(1, 2)
        v = v.view(B, T, self.n_head, self.head_dim).transpose(1, 2)
        att = (q @ k.transpose(-2, -1)) / math.sqrt(self.head_dim)
        att = att.masked_fill(self.mask[:, :, :T, :T] == 0, float('-inf'))
        att = F.softmax(att, dim=-1)
        att = self.dropout(att)
        out = att @ v
        out = out.transpose(1, 2).contiguous().view(B, T, C)
        return self.proj(out)

class MLP(nn.Module):
    def __init__(self, n_embd, dropout=0.1):
        super().__init__()
        self.fc1 = nn.Linear(n_embd, 4 * n_embd)
        self.fc2 = nn.Linear(4 * n_embd, n_embd)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        return self.fc2(self.dropout(F.gelu(self.fc1(x))))

class Block(nn.Module):
    def __init__(self, n_embd, n_head, block_size, dropout=0.1):
        super().__init__()
        self.ln1 = nn.LayerNorm(n_embd)
        self.attn = CausalSelfAttention(n_embd, n_head, block_size, dropout)
        self.ln2 = nn.LayerNorm(n_embd)
        self.mlp = MLP(n_embd, dropout)

    def forward(self, x):
        x = x + self.attn(self.ln1(x))
        x = x + self.mlp(self.ln2(x))
        return x

class MiniGPT(nn.Module):
    def __init__(self, vocab_size, block_size, n_embd=128, n_head=4, n_layer=4, dropout=0.1):
        super().__init__()
        self.block_size = block_size
        self.tok_emb = nn.Embedding(vocab_size, n_embd)
        self.pos_emb = nn.Embedding(block_size, n_embd)
        self.drop = nn.Dropout(dropout)
        self.blocks = nn.ModuleList([Block(n_embd, n_head, block_size, dropout) for _ in range(n_layer)])
        self.ln_f = nn.LayerNorm(n_embd)
        self.lm_head = nn.Linear(n_embd, vocab_size)
        self.apply(self._init_weights)

    def _init_weights(self, m):
        if isinstance(m, nn.Linear):
            nn.init.normal_(m.weight, std=0.02)
            if m.bias is not None:
                nn.init.zeros_(m.bias)
        elif isinstance(m, nn.Embedding):
            nn.init.normal_(m.weight, std=0.02)

    def forward(self, idx, targets=None):
        B, T = idx.shape
        assert T <= self.block_size, f"T={T} > block_size={self.block_size}"
        pos = torch.arange(T, device=idx.device).unsqueeze(0)
        x = self.drop(self.tok_emb(idx) + self.pos_emb(pos))
        for block in self.blocks:
            x = block(x)
        x = self.ln_f(x)
        logits = self.lm_head(x)
        loss = None
        if targets is not None:
            loss = F.cross_entropy(logits.view(-1, logits.size(-1)), targets.view(-1))
        return logits, loss

def train(model, train_ds, val_ds, epochs, batch_size, lr, device):
    model.to(device)
    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=batch_size)
    opt = torch.optim.AdamW(model.parameters(), lr=lr)
    
    for epoch in range(epochs):
        model.train()
        total = 0.0
        for x, y in train_loader:
            x, y = x.to(device), y.to(device)
            _, loss = model(x, y)
            opt.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            total += loss.item()

        model.eval()
        vtotal = 0.0
        with torch.no_grad():
            for x, y in val_loader:
                x, y = x.to(device), y.to(device)
                _, loss = model(x, y)
                vtotal += loss.item()
                
        print(f"epoch {epoch+1}/{epochs} | train loss: {total/len(train_loader):.4f} | val loss: {vtotal/len(val_loader):.4f}")
    return model

# ==========================================
# ЛОГИКА ОБУЧЕНИЯ И ЭКСПОРТА
# ==========================================
if __name__ == "__main__":
    device = "cuda" if torch.cuda.is_available() else "cpu"

    if not os.path.exists("input.txt"):
        print("Ошибка: создайте файл input.txt с текстом для обучения!")
        exit()

    with open("input.txt", "r", encoding="utf-8") as f:
        text = f.read()

    tokenizer = CharTokenizer(text)
    
    # 1. Сохраняем словарь
    vocab_data = {
        "stoi": tokenizer.stoi,
        "itos": {str(k): v for k, v in tokenizer.itos.items()}
    }
    with open("vocab.json", "w", encoding="utf-8") as f:
        json.dump(vocab_data, f, ensure_ascii=False)

    data = torch.tensor(tokenizer.encode(text), dtype=torch.long)
    
    block_size = 32 
    
    n = int(0.9 * len(data))
    train_data = data[:n]
    val_data = data[n:]
    
    if len(val_data) <= block_size:
        print("ВНИМАНИЕ: Текста маловато! Используем данные обучения для валидации.")
        val_data = train_data

    train_ds = TextDataset(train_data, block_size)
    val_ds = TextDataset(val_data, block_size)

    model = MiniGPT(vocab_size=tokenizer.vocab_size, block_size=block_size)
    
    print(f"Начинаю обучение (словарь: {tokenizer.vocab_size}, длина текста: {len(data)} символов)...")
    
    # Обучаем модель (50 эпох)
    model = train(model, train_ds, val_ds, epochs=50, batch_size=32, lr=3e-4, device=device)
    model.eval()

    # 2. Экспорт в ONNX (с запретом на внешние файлы данных)
    print("Экспорт в ONNX...")
    dummy_input = torch.randint(0, tokenizer.vocab_size, (1, block_size), dtype=torch.long)
    
    torch.onnx.export(
        model,
        dummy_input,
        "minigpt.onnx",
        export_params=True,
        opset_version=14,
        do_constant_folding=True,
        external_data=False, # ВАЖНО: сохраняем всё в один файл
        input_names=['input_ids'],
        output_names=['logits']
    )
    print("Готово! Созданы файлы vocab.json и minigpt.onnx.")
    
    # 3. АВТОМАТИЧЕСКОЕ КОПИРОВАНИЕ ВО FLUTTER
    print("Копирование файлов в проект Flutter...")
    
    # Поднимаемся из lib/gpt_export в корень проекта (3 уровня вверх)
    flutter_root = os.path.abspath(os.path.join(os.getcwd(), "..", "..", ".."))
    
    assets_dir = os.path.join(flutter_root, "assets", "models")
    web_assets_dir = os.path.join(flutter_root, "web", "assets", "models")

    os.makedirs(assets_dir, exist_ok=True)
    os.makedirs(web_assets_dir, exist_ok=True)

    try:
        shutil.copy("minigpt.onnx", assets_dir)
        shutil.copy("vocab.json", assets_dir)
        print(f"✅ Скопировано в: {assets_dir}")

        shutil.copy("minigpt.onnx", web_assets_dir)
        shutil.copy("vocab.json", web_assets_dir)
        print(f"✅ Скопировано в: {web_assets_dir}")
        
        print("\nВСЕ ГОТОВО! Теперь запускайте Flutter.")
    except Exception as e:
        print(f"❌ Ошибка при копировании: {e}")