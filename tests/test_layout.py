import pytest
from app import app
from bs4 import BeautifulSoup

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page_layout_elements(client):
    """Test that the home page has the required layout containers"""
    response = client.get('/')
    assert response.status_code == 200
    soup = BeautifulSoup(response.data, 'html.parser')
    
    # Check for core three-column layout containers
    assert soup.find('div', class_='sidebar-left') is not None
    assert soup.find('div', class_='sidebar-right') is not None
    assert soup.find('div', class_='main-content') is not None
    
    # Check for mobile elements
    assert soup.find('div', class_='mobile-controls') is not None
    assert soup.find('div', id='mobileMenu') is not None
    assert soup.find('div', class_='mobile-header') is not None

def test_bilingual_title(client):
    """Test that the site title and main title are correctly rendered in both languages"""
    # Check zh
    client.set_cookie('lang', 'zh')
    response = client.get('/')
    soup = BeautifulSoup(response.data, 'html.parser')
    main_title = soup.find('h1', class_='page-title')
    assert main_title is not None
    assert '富贵日记' in main_title.text
    
    # Check en
    client.set_cookie('lang', 'en')
    response = client.get('/')
    soup = BeautifulSoup(response.data, 'html.parser')
    main_title = soup.find('h1', class_='page-title')
    assert main_title is not None
    assert "Rich's Diaries" in main_title.text

def test_article_list_moved_to_right(client):
    """Test that the article list is within the right sidebar"""
    response = client.get('/')
    soup = BeautifulSoup(response.data, 'html.parser')
    sidebar_right = soup.find('div', class_='sidebar-right')
    assert sidebar_right is not None
    assert sidebar_right.find('ul', class_='article-list') is not None

def test_universal_page_title(client):
    """Test that the page title is present in both home and journal views"""
    # Home page
    response = client.get('/')
    soup = BeautifulSoup(response.data, 'html.parser')
    assert soup.find('h1', class_='page-title') is not None
    
    # Journal page (if exists)
    from models import get_journals
    journals = get_journals()
    if journals:
        date_str = journals[0]['date']
        response = client.get(f"/{date_str.replace('-', '/')}/")
        soup = BeautifulSoup(response.data, 'html.parser')
        assert soup.find('h1', class_='page-title') is not None

def test_content_visibility(client):
    """Test that the journal content section is present and has active class"""
    from models import get_journals
    journals = get_journals()
    if journals:
        date_str = journals[0]['date']
        response = client.get(f"/{date_str.replace('-', '/')}/")
        soup = BeautifulSoup(response.data, 'html.parser')
        lang_sections = soup.find_all('div', class_='lang-section')
        assert len(lang_sections) > 0
        # At least one should have 'active' class
        assert any('active' in s.get('class', []) for s in lang_sections)
