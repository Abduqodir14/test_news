DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100
MAX_BULK_GENERATE = 50

VALID_CATEGORIES = [
    "technology",
    "sports", 
    "politics",
    "entertainment",
    "science",
    "business",
    "health"
]

NEWS_CATEGORIES = VALID_CATEGORIES  # Alias for backward compatibility

MIN_TITLE_LENGTH = 1
MAX_TITLE_LENGTH = 255
MIN_CONTENT_LENGTH = 1
MAX_CONTENT_LENGTH = 10000
MIN_AUTHOR_LENGTH = 1
MAX_AUTHOR_LENGTH = 100
MIN_CATEGORY_LENGTH = 1
MAX_CATEGORY_LENGTH = 50

NEWS_NOT_FOUND_MSG = "News article not found"
VALIDATION_ERROR_MSG = "Validation error"
BAD_REQUEST_MSG = "Bad request"
