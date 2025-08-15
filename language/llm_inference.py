"""
Wrapper around llama-cpp-python. Uses a quantized local ggml model.
Replace model path in config.
"""
import os
from llama_cpp import Llama

class LLMWrapper:
    def __init__(self, cfg):
        model_path = cfg.get("path")
        if model_path and os.path.exists(model_path):
            try:
                self.client = Llama(model_path=model_path, n_ctx=2048)
            except Exception as e:
                print(f"LLM: Failed to load model {model_path}: {e}")
                self.client = None
        else:
            print(f"LLM: Using enhanced VLM instead of LLM model")
            self.client = None

    def answer_query(self, query, context=None, max_tokens=128):
        ctx_text = ""
        if context:
            # brief context serialization
            if "objects" in context and context["objects"]:
                ctx_text += "Objects: " + ", ".join([o["label"] for o in context["objects"][:8]]) + "\n"
            if "ocr" in context and context["ocr"].get("raw_text"):
                ctx_text += "Sign text: " + context["ocr"]["raw_text"][:200] + "\n"

        prompt = f"{ctx_text}\nUser question: {query}\nAnswer concisely:"
        if not self.client:
            return "LLM not available locally."
        resp = self.client.create(prompt=prompt, max_tokens=max_tokens, temperature=0.1)
        return resp.get("choices", [{}])[0].get("text", "").strip()