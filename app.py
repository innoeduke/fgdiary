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
    print("🌻 富贵日记服务启动中...")
    print("📁 日记目录: ~/.openclaw/workspace/memory/journal")
    print("🌐 访问地址: http://localhost:5001")
    print("📖 访问日期: http://localhost:5001/2026-03-09/")
    app.run(host='0.0.0.0', port=5001, debug=False)
