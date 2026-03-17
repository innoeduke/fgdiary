"""Internationalization (i18n) translations"""
import os
from pathlib import Path

# Get the journal directory
JOURNAL_DIR = Path.home() / ".openclaw" / "workspace" / "memory" / "journal"

TRANSLATIONS = {
    "zh": {
        "site_title": "富贵日记",
        "main_title": "富贵日记",
        "site_subtitle": "记录每一天的故事与思考",
        "back_to_home": "返回首页",
        "export_image": "导出图片",
        "exporting": "生成中...",
        "exported": "已导出!",
        "export_failed": "导出失败，请重试",
        "read_more": "阅读全文",
        "no_journals": "还没有日记",
        "no_journals_hint": "开始记录你的第一天吧",
        "today_impression": "今日印象",
        "today_emotion": "今日情绪",
        "today_mood": "今天心情：",
        "today_gains": "今日收获",
        "random_thoughts": "随便写写",
        "list_header": "文章列表",
        "mood_emoji": {
            "😀": "开心",
            "🙂": "愉快",
            "😐": "平静",
            "🙁": "低落",
            "😢": "难过"
        }
    },
    "en": {
        "site_title": "Fugui Diary",
        "main_title": "Rich's Diaries",
        "site_subtitle": "Stories and thoughts from each day",
        "back_to_home": "Back to Home",
        "export_image": "Export Image",
        "exporting": "Generating...",
        "exported": "Exported!",
        "export_failed": "Export failed, please try again",
        "read_more": "Read More",
        "no_journals": "No Journals Yet",
        "no_journals_hint": "Start recording your first day",
        "today_impression": "Today's Impression",
        "today_emotion": "Today's Emotion",
        "today_mood": "Today's mood:",
        "today_gains": "Today's Gains",
        "random_thoughts": "Random Thoughts",
        "list_header": "Articles",
        "mood_emoji": {
            "😀": "Happy",
            "🙂": "Cheerful",
            "😐": "Calm",
            "🙁": "Down",
            "😢": "Sad"
        }
    }
}

def get_translation(key, lang="zh"):
    """Get translation for a key"""
    return TRANSLATIONS.get(lang, TRANSLATIONS["zh"]).get(key, key)

def get_all_translations(lang="zh"):
    """Get all translations for a language"""
    return TRANSLATIONS.get(lang, TRANSLATIONS["zh"])
