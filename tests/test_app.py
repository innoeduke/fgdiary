import pytest
import sys
from pathlib import Path
import markdown
import bleach

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from diary.models import get_journals, get_journal
from config import JOURNAL_BASE

@pytest.fixture
def client():
    from app import app
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

class TestJournalDir:
    def test_journal_dir_exists(self):
        assert JOURNAL_BASE.exists()

    def test_journal_dir_is_directory(self):
        assert JOURNAL_BASE.is_dir()

class TestMarkdownRendering:
    def test_markdown_basic(self):
        md = "# Hello"
        html = markdown.markdown(md)
        assert "<h1>Hello</h1>" in html

    def test_markdown_bold(self):
        md = "**bold**"
        html = markdown.markdown(md)
        assert "<strong>bold</strong>" in html

    def test_markdown_list(self):
        md = "- item1\n- item2"
        html = markdown.markdown(md)
        assert "<li>item1</li>" in html

class TestBleachSanitization:
    def test_bleach_removes_script(self):
        html = "<script>alert('xss')</script>"
        cleaned = bleach.clean(html)
        assert "<script>" not in cleaned

class TestRoutes:
    def test_index_route(self, client):
        response = client.get('/')
        assert response.status_code in [200, 404]

    def test_diary_route_format(self, client):
        """Updated route: /diary/<year>/<month>/<day>/"""
        response = client.get('/diary/2026/03/09/')
        assert response.status_code in [200, 404]

class TestApp:
    def test_app_exists(self):
        from app import app
        assert app is not None
