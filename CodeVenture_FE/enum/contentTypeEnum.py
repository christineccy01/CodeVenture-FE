from enum import Enum

class ContentTypeEnum(Enum):
    """Enum for content types.
    """
    EXTRACT = 1
    EXTRACT_WITH_EXAMPLES = 2
    MULTIPLE_CHOICE = 3
    SHORT_ANSWER = 4