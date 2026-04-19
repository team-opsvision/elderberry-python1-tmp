"""
WSGI config for elderberry-python1 project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "elderberry.settings")

application = get_wsgi_application()
