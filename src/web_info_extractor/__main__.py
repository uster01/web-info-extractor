"""Allow running the package with ``python -m web_info_extractor``."""

import sys

from .cli import main

sys.exit(main())
