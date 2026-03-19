#!/usr/bin/env python3
"""
Flask app to display daily journals — Fugui Diary (富贵日记)
"""
import os
from flask import Flask
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def create_app():
    """Application factory"""
    app = Flask(__name__)

    # Register blueprints
    from home import home_bp
    from diary import diary_bp

    app.add_url_rule('/lang/<lang>/', 'set_language', _set_language)
    app.register_blueprint(home_bp)
    app.register_blueprint(diary_bp)

    # Configure logging for debug mode
    if app.debug or os.environ.get('FLASK_DEBUG') == '1' or os.environ.get('FLASK_ENV') == 'development':
        import logging
        app.logger.setLevel(logging.DEBUG)
        app.logger.debug("Debug logging enabled")

    return app


def _set_language(lang):
    """Set language cookie and redirect back"""
    from flask import request, make_response
    referer = request.referrer or '/'
    response = make_response(f'<script>window.location.href="{referer}"</script>')
    response.set_cookie('lang', lang, max_age=60 * 60 * 24 * 365)
    return response


app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5001))
    debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    print(f"🌻 富贵日记服务启动中...")
    print(f"🌐 访问地址: http://localhost:{port} (Debug: {debug_mode})")
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
