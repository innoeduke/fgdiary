"""Home blueprint routes"""
from flask import render_template, request
from home import home_bp
from diary.models import get_journals, group_journals_by_date
from i18n import TRANSLATIONS


@home_bp.route('/')
def index():
    """Home page - list all journal entries"""
    from flask import current_app
    current_app.logger.debug("Accessing home page index")
    lang = request.cookies.get('lang', 'zh')
    journals = get_journals(include_content=False)
    grouped_journals = group_journals_by_date(journals)

    t = TRANSLATIONS[lang]
    return render_template(
        'home.html',
        journals=journals,
        all_journals=journals,
        grouped_journals=grouped_journals,
        lang=lang,
        t=t,
        TRANSLATIONS=TRANSLATIONS
    )
