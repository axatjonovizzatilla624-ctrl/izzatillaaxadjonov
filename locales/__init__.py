"""Localization system"""
from . import uz, ru, en

LOCALES = {
    "uz": uz.TEXTS,
    "ru": ru.TEXTS,
    "en": en.TEXTS,
}

def get_text(language: str, key: str, **kwargs) -> str:
    text = LOCALES.get(language, LOCALES["uz"]).get(key, f"Missing: {key}")
    return text.format(**kwargs) if kwargs else text

