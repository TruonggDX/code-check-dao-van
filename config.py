from dotenv import load_dotenv
import os

load_dotenv()  

API_KEY = os.getenv("API_KEY")
SEARCH_ENGINE_ID = os.getenv("SEARCH_ENGINE_ID")
BASE_URL = os.getenv("BASE_URL")

SIMILARITY_THRESHOLD = 0.65
MAX_REQUESTS_PER_DAY = 100
REQUEST_DELAY = 1.2
MIN_SENTENCE_WORDS = 6
MAX_SENTENCE_WORDS = 25
MAX_RESULTS_PER_SEARCH = 5
RISK_LEVELS = {
    'CRITICAL': 40,
    'HIGH': 25,
    'MEDIUM': 15,
    'LOW': 5,
    'SAFE': 0
}

THEME_COLORS = {
    'PRIMARY': '#6366F1',
    'PRIMARY_DARK': '#4F46E5',
    'SECONDARY': '#EC4899',
    'SUCCESS': '#10B981',
    'WARNING': '#F59E0B',
    'DANGER': '#EF4444',
    'CRITICAL': '#DC2626',
    'BACKGROUND': '#F8FAFC',
    'SURFACE': '#FFFFFF',
    'SURFACE_ALT': '#F1F5F9',
    'TEXT_PRIMARY': '#1E293B',
    'TEXT_SECONDARY': '#64748B',
    'TEXT_MUTED': '#94A3B8',
    'BORDER': '#E2E8F0',
    'SHADOW': 'rgba(0, 0, 0, 0.1)',
    'GRADIENT_START': '#6366F1',
    'GRADIENT_END': '#8B5CF6',
    'GLASS_BG': 'rgba(255, 255, 255, 0.9)',
    'GLASS_BORDER': 'rgba(255, 255, 255, 0.3)'
}

FONTS = {
    'PRIMARY': ('Inter', 'SF Pro Display', 'Segoe UI', 'Arial'),
    'MONO': ('SF Mono', 'Consolas', 'Monaco', 'monospace')
}

UI_SETTINGS = {
    'WINDOW_WIDTH': 1200,
    'WINDOW_HEIGHT': 800,
    'MIN_WIDTH': 900,
    'MIN_HEIGHT': 600,
    'PADDING': 20,
    'BORDER_RADIUS': 12,
    'ANIMATION_DURATION': 300,
    'BLUR_STRENGTH': 20
}