from flask import Flask

app = Flask(__name__)


# Imported last because it imports `app` from here
from app import routes  # noqa: F401 - registers the routes