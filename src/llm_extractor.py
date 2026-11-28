import os
from typing import Dict, Any

class LLMExtractor:
    def __init__(self):
        self.mode = os.getenv("INFERENCE_MODE", "cloud")
        self.sovereign_url = os.getenv("SOVEREIGN_BASE_URL", "http://localhost:11434")

    def extract(self, prompt: str, schema: Any) -> Dict[str, Any]:
        if self.mode == "sovereign":
            # Stub for local/sovereign Ollama/vLLM structured JSON decoding
            return {"status": "extracted_locally", "data": {}}
        else:
            # Cloud fallback / mock structured response
            return {"status": "extracted_cloud", "data": {}}
