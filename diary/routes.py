"""Diary blueprint routes"""
from flask import render_template, request, make_response
from diary import diary_bp
from diary.models import get_journal, get_journals, group_journals_by_date
from i18n import TRANSLATIONS


@diary_bp.route('/<int:year>/<int:month>/<int:day>/')
def show(year, month, day):
    """Display a specific diary entry"""
    lang = request.cookies.get('lang', 'zh')
    date_str = f"{year:04d}-{month:02d}-{day:02d}"
    journal = get_journal(date_str)

    if not journal:
        return "日记不存在", 404

    # Get all journals for sidebar navigation
    all_journals = get_journals()
    grouped_journals = group_journals_by_date(all_journals)

    t = TRANSLATIONS[lang]
    return render_template(
        'diary.html',
        journal=journal,
        all_journals=all_journals,
        grouped_journals=grouped_journals,
        lang=lang,
        t=t,
        TRANSLATIONS=TRANSLATIONS
    )


@diary_bp.route('/lang/<lang>/')
def set_language(lang):
    """Set language cookie and redirect back"""
    response = make_response()
    referer = request.referrer or '/'
    response = make_response(f'<script>window.location.href="{referer}"</script>')
    response.set_cookie('lang', lang, max_age=60 * 60 * 24 * 365)
    return response
