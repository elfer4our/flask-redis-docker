from flask import Flask

app = Flask(__name__)

from app import main  # if using blueprints or routing from here
