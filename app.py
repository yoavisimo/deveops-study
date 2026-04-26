#!/usr/bin/env python3
"""Entry point for the Python backend.

The server is implemented in ``backend/server.py`` using **Flask**. It serves
the static frontend and handles ``POST /api/submit``. Install deps:
``pip install -r requirements.txt``.
"""

from backend.server import main

if __name__ == "__main__":
    main()
