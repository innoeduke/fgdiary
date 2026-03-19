#!/usr/bin/env python3
"""
Flask app to display daily journals
"""

from flask import Flask
from models import get_journals, get_journal
from routes import index, journal_by_date_str, journal_by_date, set_language

app = Flask(__name__)

# Register routes
app.add_url_rule('/', 'index', index)
app.add_url_rule('/<date_str>/', 'journal_by_date_str', journal_by_date_str)
app.add_url_rule('/<int:year>/<int:month>/<int:day>/', 'journal_by_date', journal_by_date)
app.add_url_rule('/lang/<lang>/', 'set_language', set_language)

if __name__ == '__main__':
    import os
    from pathlib import Path
    port = int(os.environ.get("PORT", 8080))
    journal_base = Path.home() / "workspaces" / "fugui-diary"
    print(f"🌻 富贵日记服务启动中...")
    print(f"📁 日记目录: {journal_base}")
    print(f"🌐 访问地址: http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=False)
