# ── pelicanconf.py  (development settings) ───────────────────────────────────
from datetime import datetime
NOW             = datetime.now()

AUTHOR          = 'Church Administration'
SITENAME        = 'Grace Community Church'      # ← change to your church name
SITEURL         = ''                            # empty for local dev
CHURCH_TAGLINE  = 'Rooted in Faith · Growing Together'  # ← change me

PATH            = 'content'
TIMEZONE        = 'America/Chicago'             # ← change to your timezone
DEFAULT_LANG    = 'en'

# ── Content paths ─────────────────────────────────────────────────────────────
PAGE_PATHS      = ['pages']
ARTICLE_PATHS   = ['notes']
STATIC_PATHS    = ['images', 'admin']

# ── URL / save-as patterns ────────────────────────────────────────────────────
PAGE_URL        = '{slug}.html'
PAGE_SAVE_AS    = '{slug}.html'

ARTICLE_URL     = 'notes/{date:%Y}/{slug}.html'
ARTICLE_SAVE_AS = 'notes/{date:%Y}/{slug}.html'

CATEGORY_URL    = 'notes/'
CATEGORY_SAVE_AS = 'notes/index.html'

# ── Theme ─────────────────────────────────────────────────────────────────────
THEME           = 'themes/church'

# ── Navigation (order matters) ────────────────────────────────────────────────
MENUITEMS = [
    ('Home',             '/'),
    ('About Us',         '/about.html'),
    ('Our Pastor',       '/pastor.html'),
    ('Mission',          '/mission.html'),
    ('Ministries',       '/ministries.html'),
    ("Pastor's Notes",   '/notes/'),
]

# ── Feeds (off for now) ───────────────────────────────────────────────────────
FEED_ALL_ATOM          = None
CATEGORY_FEED_ATOM     = None
TRANSLATION_FEED_ATOM  = None
AUTHOR_FEED_ATOM       = None
AUTHOR_FEED_RSS        = None

DEFAULT_PAGINATION     = 5
DISPLAY_PAGES_ON_MENU  = False  # we control nav via MENUITEMS
DISPLAY_CATEGORIES_ON_MENU = False
