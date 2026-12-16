"""Text → vector of meaning (Gemini embeddings), cached on disk: the handbook is embedded once, not per request."""

import hashlib
import json
import time
from pathlib import Path

import anyio
from google import genai
from google.genai import types

MODEL, DIM = "gemini-embedding-001", 768
BATCH, LIMIT_PER_MINUTE = 90, 95  # texts per call; the free tier allows 100 texts per minute


class Embedder:
    def __init__(self, api_key: str, root: Path = Path(".cache/embeddings")):
        self.client, self.root = genai.Client(api_key=api_key), root
        self.calls, self.sent = 0, []

    def _path(self, text: str, task: str) -> Path:
        key = hashlib.sha256(json.dumps([MODEL, DIM, task, text], ensure_ascii=False).encode()).hexdigest()
        return self.root / key[:2] / f"{key}.json"

    async def _wait_for(self, n: int) -> None:
        """The free tier counts every TEXT as a request, 100 per minute: wait until n more fit into the last minute."""
        while True:
            now = time.monotonic()
            self.sent = [(t, k) for t, k in self.sent if now - t < 60]
            if sum(k for _, k in self.sent) + n <= LIMIT_PER_MINUTE:
                self.sent.append((now, n))
                return
            await anyio.sleep(60 - (now - self.sent[0][0]) + 0.5)

    async def embed(self, texts: list[str], task: str) -> list[list[float]]:
        """task: RETRIEVAL_QUERY for the question, RETRIEVAL_DOCUMENT for what is searched."""
        missing = [t for t in dict.fromkeys(texts) if not self._path(t, task).exists()]
        for i in range(0, len(missing), BATCH):
            part = missing[i:i + BATCH]
            await self._wait_for(len(part))
            resp = await self.client.aio.models.embed_content(
                model=MODEL, contents=part, config=types.EmbedContentConfig(task_type=task, output_dimensionality=DIM))
            self.calls += 1
            for text, emb in zip(part, resp.embeddings):
                p = self._path(text, task)
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(json.dumps(emb.values))
        return [json.loads(self._path(t, task).read_text()) for t in texts]
