"""Diary blueprint - handles individual journal entries"""
from flask import Blueprint

diary_bp = Blueprint('diary', __name__, url_prefix='/diary')

from diary.routes import *  # noqa: E402, F401, F403
