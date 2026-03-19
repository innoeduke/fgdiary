"""Home blueprint - handles the home page listing"""
from flask import Blueprint

home_bp = Blueprint('home', __name__)

from home.routes import *  # noqa: E402, F401, F403
