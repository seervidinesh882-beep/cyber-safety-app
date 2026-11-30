import numpy as np
from typing import List, Tuple, Union

try:
    import torch  # type: ignore[import-not-found]
    from transformers import AutoModel, AutoTokenizer  # type: ignore[import-not-found]
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    torch = None
    AutoModel = None
    AutoTokenizer = None

MODEL_NAME = "distilbert-base-uncased"


class DistilBertEmbedder:
    """Frozen pretrained DistilBERT encoder for semantic sentence embeddings."""

    def __init__(self, model_name: str = MODEL_NAME):
        if not TRANSFORMERS_AVAILABLE:
            raise RuntimeError("transformers/torch not installed.")

        if torch.cuda.is_available():
            self.device = "cuda"
        elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            self.device = "mps"
        else:
            self.device = "cpu"

        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModel.from_pretrained(model_name).to(self.device)
        self.model.eval()

    def encode(self, texts: Union[str, List[str], Tuple[str, ...]], batch_size: int = 32) -> np.ndarray:
        if isinstance(texts, str):
            texts = [texts]
        elif not isinstance(texts, (list, tuple)):
            raise TypeError("texts must be a string or a list/tuple of strings")

        texts = [str(text) for text in texts]
        if not texts:
            embedding_size = self.model.config.hidden_size
            return np.empty((0, embedding_size), dtype=np.float32)
        if batch_size < 1:
            raise ValueError("batch_size must be at least 1")

        batches = []
        for start in range(0, len(texts), batch_size):
            batch = texts[start:start + batch_size]
            encoded = self.tokenizer(
                batch,
                padding=True,
                truncation=True,
                max_length=128,
                return_tensors="pt",
            ).to(self.device)

            with torch.inference_mode():
                outputs = self.model(**encoded)
                token_embeddings = outputs.last_hidden_state
                attention_mask = encoded["attention_mask"]
                mask = attention_mask.unsqueeze(-1).expand_as(token_embeddings).float()
                summed = torch.sum(token_embeddings * mask, dim=1)
                counts = torch.clamp(mask.sum(dim=1), min=1e-9)
                mean_pooled = summed / counts

            batches.append(mean_pooled.detach().cpu().numpy())

        return np.concatenate(batches, axis=0).astype(np.float32, copy=False)