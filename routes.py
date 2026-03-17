"""Flask routes"""
from flask import render_template, request, make_response
from models import get_journals, get_journal
from translations import get_all_translations

def group_journals_by_date(journals):
    """Group journals by year and month"""
    grouped = {}
    for j in journals:
        year = j['date'][:4]
        month = j['date'][5:7]
        if year not in grouped:
            grouped[year] = {}
        if month not in grouped[year]:
            grouped[year][month] = []
        grouped[year][month].append(j)
    return grouped

def index():
    """Home page - list all journals"""
    lang = request.cookies.get('lang', 'zh')
    journals = get_journals(include_content=False)
    grouped_journals = group_journals_by_date(journals)
    from translations import TRANSLATIONS
    t = TRANSLATIONS[lang]
    return render_template('index.html', journals=journals, all_journals=journals, grouped_journals=grouped_journals, lang=lang, t=t, TRANSLATIONS=TRANSLATIONS)

def set_language(lang):
    """Set language and redirect to previous page"""
    response = make_response()
    # Get the referrer to redirect back
    referer = request.referrer or '/'
    response = make_response(f'<script>window.location.href="{referer}"</script>')
    response.set_cookie('lang', lang, max_age=60*60*24*365)  # 1 year
    return response

def journal_by_date_str(date_str):
    """Get journal using dash format /2026-03-09/"""
    parts = date_str.split('-')
    if len(parts) == 3:
        year, month, day = parts
        return journal_by_date(int(year), int(month), int(day))
    return "日期格式错误", 404

def journal_by_date(year, month, day):
    """Get journal for specific date"""
    lang = request.cookies.get('lang', 'zh')
    date_str = f"{year:04d}-{month:02d}-{day:02d}"
    journal = get_journal(date_str)
    
    if not journal:
        return "日记不存在", 404
    
    # Always get all journals for sidebar
    all_journals = get_journals()
    grouped_journals = group_journals_by_date(all_journals)
    
    from translations import TRANSLATIONS
    t = TRANSLATIONS[lang]
    return render_template('index.html', journal=journal, all_journals=all_journals, grouped_journals=grouped_journals, lang=lang, t=t, TRANSLATIONS=TRANSLATIONS)
