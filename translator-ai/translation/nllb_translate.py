import os
from typing import Dict, Tuple

from transformers import AutoModelForSeq2SeqLM, AutoTokenizer


LANG_MAP: Dict[str, str] = {
    "en": "eng_Latn",
    "es": "spa_Latn",
}


class NLLBTranslator:
    def __init__(self, model_name: str = "facebook/nllb-200-distilled-600M"):
        local_path = _local_model_path()
        if os.path.isdir(local_path):
            model_name = local_path
            self.tokenizer = AutoTokenizer.from_pretrained(
                model_name, local_files_only=True
            )
            self.model = AutoModelForSeq2SeqLM.from_pretrained(
                model_name, local_files_only=True
            )
        else:
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    def translate(self, text: str, src_lang: str, tgt_lang: str) -> str:
        src_code, tgt_code = _map_langs(src_lang, tgt_lang)
        self.tokenizer.src_lang = src_code
        inputs = self.tokenizer(text, return_tensors="pt")
        translated = self.model.generate(
            **inputs,
            forced_bos_token_id=self.tokenizer.lang_code_to_id[tgt_code],
        )
        return self.tokenizer.decode(translated[0], skip_special_tokens=True)


def _map_langs(src_lang: str, tgt_lang: str) -> Tuple[str, str]:
    if src_lang not in LANG_MAP:
        raise ValueError(f"Unsupported src language: {src_lang}")
    if tgt_lang not in LANG_MAP:
        raise ValueError(f"Unsupported tgt language: {tgt_lang}")
    return LANG_MAP[src_lang], LANG_MAP[tgt_lang]


def _local_model_path() -> str:
    return os.path.normpath(
        os.path.join(os.path.dirname(__file__), "..", "models", "nllb")
    )
