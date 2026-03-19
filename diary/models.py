"""Journal data models - reading and processing markdown diary entries"""
from pathlib import Path
import markdown
import bleach
from datetime import datetime
import re

from config import JOURNAL_BASE

# Allowed HTML tags for bleach
ALLOWED_TAGS = list(bleach.sanitizer.ALLOWED_TAGS) + [
    'p', 'br', 'strong', 'em', 'u', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
    'ul', 'ol', 'li', 'blockquote', 'pre', 'code', 'span', 'div', 'hr'
]


def get_weekday(date_str, lang='zh'):
    """Get weekday from date string"""
    try:
        dt = datetime.strptime(date_str, '%Y-%m-%d')
        weekdays_en = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        weekdays_zh = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
        return weekdays_zh[dt.weekday()] if lang == 'zh' else weekdays_en[dt.weekday()]
    except Exception:
        return ''


def process_content(content):
    """Convert markdown content to sanitized HTML"""
    html_content = markdown.markdown(
        content,
        extensions=['extra', 'codehilite', 'tables']
    )
    html_content = bleach.clean(html_content, tags=ALLOWED_TAGS)
    # Hide H1 tag since it's shown in header
    html_content = html_content.replace('<h1>', '<h1 class="d-none">', 1).replace('</h1>', '</h1>', 1)
    return html_content


def get_preview(content):
    """Extract preview from content (skip title and quote, stop at first hr)"""
    lines = content.split('\n')
    preview_lines = []
    for line in lines[2:]:  # Skip title and quote
        if line.strip().startswith('---'):
            break
        if line.strip().startswith('*2026'):  # Skip date line
            continue
        preview_lines.append(line)
    return process_content('\n'.join(preview_lines) + "...")


def _extract_day_info(title, title_en):
    """Extract Day N info and clean titles"""
    day_match = re.search(r'Day\s*(\d+)', title, re.IGNORECASE)
    day_number = f"Day {day_match.group(1)}" if day_match else ""
    if day_number:
        title = re.sub(r'Day\s*\d+\s*[-·:]?\s*', '', title, flags=re.IGNORECASE).strip()

    title_en_final = title_en
    day_number_en = ""
    if title_en:
        en_day_match = re.search(r'Day\s*(\d+)', title_en, re.IGNORECASE)
        day_number_en = f"Day {en_day_match.group(1)}" if en_day_match else ""
        if day_number_en:
            title_en_final = re.sub(r'Day\s*\d+\s*[-·:]?\s*', '', title_en, flags=re.IGNORECASE).strip()

    return title, title_en_final, day_number, day_number_en or day_number


def _extract_title(content):
    """Extract title from markdown content"""
    for line in content.split('\n'):
        line = line.strip()
        if line.startswith('# '):
            return line[2:].strip()
    return "无标题"


def get_journals(include_content=False):
    """Get all journal entries. Set include_content=True to process full body markdown."""
    journals = []

    if not JOURNAL_BASE.exists():
        return journals

    # Scan YYYY/MM/ directory for DD_cn.md files
    for year_dir in sorted(JOURNAL_BASE.glob("*"), reverse=True):
        if not year_dir.is_dir() or not year_dir.name.isdigit():
            continue
        year = year_dir.name
        for month_dir in sorted(year_dir.glob("*"), reverse=True):
            if not month_dir.is_dir() or not month_dir.name.isdigit():
                continue
            month = month_dir.name
            for cn_file in sorted(month_dir.glob("*_cn.md"), reverse=True):
                try:
                    day = cn_file.stem.replace('_cn', '')
                    date_str = f"{year}-{month}-{day}"

                    content = cn_file.read_text(encoding='utf-8')
                    title = _extract_title(content)

                    # Get English version
                    en_file = month_dir / f"{day}_en.md"
                    title_en = title
                    preview_en = ""
                    if en_file.exists():
                        en_content = en_file.read_text(encoding='utf-8')
                        title_en = _extract_title(en_content)
                        preview_en = get_preview(en_content)

                    title, title_en, day_number, day_number_en = _extract_day_info(title, title_en)
                    preview = get_preview(content)

                    entry = {
                        'date': date_str,
                        'weekday': get_weekday(date_str),
                        'weekday_en': get_weekday(date_str, 'en'),
                        'title': title,
                        'title_en': title_en,
                        'day_number': day_number,
                        'day_number_en': day_number_en,
                        'preview': preview,
                        'preview_en': preview_en
                    }

                    if include_content:
                        entry['content'] = process_content(content)

                    journals.append(entry)
                except Exception as e:
                    print(f"Error reading {cn_file}: {e}")

    return journals


def get_journal(date_str):
    """Get a specific journal by date string with both Chinese and English versions"""
    try:
        dt = datetime.strptime(date_str, '%Y-%m-%d')
        year = f"{dt.year}"
        month = f"{dt.month:02d}"
        day = f"{dt.day:02d}"
    except Exception:
        return None

    cn_file = JOURNAL_BASE / year / month / f"{day}_cn.md"

    if not cn_file.exists():
        return None

    content = cn_file.read_text(encoding='utf-8')
    title = _extract_title(content)

    # Get English version
    content_en = ""
    title_en = title
    en_file = JOURNAL_BASE / year / month / f"{day}_en.md"
    if en_file.exists():
        content_en = en_file.read_text(encoding='utf-8')
        title_en = _extract_title(content_en)

    title, title_en, day_number, day_number_en = _extract_day_info(title, title_en)

    html_content_zh = process_content(content)
    html_content_en = process_content(content_en) if content_en else ""

    # Add weekday to date
    try:
        dt = datetime.strptime(date_str, '%Y-%m-%d')
        weekday = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][dt.weekday()]
        date_display = f"{date_str} · {weekday}"
    except Exception:
        date_display = date_str

    return {
        'date': date_display,
        'date_raw': date_str,
        'day_number': day_number,
        'day_number_en': day_number_en,
        'title': title,
        'title_en': title_en,
        'content_zh': html_content_zh,
        'content_en': html_content_en
    }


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
