"""Flask routes"""
from flask import render_template
from models import get_journals, get_journal

def index():
    """Home page - list all journals"""
    journals = get_journals()
    return render_template('index.html', journals=journals)

def journal_by_date_str(date_str):
    """Get journal using dash format /2026-03-09/"""
    parts = date_str.split('-')
    if len(parts) == 3:
        year, month, day = parts
        return journal_by_date(int(year), int(month), int(day))
    return "日期格式错误", 404

def journal_by_date(year, month, day):
    """Get journal for specific date"""
    date_str = f"{year:04d}-{month:02d}-{day:02d}"
    journal = get_journal(date_str)
    
    if not journal:
        return "日记不存在", 404
    
    return render_template('index.html', journal=journal)
