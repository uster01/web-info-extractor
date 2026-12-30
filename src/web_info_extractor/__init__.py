"""Extract a web page title and deduplicated absolute links."""

from .cli import main
from .extractor import ExtractionError, WebInfoExtractor, format_result
from .parser import parse_html

__version__ = "0.1.0"

__all__ = [
    "ExtractionError",
    "WebInfoExtractor",
    "__version__",
    "format_result",
    "main",
    "parse_html",
]
