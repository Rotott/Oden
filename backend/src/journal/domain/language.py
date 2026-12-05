from enum import Enum


class Language(Enum):
    ENGLISH = "en"
    SWEDISH = "sv"


class SupportedSTTLanguage(Enum):
    ENGLISH = Language.ENGLISH
    SWEDISH = Language.SWEDISH
