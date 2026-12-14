import sys
from pathlib import Path
from serverless_wsgi import handle_request

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import app


def handler(event, context):
    return handle_request(app, event, context)
