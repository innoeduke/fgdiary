"""Journal models"""
from pathlib import Path
import markdown
import bleach
from datetime import datetime

JOURNAL_DIR = Path.home() / ".openclaw" / "workspace" / "memory" / "journal"
JOURNAL_DIR_EN = Path.home() / ".openclaw" / "workspace" / "memory" / "journal_en"

def get_weekday(date_str, lang='zh'):
    """Get weekday from date string"""
    try:
        dt = datetime.strptime(date_str, '%Y-%m-%d')
        weekdays_en = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        weekdays_zh = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
        return weekdays_zh[dt.weekday()] if lang == 'zh' else weekdays_en[dt.weekday()]
    except:
        return ''

# Allowed HTML tags for bleach
ALLOWED_TAGS = list(bleach.sanitizer.ALLOWED_TAGS) + [
    'p', 'br', 'strong', 'em', 'u', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
    'ul', 'ol', 'li', 'blockquote', 'pre', 'code', 'span', 'div', 'hr'
]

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
        if line.strip().startswith('*2026'):  # Skip date line like "*2026-03-09 · Monday*"
            continue
        preview_lines.append(line)
    return process_content('\n'.join(preview_lines) + "...")

def get_journals():
    """Get all journal entries"""
    journals = []
    
    if not JOURNAL_DIR.exists():
        return journals
    
    for file in sorted(JOURNAL_DIR.glob("*.md"), reverse=True):
        try:
            content = file.read_text(encoding='utf-8')
            date_str = file.stem
            
            # Extract title (first line after #)
            title = "无标题"
            for line in content.split('\n'):
                line = line.strip()
                if line.startswith('# '):
                    title = line[2:].strip()
                    break
            
            # Get English version if exists
            en_file = JOURNAL_DIR_EN / f"{date_str}.md"
            title_en = title
            preview_en = ""
            if en_file.exists():
                en_content = en_file.read_text(encoding='utf-8')
                for line in en_content.split('\n'):
                    line = line.strip()
                    if line.startswith('# '):
                        title_en = line[2:].strip()
                        break
                preview_en = get_preview(en_content)
            
            html_content = process_content(content)
            preview = get_preview(content)
            
            journals.append({
                'date': date_str,
                'weekday': get_weekday(date_str),
                'weekday_en': get_weekday(date_str, 'en'),
                'title': title,
                'title_en': title_en,
                'content': html_content,
                'preview': preview,
                'preview_en': preview_en
            })
        except Exception as e:
            print(f"Error reading {file}: {e}")
    
    return journals

def get_journal(date_str):
    """Get a specific journal by date string with both Chinese and English versions"""
    file_path = JOURNAL_DIR / f"{date_str}.md"
    
    if not file_path.exists():
        return None
    
    content = file_path.read_text(encoding='utf-8')
    
    # Extract title
    title = "无标题"
    for line in content.split('\n'):
        line = line.strip()
        if line.startswith('# '):
            title = line[2:].strip()
            break
    
    # Get English version
    content_en = ""
    title_en = title
    en_file = JOURNAL_DIR_EN / f"{date_str}.md"
    if en_file.exists():
        content_en = en_file.read_text(encoding='utf-8')
        for line in content_en.split('\n'):
            line = line.strip()
            if line.startswith('# '):
                title_en = line[2:].strip()
                break
    
    html_content_zh = process_content(content)
    html_content_en = process_content(content_en) if content_en else ""
    
    # Add weekday to date
    from datetime import datetime
    try:
        dt = datetime.strptime(date_str, '%Y-%m-%d')
        weekday = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][dt.weekday()]
        date_display = f"{date_str} · {weekday}"
    except:
        date_display = date_str
    
    return {
        'date': date_display, 
        'date_raw': date_str,
        'title': title,
        'title_en': title_en,
        'content_zh': html_content_zh,
        'content_en': html_content_en
    }
