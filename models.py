"""Journal models"""
from pathlib import Path
import markdown
import bleach

JOURNAL_DIR = Path.home() / ".openclaw" / "workspace" / "memory" / "journal"

# Allowed HTML tags for bleach
ALLOWED_TAGS = list(bleach.sanitizer.ALLOWED_TAGS) + [
    'p', 'br', 'strong', 'em', 'u', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
    'ul', 'ol', 'li', 'blockquote', 'pre', 'code', 'span', 'div', 'hr'
]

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
            
            # Convert markdown to HTML
            html_content = markdown.markdown(
                content,
                extensions=['extra', 'codehilite', 'tables']
            )
            html_content = bleach.clean(html_content, tags=ALLOWED_TAGS)
            
            # Strip H1 tag from content
            html_content = html_content.replace('<h1>', '<h1 class="d-none">', 1).replace('</h1>', '</h1>', 1)
            
            # Preview: skip first line (title) and quote, stop at first hr
            lines = content.split('\n')
            preview_content = '\n'.join(lines[2:])
            # Find first --- and cut there
            if '---' in preview_content:
                preview_content = preview_content.split('---')[0]
            preview = markdown.markdown(preview_content + "...")
            
            journals.append({
                'date': date_str,
                'title': title,
                'content': html_content,
                'preview': preview
            })
        except Exception as e:
            print(f"Error reading {file}: {e}")
    
    return journals

def get_journal(date_str):
    """Get a specific journal by date string"""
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
    
    html_content = markdown.markdown(
        content,
        extensions=['extra', 'codehilite', 'tables']
    )
    html_content = bleach.clean(html_content, tags=ALLOWED_TAGS)
    
    # Hide H1 tag since it's shown in header
    html_content = html_content.replace('<h1>', '<h1 class="d-none">', 1).replace('</h1>', '</h1>', 1)
    
    # Add weekday to date
    from datetime import datetime
    try:
        dt = datetime.strptime(date_str, '%Y-%m-%d')
        weekday = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][dt.weekday()]
        date_display = f"{date_str} · {weekday}"
    except:
        date_display = date_str
    
    return {'date': date_display, 'title': title, 'content': html_content}
