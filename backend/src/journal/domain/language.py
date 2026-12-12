from enum import Enum


class Language(Enum):
    ENGLISH = "en"
    SWEDISH = "sv"


class SupportedSTTLanguage(Enum):
    ENGLISH = Language.ENGLISH
    SWEDISH = Language.SWEDISH


def to_supported_language(language: str) -> SupportedSTTLanguage | None:  # TODO ADD TESTS FOR DEF
    try:
        return SupportedSTTLanguage(Language(language.lower()))

    except ValueError:
        return None
