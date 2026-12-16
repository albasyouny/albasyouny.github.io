"""Builds Mohammad Albasyouny's site in Arabic (root) and English (/en) next to this file.

Edit the text or the WORKS list here, then run:  python3 build.py
"""
from pathlib import Path
import html
import math

ROOT = Path(__file__).resolve().parent
SITE = "https://albasyouny.github.io/"
YT = "https://www.youtube.com/@MALBASYOUNY"
FB = "https://www.facebook.com/ALBASYOUNYM"
EMAIL = "waelsrs@hotmail.com"
PHONE_DISPLAY = "+972 59-985-3985"
PHONE_TEL = "+972599853985"
WHATSAPP = "https://wa.me/972599853985"
JOIN = "https://www.youtube.com/channel/UCNi_lhW-pNnd6ahJK6YgCfQ/join"
GMAIL = f"https://mail.google.com/mail/?view=cm&fs=1&to={EMAIL}"
DONATE = "https://www.gofundme.com/f/support-the-young-palestinian-singer-from-Gaza"
V = "34"  # bump to make browsers fetch the new CSS/JS

PLAY = '<svg aria-hidden="true" width="14" height="16" viewBox="0 0 14 16"><path d="M1 1.5v13l12-6.5z" fill="currentColor"/></svg>'
ICON_YT = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path fill="currentColor" d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .6 12a31 31 0 0 0 .4 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-4.8 31 31 0 0 0-.4-4.8ZM9.7 15.1V8.9l5.8 3.1-5.8 3.1Z"/></svg>'
ICON_FB = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path fill="currentColor" d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21h3.1Z"/></svg>'
ICON_PHONE = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
ICON_WA = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.4-.3Z"/></svg>'
ICON_MAIL = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
CLOSE = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 18 18"><path d="M2 2l14 14M16 2L2 16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
ICON_MIC = '<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'
ICON_CAP = '<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>'
ICON_HEART = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>'
ICON_LIST = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h10M4 18h10"/><path d="M17 14.5v5l4-2.5z" fill="currentColor" stroke="none"/></svg>'
ICON_PIN = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
ICON_HOME = '<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M3 11 12 4l9 7M5 10v10h14V10"/></svg>'

# Real videos from the YouTube channel: (id, Arabic title, English title, category)
WORKS = [
    ("JESUb_mcH9E", "تفاءلوا", "Be Hopeful", "homeland"),
    ("OHZc86pmZgs", "رجال الفجر", "Men of the Dawn", "homeland"),
    ("saAKzWj0V5M", "يحياو أولاد بلادي", "Yahyaw Ouled Bladi", "nations"),
    ("o8I-kRB8aUA", "اليمن خير أمة", "Yemen, the Best of Nations", "nations"),
    ("WVrwzSr_N1Q", "جيشنا الجزائري", "Jayshona Aljazaery", "nations"),
    ("UNnqyDgEvlY", "موال يا إمي ودعيني", "Mawwal: Mother, Bid Me Farewell", "homeland"),
    ("cGuALYrugpU", "اليمن الشامخة", "Proud Yemen", "nations"),
    ("CVwDsbOeKno", "صمود — Sumud", "Sumud", "nations"),
    ("04SxpAon_rk", "علم اليمن يرفرف في سماء غزة", "The Flag of Yemen Over Gaza", "nations"),
    ("uFkPhUFpXhg", "رسالة لليمن الحبيب", "A Message to Beloved Yemen", "nations"),
    ("XZURilQoD7A", "Ireland's Call", "Ireland's Call", "world"),
    ("gzq7WMqZiDc", "جباليا.. أصمدي", "Jabalia, Hold On", "homeland"),
    ("bvWDpSEGDt4", "علم الجزائر يرفرف في سماء غزة", "The Flag of Algeria Over Gaza", "nations"),
    ("p8JBPt8sw8M", "علم سلطنة عمان يرفرف في سماء غزة", "The Flag of Oman Over Gaza", "nations"),
    ("L1uNAbseTtg", "Shosholoza", "Shosholoza", "world"),
    ("e6ZRNXVrtzw", "كل ذكرياتي", "All My Memories", "homeland"),
    ("dAPa-AEI0z8", "اليمن.. من جديد", "Yemen, Once Again", "nations"),
    ("wEZ4g2xC6Ak", "Pakistan & Afghanistan", "Pakistan & Afghanistan", "world"),
    ("bBbKYY7op60", "سامحوني أصدقائي", "Forgive Me, My Friends", "diary"),
    ("ZMdrh_Hm5hE", "أهوى اليمن", "I Love Yemen", "nations"),
    ("XgaL_tqAaDs", "رانا معاك يالخضرا 2022", "Rana M'ak Ya Lakhdra 2022", "nations"),
    ("4E38KQyj830", "الطيارة الصفراء 2022", "The Yellow Plane 2022", "nations"),
    ("EghL_e1bZ7w", "حب الجزائر", "7ob Aljazaer", "nations"),
    ("0j2M_FbtZfg", "جاي الجزائر", "Jay Aljazaer", "nations"),
    ("3_2Fza7dNZ8", "إن الجزائر في أحوالها عجب", "Algeria Is a Wonder", "nations"),
    ("sYAGLTPjP6k", "ارفع راسك لفوق — من حفلة مستغانم", "Raise Your Head High, live in Mostaganem", "nations"),
    ("4epORCkMnuU", "يا حبيبة يا قطر 2022", "Ya Habiba Ya Qatar 2022", "nations"),
    ("9ZV5N1ZPRTg", "أحلى قطر 2022", "Ahla Qatar 2022", "nations"),
    ("JYf0v8ZSWKM", "هل غرقت خيمتنا؟", "Did Our Tent Flood?", "diary"),
    ("igAeY0v1eA4", "بسبب المجاعة تعلّمنا الزراعة", "The Famine Taught Us to Farm", "diary"),
    ("27XGbll17NQ", "البسباس اليمني في غزة", "Yemeni Basbas in Gaza", "diary"),
    ("7mmJ8jzsDzQ", "ياقمري — الحلقة 24: زيارة واستقبال سرايدي", "Ya Qamari, Ep. 24: Seraïdi", "qamari"),
    ("wcA-QgQj-iU", "ياقمري — الحلقة 22: ولاية عنابة", "Ya Qamari, Ep. 22: Annaba", "qamari"),
    ("5GUJOtwjcV8", "ياقمري — الحلقة 16: حفلة مستغانم", "Ya Qamari, Ep. 16: Mostaganem", "qamari"),
    ("zuO30sVUBHI", "ياقمري — الحلقة 21: زاوية الهامل بالمسيلة", "Ya Qamari, Ep. 21: M'Sila", "qamari"),
]
BY_ID = {w[0]: w for w in WORKS}
SELECTED = [BY_ID[i] for i in ("saAKzWj0V5M", "o8I-kRB8aUA", "WVrwzSr_N1Q", "04SxpAon_rk", "UNnqyDgEvlY", "uFkPhUFpXhg", "cGuALYrugpU", "bvWDpSEGDt4", "OHZc86pmZgs")]
CATS = {
    "ar": {"homeland": "كليبات الوطن", "nations": "رسائل للشعوب", "world": "بلغات العالم", "diary": "يوميات غزة", "qamari": "برنامج ياقمري"},
    "en": {"homeland": "Songs of home", "nations": "Messages to nations", "world": "World languages", "diary": "Gaza diaries", "qamari": "Ya Qamari"},
}
PAGE_FILES = ["index.html", "about.html", "works.html", "support.html", "contact.html"]


def esc(s):
    return html.escape(s, quote=True)


class Lang:
    def __init__(self, code):
        self.code = code
        self.ar = code == "ar"
        self.dir = "rtl" if self.ar else "ltr"
        self.prefix = "" if self.ar else "../"       # path back to the site root (assets live there)
        self.out = ROOT if self.ar else ROOT / "en"

    def t(self, ar, en):
        return ar if self.ar else en

    def url(self, fn):
        """Absolute URL of a page in this language."""
        base = SITE if self.ar else SITE + "en/"
        return base + ("" if fn == "index.html" else fn)


def video_button(L, vid, title, big=False):
    # Grid cards use the 640px still (a fraction of the 1280px one); only the large featured clip needs maxres
    still = "maxresdefault" if big else "sddefault"
    return f'''<button class="video" type="button" data-video="{vid}" data-title="{esc(title)}" aria-label="{L.t('شغّل', 'Play')}: {esc(title)}">
        <img src="https://i.ytimg.com/vi/{vid}/{still}.jpg" data-fallback="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" decoding="async" width="1280" height="720">
        <span class="fallback-title" aria-hidden="true">{esc(title)}</span>
        <span class="play">{PLAY}</span>
      </button>'''


def work_item(L, work, hidden=False, delay=None):
    vid, ar, en, cat = work
    title = L.t(ar, en)
    attrs = ' aria-hidden="true"' if hidden else ''
    if delay is not None:
        attrs += f' style="--d:{delay}ms"'
    cls = "work reveal" if delay is not None else "work"
    btn = video_button(L, vid, title)
    if hidden:
        btn = btn.replace('<button ', '<button tabindex="-1" ', 1)
    return f'''<article class="{cls}" data-cat="{cat}"{attrs}>
      {btn}
      <div><h3>{esc(title)}</h3><span class="tag">{CATS[L.code][cat]}{(" <i>" + views_label(L, vid) + "</i>") if vid in VIEWS else ""}</span></div>
    </article>'''


def wave(n=24, cls="wave"):
    bars = []
    for i in range(n):
        h = 30 + int(70 * abs(math.sin(i * 1.7) * math.cos(i * .45)))
        bars.append(f'<i style="--h:{h}%;--i:{i}"></i>')
    return f'<div class="{cls}" aria-hidden="true">{"".join(bars)}</div>'


def big_wave(n=100):
    """A wave of sound bars across the whole banner; the bars near the title are brighter."""
    mid = (n - 1) / 2
    bars = []
    for i in range(n):
        h = 40 + int(190 * abs(math.sin(i * 0.37) * math.cos(i * 0.11)))
        dist = abs(i - mid)
        a = .9 if dist < 13 else (.5 if dist < 20 else .2)
        bars.append(f'<i style="--h:{h}px;--a:{a};--d:{int(dist * 45)}"></i>')
    return f'<div class="ph-bars" aria-hidden="true">{"".join(bars)}</div>'


def crumb(L, here):
    return f'<span class="crumb page-lead"><a href="index.html">{L.t("الرئيسية", "Home")}</a> / {here}</span>'


def page(L, fn, title, description, body, body_class="", preload_hero=False):
    P = L.prefix
    nav = [("index.html", L.t("الرئيسية", "Home")), ("about.html", L.t("قصتي", "My story")),
           ("works.html", L.t("أعمالي", "My work")), ("contact.html", L.t("تواصل", "Contact"))]
    links = "\n".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == fn else ""}>{lbl}</a></li>' for h, lbl in nav)
    other = Lang("en" if L.ar else "ar")
    switch_href = ("en/" if L.ar else "../") + fn
    switch = (f'<a class="lang" href="{switch_href}" hreflang="en" lang="en">EN</a>' if L.ar
              else f'<a class="lang" href="{switch_href}" hreflang="ar" lang="ar">عربي</a>')
    preload = f'<link rel="preload" as="image" href="{P}assets/img/hero-desktop.webp" media="(min-width: 861px)">\n<link rel="preload" as="image" href="{P}assets/img/hero-mobile.webp" media="(max-width: 860px)">\n' if preload_hero else ""
    # A share image per page (WhatsApp, Facebook, X); other pages keep the photo
    og_key = {"index.html": "home", "about.html": "about", "works.html": "works", "support.html": "support", "contact.html": "contact"}.get(fn)
    og_img = f"og-{og_key}{L.t('', '-en')}.jpg" if og_key else "og.jpg"
    og_h = "630" if og_key else "675"
    person = (f'{{"@context":"https://schema.org","@type":"Person","name":"{L.t("محمد وائل البسيوني", "Mohammad Wael Albasyouny")}",'
              f'"alternateName":"{L.t("Mohammad Albasyouny", "محمد البسيوني")}","jobTitle":"{L.t("منشد", "Nasheed artist")}",'
              f'"homeLocation":{{"@type":"Place","name":"{L.t("غزة، فلسطين", "Gaza, Palestine")}"}},"url":"{SITE}","sameAs":["{YT}","{FB}"]}}')
    return f'''<!doctype html>
<html lang="{L.code}" dir="{L.dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{L.url(fn)}">
<link rel="alternate" hreflang="ar" href="{Lang('ar').url(fn)}">
<link rel="alternate" hreflang="en" href="{Lang('en').url(fn)}">
<link rel="alternate" hreflang="x-default" href="{Lang('ar').url(fn)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{L.url(fn)}">
<meta property="og:image" content="{SITE}assets/img/{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="{og_h}">
<meta property="og:image:alt" content="{esc(title)}">
<meta name="twitter:image" content="{SITE}assets/img/{og_img}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{L.t('ar_AR', 'en_US')}">
<meta property="og:locale:alternate" content="{other.t('ar_AR', 'en_US')}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1A1611">
<link rel="icon" href="{P}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{P}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{P}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://i.ytimg.com">
<link href="https://fonts.googleapis.com/css2?family=Reem+Kufi:wght@500;700&family=Readex+Pro:wght@400;600&display=swap" rel="stylesheet">
{preload}<link rel="stylesheet" href="{P}assets/css/style.css?v={V}">
<script type="application/ld+json">{person}</script>
<script data-goatcounter="https://albasyouny.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head>
<body{f' class="{body_class}"' if body_class else ""}>
<a class="skip" href="#main">{L.t("انتقل إلى المحتوى", "Skip to content")}</a>
<header class="site-header">
  <div class="wrap nav">
    <a class="brand brand-kashida" href="index.html" aria-label="{L.t("البسيوني، الصفحة الرئيسية", "Albasyouny, home")}">{L.t("البسيـــــوني", "Albasyouny")}</a>
    <nav aria-label="{L.t('القائمة الرئيسية', 'Main menu')}"><ul class="nav-links" id="menu">
{links}
    </ul></nav>
    <div class="nav-actions">
      {switch}
      <a class="btn btn-support" href="support.html"{" aria-current=\"page\"" if fn == "support.html" else ""}>{L.t("ادعم محمد", "Support Mohammad")}</a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu" aria-label="{L.t('فتح القائمة', 'Open menu')}"><span></span></button>
    </div>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer is-dark">
  <div class="footer-ornament">
    <span class="footer-band" aria-hidden="true"></span>
    <a class="footer-name" href="index.html"><b>{L.t("محمد البسيوني", "Mohammad Albasyouny")}</b><span>{L.t("صوتٌ من غزة", "A voice from Gaza")}</span></a>
    <span class="footer-band" aria-hidden="true"></span>
  </div>
  <div class="wrap footer-body">
    <nav aria-label="{L.t('روابط التذييل', 'Footer links')}"><ul class="footer-links">
      {"".join(f'<li><a href="{h}">{lbl}</a></li>' for h, lbl in nav)}
    </ul></nav>
    <div class="footer-actions">
      <ul class="social-links">
        <li><a href="{YT}" target="_blank" rel="noopener" aria-label="{L.t('قناة يوتيوب', 'YouTube channel')}">{ICON_YT}</a></li>
        <li><a href="{FB}" target="_blank" rel="noopener" aria-label="{L.t('صفحة فيسبوك', 'Facebook page')}">{ICON_FB}</a></li>
      </ul>
      <a class="btn btn-support" href="{DONATE}" target="_blank" rel="noopener">{L.t("تبرّع عبر GoFundMe", "Donate via GoFundMe")}</a>
    </div>
  </div>
  <p class="copyright">© <span data-year>2026</span> {L.t("محمد وائل البسيوني", "Mohammad Wael Albasyouny")}</p>
</footer>
<div class="mobile-support"><span>{L.t("ادعم محمد", "Support Mohammad")}</span><a class="btn btn-support" href="{DONATE}" target="_blank" rel="noopener">{L.t("تبرّع الآن", "Donate now")}</a></div>
<div class="modal" aria-hidden="true" role="dialog" aria-modal="true" aria-label="{L.t('مشغّل الفيديو', 'Video player')}">
  <div class="modal-backdrop"></div>
  <div class="modal-dialog">
    <button class="modal-close" type="button" aria-label="{L.t('إغلاق الفيديو', 'Close video')}">{CLOSE}</button>
    <div class="modal-frame"></div>
    <p class="modal-title"></p>
  </div>
</div>
<div class="toast" role="status" aria-live="polite"></div>
<script src="{P}assets/js/main.js?v={V}"></script>
</body>
</html>
'''


# ---------------- Pages ----------------
def home(L):
    P = L.prefix
    sumud = L.t("رجال الفجر", "Men of the Dawn")
    hope = L.t("تفاءلوا", "Be Hopeful")
    k = L.t(" ألف", "K")
    return f'''
<section class="hero is-dark" aria-labelledby="hero-name">
  <div class="hero-media">
    <picture>
      <source media="(max-width: 860px)" srcset="{P}assets/img/hero-mobile.webp">
      <img src="{P}assets/img/hero-desktop.webp" alt="{L.t('محمد البسيوني مبتسماً', 'Mohammad Albasyouny smiling')}" width="1742" height="980" fetchpriority="high">
    </picture>
  </div>
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <span class="hero-role">{L.t("منشد فلسطيني من غزة", "Palestinian nasheed artist from Gaza")}</span>
      <h1 class="hero-name" id="hero-name"><span class="line"><span>{L.t("محمد", "Mohammad")}</span></span><span class="line"><span>{L.t("البسيوني", "Albasyouny")}</span></span></h1>
      <p class="hero-tagline">{L.t("صوتٌ من غزة", "A voice from Gaza")}</p>
      {wave(22)}
      <p class="hero-text">{L.t("أُنشد للأرض والناس والأمل، ولكل شعبٍ وقف مع غزة.", "I sing for the land, its people and hope, and for every nation that stood with Gaza.")}</p>
      <div class="hero-actions">
        <button class="btn btn-primary" type="button" data-video="JESUb_mcH9E" data-title="{esc(hope)}">{PLAY}{L.t("شاهد أحدث كليب", "Watch the latest clip")}</button>
        <a class="btn btn-ghost" href="{YT}?sub_confirmation=1" target="_blank" rel="noopener">{L.t("اشترك في قناتي على يوتيوب", "Subscribe to my YouTube channel")}</a>
      </div>
    </div>
  </div>
  <button class="now-playing" type="button" data-video="JESUb_mcH9E" data-title="{esc(hope)}">
    <span class="disc">{PLAY}</span>
    <span><small>{L.t("أحدث كليب", "Latest clip")}</small><b>{hope}</b></span>
  </button>
</section>

<section class="section">
  <div class="wrap intro">
    <blockquote class="quote reveal">{L.t("«١٧ عاماً من الحروب والحصار منذ ولادتي… لن تُثنينا عن إيماننا وطموحنا.»", "“17 years of wars and siege since I was born… they won't turn us away from our faith and our dreams.”")}</blockquote>
    <div class="intro-copy reveal">
      <h2>{L.t("من أنا", "Who I am")}</h2>
      <p>{L.t("أنا المنشد محمد وائل البسيوني. بدأت مسيرتي الفنية في الخامسة من عمري بكليب «على الحدود» عام 2014، ومنذ ذلك الحين أنتجتُ أكثر من 75 كليبًا لفلسطين ولشعوب عربية وإسلامية كثيرة.", "I'm the nasheed artist Mohammad Wael Albasyouny. My journey began at five with the clip “On the Border” in 2014, and since then I've produced more than 75 clips for Palestine and for many Arab and Muslim nations.")}</p>
      <a class="link-more" href="about.html">{L.t("اقرأ قصتي كاملة", "Read my full story")}</a>
    </div>
  </div>
</section>

<section class="section is-dark">
  <div class="wrap">
    <h2 class="nc-head reveal">{L.t("أحدث كليباتي", "My latest clips")}</h2>
    <div class="featured nc" data-switcher>
      <div class="nc-media reveal-img">
        <div class="nc-stage">
          <div class="nc-slide is-on">{video_button(L, "JESUb_mcH9E", hope, big=True)}</div>
          <div class="nc-slide" aria-hidden="true" inert>{video_button(L, "OHZc86pmZgs", sumud, big=True)}</div>
        </div>
        <div class="nc-tabs">
          <button class="nc-tab is-on" type="button" aria-pressed="true" aria-label="{L.t('اعرض كليب', 'Show the clip')} {esc(hope)}"><img src="https://i.ytimg.com/vi/JESUb_mcH9E/mqdefault.jpg" alt="" width="320" height="180" loading="lazy" decoding="async"><span class="nc-bar"></span></button>
          <button class="nc-tab" type="button" aria-pressed="false" aria-label="{L.t('اعرض كليب', 'Show the clip')} {esc(sumud)}"><img src="https://i.ytimg.com/vi/OHZc86pmZgs/mqdefault.jpg" alt="" width="320" height="180" loading="lazy" decoding="async"><span class="nc-bar"></span></button>
        </div>
      </div>
      <div class="nc-copies reveal">
        <div class="featured-copy nc-copy is-on">
          <span class="nc-badge">{L.t("جديد", "New")}</span>
          <h3>{hope}</h3>
          <p>{L.t("كليبي الجديد", "My new clip")}</p>
          <div><button class="btn btn-primary" type="button" data-video="JESUb_mcH9E" data-title="{esc(hope)}">{PLAY}{L.t("شاهد الكليب", "Watch the clip")}</button></div>
        </div>
        <div class="featured-copy nc-copy" hidden>
          <span class="nc-badge is-prev">{L.t("صدر قبله", "Released before")}</span>
          <h3>{sumud}</h3>
          <p>{L.t("كليبي الجديد", "My new clip")}</p>
          <div><button class="btn btn-primary" type="button" data-video="OHZc86pmZgs" data-title="{esc(sumud)}">{PLAY}{L.t("شاهد الكليب", "Watch the clip")}</button></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <h2>{L.t("الأكثر مشاهدة", "Most watched")}</h2>
      <div class="mq-head-end">
        <a class="link-more" href="works.html">{L.t("كل الأعمال", "All works")}</a>
        <div class="mq-nav" dir="ltr">
          <button class="mq-btn" type="button" data-mq="left" aria-label="{L.t("تحريك لليسار", "Scroll left")}"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
          <button class="mq-btn" type="button" data-mq="right" aria-label="{L.t("تحريك لليمين", "Scroll right")}"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
        </div>
      </div>
    </div>
    <div class="marquee reveal" aria-label="{L.t('الأكثر مشاهدة', 'Most watched')}">
      <div class="marquee-track">
        {"".join(work_item(L, w) for w in SELECTED)}
        {"".join(work_item(L, w, hidden=True) for w in SELECTED)}
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="support-band reveal">
      <div class="support-band-copy">
        <h2>{L.t("ادعم محمد", "Support Mohammad")}</h2>
        <p>{L.t("دمّرت الحرب بيته والاستوديو الذي كان يسجّل فيه. يساعده تبرّعك على إكمال دراسة الموسيقى وبناء استوديو جديد يعيل منه عائلته.", "His home and his studio were destroyed in the war. Your donation helps him finish his music studies and build a new studio to support his family.")}</p>
      </div>
      <div class="support-band-actions">
        <a class="btn btn-support" href="{DONATE}" target="_blank" rel="noopener">{L.t("تبرّع الآن", "Donate now")}</a>
        <small>{L.t("التبرّع آمن عبر GoFundMe", "Secure donation through GoFundMe")}</small>
        <a class="band-join" href="{JOIN}" target="_blank" rel="noopener">{ICON_HEART}{L.t("أو انضم إلى عضوية القناة على يوتيوب", "or become a member of the YouTube channel")}</a>
      </div>
    </div>
  </div>
</section>
'''


STORY_COUNTRIES = [('فلسطين', 'Palestine'), ('الجزائر', 'Algeria'), ('الأردن', 'Jordan'), ('مصر', 'Egypt'), ('العراق', 'Iraq'), ('السعودية', 'Saudi Arabia'), ('الكويت', 'Kuwait'), ('قطر', 'Qatar'), ('عُمان', 'Oman'), ('اليمن', 'Yemen'), ('تونس', 'Tunisia'), ('المغرب', 'Morocco'), ('موريتانيا', 'Mauritania'), ('الصومال', 'Somalia'), ('باكستان', 'Pakistan'), ('أفغانستان', 'Afghanistan'), ('إندونيسيا', 'Indonesia'), ('جنوب أفريقيا', 'South Africa'), ('إيرلندا', 'Ireland')]
STORY_P = [('أنا المنشد محمد وائل البسيوني. بدأت موهبتي ومسيرتي الفنية في الخامسة من عمري بكليب «على الحدود» عام 2014، الذي انتشر انتشارًا واسعًا محليًا وفي الوطن العربي والإسلامي.', "I'm the nasheed artist Mohammad Wael Albasyouny. My talent and my artistic journey began when I was five, with the clip “On the Border” in 2014, which spread widely in Palestine and across the Arab and Muslim world."), ('ومنذ تلك الفترة حتى بداية الحرب على غزة عام 2023، أنتجتُ أكثر من 75 كليبًا وطنيًا فلسطينيًا وعربيًا وإسلاميًا؛ أنشدتُ فيها لفلسطين عشرات الكليبات، وكذلك للجزائر والأردن ومصر والعراق والسعودية والكويت وقطر وعُمان واليمن وتونس والمغرب وموريتانيا والصومال وباكستان وأفغانستان وإندونيسيا وجنوب أفريقيا وإيرلندا وغيرها.', 'From then until the war on Gaza began in 2023, I produced more than 75 national clips, Palestinian, Arab and Islamic. I sang dozens of clips for Palestine, and for Algeria, Jordan, Egypt, Iraq, Saudi Arabia, Kuwait, Qatar, Oman, Yemen, Tunisia, Morocco, Mauritania, Somalia, Pakistan, Afghanistan, Indonesia, South Africa, Ireland and more.'), ('تُوِّجت مسيرتي بعدد من الجوائز المحلية، وبالمشاركة في احتفالات وفعاليات وطنية في غزة وخارجها، في قطر والجزائر ومصر. وتلقّيتُ دعوات كثيرة للمشاركة في احتفالات في الإمارات والأردن ولبنان والهند وغيرها، لكن الحصار المفروض على غزة وإغلاق المعبر حالا دون مغادرتي لها.', 'My journey has been crowned with local awards and with performances at national celebrations and events in Gaza and abroad, in Qatar, Algeria and Egypt. I received many invitations to perform in the UAE, Jordan, Lebanon, India and elsewhere, but the siege on Gaza and the closed crossing kept me from leaving.'), ('ومع بداية الحرب على غزة عام 2023 أنجزتُ آخر كليباتي: «نزحنا على الحدود» و«غزاوي» و«كل ذكرياتي» و«جباليا اصمدي»، وكليبات كثيرة تضامنًا مع الشعوب العربية. ومع بلوغي السابعة عشرة بدأت مرحلة فنية جديدة من حياتي، بعد أن ودّعتُ الطفولة وأصبحتُ شابًا.', 'When the war on Gaza began in 2023, I completed my latest clips: “We Were Displaced to the Border,” “Ghazzawi,” “All My Memories” and “Jabalia, Hold On,” along with many clips in solidarity with Arab nations. Now, at seventeen, a new artistic chapter of my life has begun, as I leave childhood behind and become a young man.'), ('يمكنكم متابعة قناتي على يوتيوب «البسيوني تي في» لمشاهدة أعمالي السابقة، والقادمة قريبًا بإذن الله.', 'Follow my YouTube channel, Albasyouny TV, to watch my earlier work, and new work coming soon, God willing.')]


COUNTRY_CLIPS = {
    "فلسطين": ["JESUb_mcH9E", "OHZc86pmZgs", "gzq7WMqZiDc", "e6ZRNXVrtzw", "UNnqyDgEvlY", "CVwDsbOeKno"],
    "الجزائر": ["saAKzWj0V5M", "WVrwzSr_N1Q", "XgaL_tqAaDs", "4E38KQyj830", "EghL_e1bZ7w", "0j2M_FbtZfg", "3_2Fza7dNZ8", "sYAGLTPjP6k", "bvWDpSEGDt4"],
    "قطر": ["4epORCkMnuU", "9ZV5N1ZPRTg"],
    "عُمان": ["p8JBPt8sw8M"],
    "اليمن": ["o8I-kRB8aUA", "04SxpAon_rk", "uFkPhUFpXhg", "cGuALYrugpU", "dAPa-AEI0z8", "ZMdrh_Hm5hE"],
    "باكستان": ["wEZ4g2xC6Ak"],
    "أفغانستان": ["wEZ4g2xC6Ak"],
    "جنوب أفريقيا": ["L1uNAbseTtg"],
    "إيرلندا": ["XZURilQoD7A"],
}


def country_sheet(L, i, name, vids):
    items = ""
    for j, vid in enumerate(vids):
        w = BY_ID[vid]; t = L.t(w[1], w[2])
        items += f'''<li><button class="ep" type="button" data-video="{vid}" data-title="{esc(t)}" style="--i:{j}">
            <span class="ep-thumb"><img src="https://i.ytimg.com/vi/{vid}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy" decoding="async"><span class="ep-play">{PLAY}</span></span>
            <span class="ep-text"><b class="ep-title">{esc(t)}</b>{("<small>" + views_label(L, vid) + "</small>") if vid in VIEWS else ""}</span>
          </button></li>'''
    n = len(vids)
    count = L.t((f"{n} كليبات" if n <= 10 else f"{n} كليبًا") if n > 2 else ("كليبان" if n == 2 else "كليب واحد"), f"{n} clip{'s' if n > 1 else ''}")
    return f'''<div class="sheet sheet-country" id="country-{i}" role="dialog" aria-modal="true" aria-labelledby="country-{i}-t" aria-hidden="true">
  <div class="sheet-backdrop" data-close></div>
  <div class="sheet-panel">
    <button class="sheet-close" type="button" data-close aria-label="{L.t("إغلاق", "Close")}">{CLOSE}</button>
    <div class="sheet-body">
      <span class="sheet-band-top" aria-hidden="true"></span>
      <span class="sheet-kicker">{L.t("أنشدتُ لـ", "Sung for")}</span>
      <h3 id="country-{i}-t">{name}</h3>
      <p class="sheet-about">{count} {L.t("على القناة. اضغط على أي كليب لتشغيله.", "on the channel. Tap any clip to play it.")}</p>
      <ol class="eps">{items}</ol>
    </div>
  </div>
</div>'''


def country_wall(L):
    names = [L.t(a, b) for a, b in STORY_COUNTRIES]
    home = names[0]
    rows = ""
    for r in range(7):
        k = (r * 4) % len(names)
        seq = names[k:] + names[:k]
        sep = '<i aria-hidden="true">✕</i>'
        words = sep.join(f'<b>{n}</b>' if (r == 3 and n == home) else f'<span>{n}</span>' for n in seq) + sep
        rows += f'<div class="wall-row{" wall-rev" if r % 2 else ""}" style="--dur:{90 + r * 8}s"><div class="wall-track"><span class="wall-set">{words}</span><span class="wall-set">{words}</span></div></div>'
    return f'<div class="wall" dir="ltr" aria-hidden="true">{rows}</div>'


def story_b(L):
    p1, p2, p3, p4, _ = [L.t(a, b) for a, b in STORY_P]
    p1_rest = p1.split(". ", 1)[1]
    chips, sheets = "", ""
    for i, (a, b) in enumerate(STORY_COUNTRIES):
        name = L.t(a, b); home = " chip-home" if i == 0 else ""
        vids = COUNTRY_CLIPS.get(a)
        if vids:
            chips += f'<li style="--i:{i}" class="chip-li"><button class="chip chip-btn{home}" type="button" data-sheet="country-{i}" aria-haspopup="dialog">{name}<span class="chip-n">{len(vids)}</span></button></li>'
            sheets += country_sheet(L, i, name, vids)
        else:
            chips += f'<li style="--i:{i}" class="chip-li"><span class="chip chip-off{home}">{name}</span></li>'
    bars = "".join(f'<span style="--h:{h};--d:{(i % 9) * 0.37:.2f}s"></span>' for i, h in enumerate([.3, .5, .8, .45, .95, .6, .35, .7, .5, .85, .4, .65, .3, .75, .55, .9, .45, .6, .35, .8, .5, .7, .4, .95, .55, .3, .65, .85, .45, .6]))
    return f'''<section class="section is-dark story-b">
  <div class="story-b-bars" aria-hidden="true">{bars}</div>
  <div class="wrap">
    <div class="story-b-grid">
      <div class="story-b-copy">
        <h2 class="sb-name reveal"><span class="sb-kicker">{L.t("أنا المنشد", "I'm the nasheed artist")}</span><span class="line"><span>{L.t("محمد وائل", "Mohammad Wael")}</span></span><span class="line"><span>{L.t("البسيوني", "Albasyouny")}</span></span></h2>
        <p class="reveal" style="--d:200ms">{p1_rest}</p>
        <p class="reveal" style="--d:280ms">{p3}</p>
      </div>
      <div class="story-b-count">
        <div class="big-count reveal"><strong data-count="75" data-prefix="+" data-observe data-latin="1" dir="ltr">+75</strong><span>{L.t("كليبًا", "clips")}</span></div>
        <p class="reveal" style="--d:120ms">{L.t("من 2014 حتى 2023، أنشدتُ فيها لـ: (اضغط على دولة لمشاهدة كليباتها)", "From 2014 to 2023, sung for (tap a country to watch its clips):")}</p>
        <ul class="chips reveal" style="--d:200ms" aria-label="{L.t("الدول التي أنشد لها", "Countries he has sung for")}">{chips}</ul>
      </div>
    </div>
    <div class="story-b-war reveal">
      <span class="story-b-year">2023</span>
      <p>{p4}</p>
    </div>
  </div>
  <span class="story-b-band" aria-hidden="true"></span>
</section>
{sheets}'''


def about(L):
    P = L.prefix
    items = [
        (L.t("٢٠١٤", "2014"), L.t("البداية: «على الحدود»", "The start: “On the Border”"),
         L.t("بدأتُ مسيرتي الفنية في الخامسة من عمري بكليب «على الحدود»، الذي انتشر انتشارًا واسعًا محليًا وفي الوطن العربي والإسلامي.",
             "I began my artistic journey at five with the clip “On the Border,” which spread widely in Palestine and across the Arab and Muslim world.")),
        (L.t("٢٠١٤ – ٢٠٢٣", "2014 – 2023"), L.t("أكثر من ٧٥ كليبًا", "More than 75 clips"),
         L.t("أنتجتُ أكثر من ٧٥ كليبًا وطنيًا فلسطينيًا وعربيًا وإسلاميًا؛ أنشدتُ لفلسطين عشرات الكليبات، وللجزائر والأردن ومصر والعراق والسعودية والكويت وقطر وعُمان واليمن وتونس والمغرب وموريتانيا والصومال وباكستان وأفغانستان وإندونيسيا وجنوب أفريقيا وإيرلندا وغيرها.",
             "I produced more than 75 national clips, Palestinian, Arab and Islamic: dozens for Palestine, and others for Algeria, Jordan, Egypt, Iraq, Saudi Arabia, Kuwait, Qatar, Oman, Yemen, Tunisia, Morocco, Mauritania, Somalia, Pakistan, Afghanistan, Indonesia, South Africa, Ireland and more.")),
        (L.t("جوائز ومشاركات", "Awards and stages"), L.t("من غزة إلى قطر والجزائر ومصر", "From Gaza to Qatar, Algeria and Egypt"),
         L.t("تُوِّجت مسيرتي بعدد من الجوائز المحلية، وشاركتُ في احتفالات وفعاليات وطنية في غزة وخارجها، في قطر والجزائر ومصر. وتلقّيتُ دعوات من الإمارات والأردن ولبنان والهند وغيرها، لكن الحصار وإغلاق المعبر حالا دون سفري.",
             "My journey was crowned with local awards and performances at national celebrations in Gaza and abroad, in Qatar, Algeria and Egypt. Invitations came from the UAE, Jordan, Lebanon, India and elsewhere, but the siege and the closed crossing kept me from travelling.")),
        (L.t("أكتوبر ٢٠٢٣", "October 2023"), L.t("الحرب على غزة", "The war on Gaza"),
         L.t("مع بداية الحرب أنجزتُ آخر كليباتي: «نزحنا على الحدود» و«غزاوي» و«كل ذكرياتي» و«جباليا اصمدي»، وكليبات كثيرة تضامنًا مع الشعوب العربية، ووثّقتُ حياتنا في الخيمة والنزوح.",
             "When the war began I completed my latest clips, “We Were Displaced to the Border,” “Ghazzawi,” “All My Memories” and “Jabalia, Hold On,” with many clips in solidarity with Arab nations, and I documented our life in the tent and in displacement.")),
        (L.t("٢٠٢٥", "2025"), L.t("١٠٠ ألف مشترك", "100,000 subscribers"),
         L.t("تجاوزت القناة ١٠٠ ألف مشترك، وأنشدتُ بلغات شعوب أخرى وتراثها، مثل Ireland's Call وShosholoza، و«صمود» لأسطول الصمود العالمي.",
             "The channel passed 100,000 subscribers, and I sang in other languages and traditions, like Ireland's Call, Shosholoza, and Sumud for the Global Sumud Flotilla.")),
        (L.t("اليوم", "Today"), L.t("مرحلة فنية جديدة", "A new chapter"),
         L.t("مع بلوغي السابعة عشرة بدأت مرحلة فنية جديدة من حياتي بعد أن ودّعتُ الطفولة. وأحاول أن أواصل مسيرتي الفنية رغم الصعوبات الكثيرة التي تواجهني.",
             "At seventeen, a new artistic chapter has begun as I leave childhood behind. I try to keep going with my artistic journey despite the many difficulties I face.")),
    ]
    li = "\n".join(f'<li class="reveal"><time>{a}</time><h3>{b}</h3><p>{c}</p></li>' for a, b, c in items)
    return f'''
<section class="page-hero is-dark ph-joined ph-wall">
  {country_wall(L)}
  <div class="wrap">
    <h1 class="page-title"><span class="line"><span>{L.t("قصتي", "My story")}</span></span></h1>
    <p class="page-lead">{L.t("أنشدتُ لفلسطين، ولأكثر من 18 شعبًا وقف معها.", "I've sung for Palestine, and for more than 18 nations that stood with it.")}</p>
  </div>
</section>
{story_b(L)}
<section class="section story-tl">
  <div class="wrap">
    <figure class="tl-photo reveal-img"><img src="{P}assets/img/mohammad-albasyouny.webp" alt="{L.t('محمد البسيوني', 'Mohammad Albasyouny')}" width="858" height="980" loading="lazy" decoding="async"><span class="story-photo-band" aria-hidden="true"></span></figure>
    <div class="timeline tl-center"><span class="line-fill" aria-hidden="true"></span><ol>
        {li}
    </ol></div>
    <p class="tl-follow reveal">{L.t("يمكنكم متابعة قناتي على يوتيوب «البسيوني تي في» لمشاهدة أعمالي السابقة، والقادمة قريبًا بإذن الله.", "Follow my YouTube channel, Albasyouny TV, to watch my earlier work, and new work coming soon, God willing.")}</p>
    <div class="hero-actions tl-actions reveal">
      <a class="btn btn-primary" href="works.html">{L.t("شاهد أعمالي", "Watch my work")}</a>
      <a class="btn btn-ghost" href="support.html">{L.t("ادعمني", "Support me")}</a>
    </div>
  </div>
</section>
'''


def works_page(L):
    P = L.prefix
    filters = f'<button class="filter" type="button" data-filter="all" aria-pressed="true">{L.t("الكل", "All")}</button>' + "".join(
        f'<button class="filter" type="button" data-filter="{k}" aria-pressed="false">{v}</button>' for k, v in CATS[L.code].items() if k != "qamari")
    return f'''
<section class="page-hero is-dark ph-vinyl">
  <div class="ph-object" aria-hidden="true">
    <div class="vinyl"><div class="vinyl-label"><b>{L.t("البسيوني", "Albasyouny")}</b><span>{L.t("صوتٌ من غزة", "A voice from Gaza")}</span></div></div>
    <div class="sleeve"><img src="{P}assets/img/hero-mobile.webp" alt="" width="858" height="980" loading="lazy" decoding="async"><span>{L.t("كل الكليبات", "Every clip")}</span></div>
  </div>
  <div class="wrap ph-copy">
    {crumb(L, L.t("أعمالي", "My work"))}
    <h1 class="page-title"><span class="line"><span>{L.t("أعمالي", "My work")}</span></span></h1>
    <p class="page-lead">{L.t("الأكثر مشاهدة أولًا، ثم البرامج، ثم كل الكليبات مصنّفة. اضغط على أي عمل لتشغيله.", "The most watched first, then the shows, then every clip by category. Tap any work to play it.")}</p>
  </div>
</section>
{top_watched(L)}
{playlists(L)}
<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><h2>{L.t("كل الكليبات", "All clips")}</h2><p>{L.t("اختر تصنيفًا لتصفية الكليبات.", "Pick a category to filter the clips.")}</p></div>
    <div class="filters tabs reveal" role="group" aria-label="{L.t('تصفية الأعمال', 'Filter works')}">{filters}</div>
    <p class="sr-only filter-status" role="status" aria-live="polite"></p>
    <div class="works">
      {"".join(work_item(L, w, delay=(i % 3) * 110) for i, w in enumerate(x for x in WORKS if x[3] != "qamari"))}
    </div>
    <div class="works-more"><a class="btn btn-ghost" href="{YT}/videos" target="_blank" rel="noopener">{L.t("كل الأعمال على يوتيوب", "All works on YouTube")}</a></div>
  </div>
</section>
'''


VIEWS = {"saAKzWj0V5M": 2300, "o8I-kRB8aUA": 1100, "WVrwzSr_N1Q": 899, "04SxpAon_rk": 563,
         "UNnqyDgEvlY": 432, "uFkPhUFpXhg": 340, "cGuALYrugpU": 248, "bvWDpSEGDt4": 215}


def views_label(L, vid):
    v = VIEWS.get(vid)
    if not v:
        return ""
    if v >= 1000:
        n = f"{v/1000:.1f}".rstrip("0").rstrip(".")
        return L.t(f"{n} مليون مشاهدة", f"{n}M views")
    return L.t(f"{v} ألف مشاهدة", f"{v}K views")


def top_watched(L):
    ranked = sorted(VIEWS, key=VIEWS.get, reverse=True)
    first, rest = ranked[0], ranked[1:]
    w = BY_ID[first]; t = L.t(w[1], w[2])
    feat = f'''<button class="top-feat reveal" type="button" data-video="{first}" data-title="{esc(t)}">
      <span class="top-feat-img"><img src="https://i.ytimg.com/vi/{first}/maxresdefault.jpg" data-fallback="https://i.ytimg.com/vi/{first}/hqdefault.jpg" alt="" width="1280" height="720" loading="lazy" decoding="async"><span class="top-play">{PLAY}</span></span>
      <span class="top-feat-text"><span class="top-rank">1</span><span><b>{esc(t)}</b><small>{views_label(L, first)}</small></span></span>
    </button>'''
    rows = "".join(f'''<li><button class="top-row reveal" type="button" style="--d:{i*60}ms" data-video="{vid}" data-title="{esc(L.t(BY_ID[vid][1], BY_ID[vid][2]))}">
        <span class="top-rank">{i+2}</span>
        <span class="top-thumb"><img src="https://i.ytimg.com/vi/{vid}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy" decoding="async"></span>
        <span class="top-row-text"><b>{esc(L.t(BY_ID[vid][1], BY_ID[vid][2]))}</b><small>{views_label(L, vid)}</small></span>
      </button></li>''' for i, vid in enumerate(rest))
    return f'''<section class="section top-section">
  <div class="wrap">
    <div class="section-head reveal"><h2>{L.t("الأكثر مشاهدة", "Most watched")}</h2><p>{L.t("الكليبات التي وصلت إلى أكبر عدد من الناس على يوتيوب.", "The clips that reached the most people on YouTube.")}</p></div>
    <div class="top-grid">{feat}<ol class="top-list">{rows}</ol></div>
  </div>
</section>'''

PLAYLISTS = [
    {"key": "qamari", "list": "PL3pIek3l5CZDy55R6wGoxfhVJJsc23x_W", "ar": "برنامج ياقمري", "en": "The Ya Qamari show", "n": 24, "unit": ("حلقة", "episodes"),
     "short": ("جولة فنية في ولايات الجزائر بمناسبة ستينية الاستقلال.", "An artistic tour of Algeria's provinces for the 60th anniversary of independence."),
     "about": ("برنامج توثيقي قدّمه محمد على قناته، وثّق فيه جولته الفنية في الجزائر بمناسبة الذكرى الستين للاستقلال عام 2022. تنقّل فيه بين الولايات، وأحيا حفلات، والتقى أهلها وتعرّف إلى تراثها.",
               "A documentary show Mohammad hosted on his channel, documenting his artistic tour of Algeria for the 60th anniversary of independence in 2022. He travelled between provinces, gave concerts, and met the people and their heritage."),
     "eps": [
        ("hQuR33lyScU", "1", ("جولة الفنان الفنية في الجزائر", "The artistic tour of Algeria begins"), ("القاهرة", "Cairo"), ("بداية البرنامج والرحلة نحو الجزائر.", "The show opens and the journey to Algeria begins.")),
        ("Ptcv6Fw5tys", "2", ("إلى الجزائر", "On to Algeria"), ("في الطريق", "On the way"), ("الطريق إلى الجزائر.", "The road to Algeria.")),
        ("vocSd4Rls-4", "3", ("الوصول إلى الجزائر", "Arriving in Algeria"), ("الجزائر العاصمة", "Algiers"), ("لحظة الوصول إلى الجزائر واستقباله.", "Arriving in Algeria and the welcome.")),
        ("ipGGZwL6bOI", "4", ("تكريم وزارة المجاهدين وزيارة قسنطينة", "Honoured by the Ministry of Mujahideen, and Constantine"), ("قسنطينة", "Constantine"), ("تكريم من وزارة المجاهدين، وزيارة مدينة قسنطينة.", "An honour from the Ministry of Mujahideen and a visit to Constantine.")),
        ("UdDuxE458L8", "5", ("تكريم معالي وزيرة الثقافة والفنون", "Honoured by the Minister of Culture and Arts"), ("الجزائر العاصمة", "Algiers"), ("تكريم من وزيرة الثقافة والفنون الجزائرية.", "An honour from Algeria's Minister of Culture and Arts.")),
        ("KkVhXSDN8f4", "6", ("تكريمات واستقبالات رسمية", "Official honours and receptions"), ("الجزائر العاصمة", "Algiers"), ("استقبالات وتكريمات رسمية.", "Official receptions and honours.")),
        ("zlqaQlHQ0GM", "7", ("أول رحلة سياحية في الجزائر العاصمة", "First sightseeing trip in Algiers"), ("الجزائر العاصمة", "Algiers"), ("جولة سياحية أولى في العاصمة.", "A first sightseeing tour of the capital.")),
        ("SEO60CCYiRo", "8", ("زيارات وتكريم الجزائر العاصمة", "Visits and an honour in Algiers"), ("الجزائر العاصمة", "Algiers"), ("زيارات وتكريم في العاصمة.", "Visits and an honour in the capital.")),
        ("Zdv5APSQLS4", "9", ("حديقة التجارب العلمية الحامة", "The Hamma Botanical Garden"), ("الجزائر العاصمة", "Algiers"), ("جولة في حديقة التجارب بالحامة.", "A walk through the Hamma garden.")),
        ("25uwloK9pzE", "10", ("تيبازة كما لم تروها من قبل (1)", "Tipaza as never seen before (1)"), ("تيبازة", "Tipaza"), ("الجزء الأول من زيارة تيبازة.", "Part one of the Tipaza visit.")),
        ("113P-ZwP2iQ", "11", ("تيبازة كما لم تروها من قبل (2)", "Tipaza as never seen before (2)"), ("تيبازة", "Tipaza"), ("الجزء الثاني من زيارة تيبازة.", "Part two of the Tipaza visit.")),
        ("LnT-Y1RZUbE", "12", ("زيارة شرشال", "A visit to Cherchell"), ("شرشال", "Cherchell"), ("زيارة مدينة شرشال الساحلية.", "A visit to the coastal town of Cherchell.")),
        ("nfA4cRR0TyU", "13", ("المتحف الوطني للمجاهد", "The National Museum of the Mujahid"), ("الجزائر العاصمة", "Algiers"), ("زيارة المتحف الوطني للمجاهد.", "A visit to the National Museum of the Mujahid.")),
        ("8vgWt_N-fsc", "14", ("حفل دار الأوبرا الجزائرية", "Concert at the Algiers Opera House"), ("الجزائر العاصمة", "Algiers"), ("حفل في دار الأوبرا الجزائرية.", "A concert at the Algiers Opera House.")),
        ("YNqgJh1s0PU", "15", ("مستغانم", "Mostaganem"), ("مستغانم", "Mostaganem"), ("زيارة مدينة مستغانم.", "A visit to Mostaganem.")),
        ("5GUJOtwjcV8", "16", ("حفلة مستغانم", "Concert in Mostaganem"), ("مستغانم", "Mostaganem"), ("حفلة أحياها في مستغانم.", "A concert in Mostaganem.")),
        ("HbEOtFv-h_4", "17", ("غليزان", "Relizane"), ("غليزان", "Relizane"), ("زيارة ولاية غليزان.", "A visit to Relizane.")),
        ("XQrskxxeU8M", "18", ("حفلة غليزان", "Concert in Relizane"), ("غليزان", "Relizane"), ("حفلة أحياها في غليزان.", "A concert in Relizane.")),
        ("we6xLNsE-Q0", "19", ("المسيلة (1)", "M'Sila (1)"), ("المسيلة", "M'Sila"), ("الجزء الأول من زيارة المسيلة.", "Part one of the M'Sila visit.")),
        ("RXm2M7dUfV0", "20", ("المسيلة (2): مدينة الألعاب", "M'Sila (2): the amusement park"), ("المسيلة", "M'Sila"), ("رحلة ترفيهية في مدينة الألعاب.", "A fun day at the amusement park.")),
        ("zuO30sVUBHI", "21", ("المسيلة (3): زاوية الهامل القاسمية", "M'Sila (3): Zawiya El Hamel"), ("المسيلة", "M'Sila"), ("زيارة زاوية الهامل القاسمية.", "A visit to Zawiya El Hamel.")),
        ("wcA-QgQj-iU", "22", ("زيارة ولاية عنابة (1)", "Annaba (1)"), ("عنابة", "Annaba"), ("الجزء الأول من زيارة عنابة.", "Part one of the Annaba visit.")),
        ("HB2t1uevyuI", "23", ("عنابة (2): الرماية ودار الباي", "Annaba (2): archery and Dar El Bey"), ("عنابة", "Annaba"), ("الرماية ودار الباي التقليدية.", "Archery and the traditional Dar El Bey.")),
        ("7mmJ8jzsDzQ", "24", ("زيارة واستقبال سرايدي", "A welcome in Seraïdi"), ("سرايدي، عنابة", "Seraïdi, Annaba"), ("زيارة سرايدي واستقبال أهلها له.", "A visit to Seraïdi and its people's welcome.")),
     ]},
    {"key": "algeria", "list": "PL3pIek3l5CZC74C9yuNRNrRnC5OQQ3JbW", "ar": "البسيوني يُنشد للجزائر", "en": "Albasyouny sings for Algeria", "n": 9, "unit": ("كليبات", "clips"),
     "short": ("كليبات للجزائر وشعبها وجيشها.", "Clips for Algeria, its people and its army."),
     "about": ("كليبات أنشدها محمد للجزائر بصوت فلسطيني، ومنها أكثر أعماله مشاهدة على القناة.",
               "Clips Mohammad sang for Algeria in a Palestinian voice, including the most watched work on his channel."),
     "eps": [
        ("XgaL_tqAaDs", "", ("رانا معاك يالخضرا 2022", "Rana M'ak Ya Lakhdra 2022"), ("تشجيع المنتخب", "Cheering the team"), ("كليب تشجيعي للمنتخب الجزائري.", "A clip cheering on Algeria's national team.")),
        ("4E38KQyj830", "", ("الطيارة الصفراء 2022", "The Yellow Plane 2022"), ("أغنية جزائرية", "An Algerian song"), ("أداؤه للأغنية الجزائرية «الطيارة الصفراء».", "His take on the Algerian song “The Yellow Plane.”")),
        ("saAKzWj0V5M", "", ("يحياو أولاد بلادي", "Yahyaw Ouled Bladi"), ("أغنية جزائرية", "An Algerian song"), ("أجمل أغنية جزائرية بصوت فلسطيني، وأكثر كليباته مشاهدة.", "A beloved Algerian song in a Palestinian voice, his most watched clip.")),
        ("G5l-Tvrlwpc", "", ("محمد أبكى الحاجّة في تيبازة", "An elderly woman moved to tears in Tipaza"), ("تيبازة", "Tipaza"), ("مقطع قصير من تيبازة.", "A short from Tipaza.")),
        ("WVrwzSr_N1Q", "", ("جيشنا الجزائري", "Jayshona Aljazaery"), ("تحية للجيش", "A salute to the army"), ("كليب يحيّي الجيش الوطني الشعبي.", "A clip saluting the People's National Army.")),
        ("EghL_e1bZ7w", "", ("حب الجزائر", "7ob Aljazaer"), ("الجزائر", "Algeria"), ("كليب «حب الجزائر».", "The clip “Love of Algeria.”")),
        ("0j2M_FbtZfg", "", ("جاي الجزائر", "Jay Aljazaer"), ("الجزائر", "Algeria"), ("كليب «جاي الجزائر».", "The clip “Coming to Algeria.”")),
        ("2o7ICwMrZVc", "", ("الطريق إلى تيبازة", "The road to Tipaza"), ("تيبازة", "Tipaza"), ("جمال الجزائر على الطريق إلى تيبازة.", "Algeria's beauty on the road to Tipaza.")),
        ("3_2Fza7dNZ8", "", ("إن الجزائر في أحوالها عجب", "Algeria Is a Wonder"), ("5 جويلية 2023", "5 July 2023"), ("بمناسبة عيد الاستقلال 2023.", "For Independence Day 2023.")),
     ]},
    {"key": "qatar", "list": "PL3pIek3l5CZC9QJrTnTPXiRbmqqmhR9qn", "ar": "البسيوني يُنشد لقطر", "en": "Albasyouny sings for Qatar", "n": 2, "unit": ("كليبان", "clips"),
     "short": ("كليبان بمناسبة كأس العالم قطر 2022.", "Two clips for the 2022 World Cup in Qatar."),
     "about": ("كليبان أنشدهما محمد احتفاءً باستضافة قطر لكأس العالم 2022، ومنهما «يا حبيبة يا قطر».",
               "Two clips Mohammad sang to celebrate Qatar hosting the 2022 World Cup, including “Ya Habiba Ya Qatar.”"),
     "eps": [
        ("4epORCkMnuU", "", ("يا حبيبة يا قطر 2022", "Ya Habiba Ya Qatar 2022"), ("كأس العالم", "World Cup"), ("احتفاءً باستضافة قطر لكأس العالم.", "Celebrating Qatar hosting the World Cup.")),
        ("9ZV5N1ZPRTg", "", ("أحلى قطر 2022", "Ahla Qatar 2022"), ("كأس العالم", "World Cup"), ("كليب ثانٍ بمناسبة كأس العالم 2022.", "A second clip for the 2022 World Cup.")),
     ]},
]


def playlists(L):
    cards, sheets = [], []
    for i, pl in enumerate(PLAYLISTS):
        k = pl["key"]
        title = L.t(pl["ar"], pl["en"])
        unit = L.t(*pl["unit"])
        img = f'{L.prefix}assets/img/pl-{k}.webp'
        cover = f'https://i.ytimg.com/vi/{pl["eps"][0][0]}/hqdefault.jpg' if pl["eps"] else img
        cards.append(f'''<button class="pl reveal" type="button" style="--d:{i*110}ms" data-sheet="sheet-{k}" aria-haspopup="dialog">
        <span class="pl-thumb"><img src="{img}" alt="" width="316" height="168" loading="lazy" decoding="async"><span class="pl-count">{ICON_LIST}<b>{pl["n"]}</b> {unit}</span></span>
        <span class="pl-body"><b>{title}</b><small>{L.t(*pl["short"])}</small><span class="pl-open">{L.t("استعرض القائمة", "Browse the list")}</span></span>
      </button>''')
        eps = ""
        for j, (vid, num, t, place, blurb) in enumerate(pl["eps"]):
            idx = (int(num) - 1) if num else j
            label = num if num else str(j + 1)
            et = L.t(*t)
            if vid:
                attrs = f'data-video="{vid}"'
                thumb = f'<img src="https://i.ytimg.com/vi/{vid}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy" decoding="async">'
            else:
                attrs = f'data-video="" data-list="{pl["list"]}" data-index="{idx}"'
                thumb = f'<span class="ep-tile" aria-hidden="true"><b>{label}</b></span>'
            small = f'<small>{L.t(*blurb)}</small>' if blurb[0] else ""
            eps += f'''<li><button class="ep" type="button" {attrs} data-title="{esc(title + ' — ' + et)}" style="--i:{j}">
            <span class="ep-thumb">{thumb}<span class="ep-play">{PLAY}</span></span>
            <span class="ep-text"><span class="ep-meta"><b class="ep-num">{(L.t("الحلقة ", "Ep. ") + label) if num else label}</b><span class="ep-place">{ICON_PIN}{L.t(*place)}</span></span><b class="ep-title">{et}</b>{small}</span>
          </button></li>'''
        if not eps:
            eps_html = ""
        else:
            eps_html = f'<h4 class="sheet-sub">{L.t("حلقات البرنامج", "Episodes") if k == "qamari" else L.t("من كليبات القائمة", "From this list")}</h4><ol class="eps">{eps}</ol>'
        sheets.append(f'''<div class="sheet" id="sheet-{k}" role="dialog" aria-modal="true" aria-labelledby="sheet-{k}-t" aria-hidden="true">
  <div class="sheet-backdrop" data-close></div>
  <div class="sheet-panel">
    <button class="sheet-close" type="button" data-close aria-label="{L.t("إغلاق", "Close")}">{CLOSE}</button>
    <div class="sheet-cover"><img src="{cover}" alt="" width="480" height="360" loading="lazy" decoding="async"><span class="sheet-band" aria-hidden="true"></span></div>
    <div class="sheet-body">
      <span class="sheet-kicker">{ICON_LIST}{pl["n"]} {unit}</span>
      <h3 id="sheet-{k}-t">{title}</h3>
      <p class="sheet-about">{L.t(*pl["about"])}</p>
      <div class="sheet-actions">
        <button class="btn btn-primary" type="button" data-video="" data-list="{pl["list"]}" data-title="{esc(title)}">{PLAY}{L.t("شغّل القائمة كاملة", "Play the whole list")}</button>
        <a class="btn btn-ghost" href="https://www.youtube.com/playlist?list={pl["list"]}" target="_blank" rel="noopener">{ICON_YT}{L.t("افتحها على يوتيوب", "Open on YouTube")}</a>
      </div>
      {eps_html}
    </div>
  </div>
</div>''')
    return f'''<section class="section pl-section">
  <div class="wrap">
    <div class="section-head reveal"><h2>{L.t("البرامج وقوائم التشغيل", "Shows and playlists")}</h2><p>{L.t("اضغط على أي قائمة لتتعرّف إليها وتشاهد حلقاتها.", "Tap any list to learn about it and watch its episodes.")}</p></div>
    <div class="pls">{"".join(cards)}</div>
  </div>
</section>
{"".join(sheets)}'''


def support(L):
    proof = [("vtItf9l6WPs", L.t("مبادرة البسيوني الخيرية", "Albasyouny Charitable Initiative")),
             ("0o773geRZkA", L.t("مشروع سُقيا الماء", "Water Supply Project")),
             ("0VXBQVonhCU", L.t("توزيع سلة غذائية بتبرع يمني", "Food Baskets from a Yemeni Donor"))]
    tag = L.t("مبادرة", "Initiative")
    return f'''
<section class="page-hero is-dark">
  <div class="wrap">
    {crumb(L, L.t("ادعم محمد", "Support Mohammad"))}
    <h1 class="page-title"><span class="line"><span>{L.t("ادعم محمد", "Support Mohammad")}</span></span></h1>
    {wave(18)}
    <p class="page-lead">{L.t("دمّرت الحرب بيت محمد والاستوديو الذي كان يسجّل فيه. يساعده تبرّعك على بناء حياة جديدة له ولعائلته، وعلى مواصلة رسالته الفنية.", "The war destroyed Mohammad's home and the studio where he recorded. Your donation helps him and his family build a new life, and carry on with his artistic message.")}</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><h2>{L.t("أين يذهب دعمك", "Where your support goes")}</h2></div>
    <div class="ways">
      <div class="way reveal">{ICON_CAP}<h3>{L.t("دراسة الموسيقى", "Music studies")}</h3><p>{L.t("يُكمل محمد دراسته الموسيقية في الخارج، ويطوّر صوته وموهبته.", "Mohammad continues his music studies abroad and develops his voice.")}</p></div>
      <div class="way reveal">{ICON_MIC}<h3>{L.t("استوديو جديد", "A new studio")}</h3><p>{L.t("بديلًا عن الاستوديو الذي دُمّر، مكانٌ يسجّل فيه كليباته ويعمل منه.", "A place to record and work, to replace the one that was destroyed.")}</p></div>
      <div class="way reveal">{ICON_HOME}<h3>{L.t("حياة جديدة للعائلة", "A new life for the family")}</h3><p>{L.t("دخلٌ ثابت لمحمد وعائلته بعد أن فقدوا بيتهم.", "A steady income for Mohammad and his family after losing their home.")}</p></div>
    </div>
    <div class="support-band donate-box reveal">
      <div class="support-band-copy">
        <h2>{L.t("الحملة الرسمية", "The official campaign")}</h2>
        <p>{L.t("«Gaza — Help Mohamad &amp; his Family to build a new life». الحملة على GoFundMe باسم محمد البسيوني نفسه.", "“Gaza — Help Mohamad &amp; his Family to build a new life”, a GoFundMe campaign in Mohammad Albasyouny's own name.")}</p>
      </div>
      <div class="support-band-actions">
        <a class="btn btn-support" href="{DONATE}" target="_blank" rel="noopener">{L.t("تبرّع الآن", "Donate now")}</a>
        <small>{L.t("التبرّع آمن عبر GoFundMe", "Secure donation through GoFundMe")}</small>
        <a class="band-join" href="{JOIN}" target="_blank" rel="noopener">{ICON_HEART}{L.t("أو انضم إلى عضوية القناة على يوتيوب", "or become a member of the YouTube channel")}</a>
      </div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><h2>{L.t("مبادراته الخيرية في غزة", "His charity work in Gaza")}</h2><p>{L.t("حتى في فترة الحرب، لم يتوقف محمد البسيوني عن مبادرات الخير بالمُتاح ولو كان قليلًا.", "Even during the war, Mohammad Albasyouny never stopped his charity work, with whatever little was available.")}</p></div>
    <div class="proof">
      {"".join(f'<article class="work">{video_button(L, v, t)}<div><h3>{esc(t)}</h3><span class="tag">{tag}</span></div></article>' for v, t in proof)}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><h2>{L.t("ساعد صوته على الوصول", "Help his voice travel")}</h2><p>{L.t("مشاركةٌ واحدة قد توصل كليبه إلى جمهور جديد.", "One share can bring his clip to new people.")}</p></div>
    <div class="free-ways">
      <a href="{YT}?sub_confirmation=1" target="_blank" rel="noopener">{ICON_YT}<span><b>{L.t("اشترك في القناة", "Subscribe to the channel")}</b><small>{L.t("يوتيوب،", "YouTube,")} Albasyouny TV</small></span></a>
      <a href="{FB}" target="_blank" rel="noopener">{ICON_FB}<span><b>{L.t("تابع الصفحة", "Follow the page")}</b><small>{L.t("فيسبوك", "Facebook")}</small></span></a>
      <a href="{JOIN}" target="_blank" rel="noopener">{ICON_HEART}<span><b>{L.t("انضم إلى عضوية القناة", "Become a channel member")}</b><small>{L.t("عضوية يوتيوب، Albasyouny TV", "YouTube membership, Albasyouny TV")}</small></span></a>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><h2>{L.t("أسئلة شائعة", "Questions")}</h2></div>
    <div class="faq">
      <details><summary>{L.t("من يستلم التبرعات؟", "Who receives the donations?")}</summary><p class="answer">{L.t("الحملة على GoFundMe باسم محمد البسيوني نفسه، وتصل التبرعات إليه وإلى عائلته مباشرة.", "The GoFundMe campaign is in Mohammad Albasyouny's own name, and donations go directly to him and his family.")}</p></details>
      <details><summary>{L.t("فيمَ تُصرف التبرعات؟", "What are donations used for?")}</summary><p class="answer">{L.t("على دراسة محمد للموسيقى في الخارج، واستوديو جديد بدلًا من الذي دُمّر، ومصدر دخل للعائلة.", "Mohammad's music studies abroad, a new studio to replace the one that was destroyed, and an income for the family.")}</p></details>
      <details><summary>{L.t("كيف أعرف أن المساعدات وصلت؟", "How do I know the help arrives?")}</summary><p class="answer">{L.t("ننشر صورًا وفيديوهات من كل توزيع على قناة يوتيوب وصفحة فيسبوك، مثل الفيديوهات أعلاه.", "We post photos and videos of every distribution on the YouTube channel and the Facebook page, like the videos above.")}</p></details>
    </div>
  </div>
</section>
'''


def contact(L):
    types = L.t(["مقابلة صحفية", "تعاون فني", "فعالية أو حفلة", "دعم وتبرع", "أمر آخر"],
                ["Interview", "Artistic collaboration", "Event or concert", "Support and donations", "Something else"])
    return f'''
<section class="page-hero is-dark ph-wave">
  {big_wave()}
  <div class="wrap ph-copy">
    {crumb(L, L.t("تواصل", "Contact"))}
    <h1 class="page-title"><span class="line"><span>{L.t("تواصل", "Contact")}</span></span></h1>
    <p class="page-lead">{L.t("للمقابلات الصحفية والتعاون الفني والفعاليات. تصل الرسائل إلى مدير أعمال الفنان محمد البسيوني، والده م. وائل البسيوني.", "For interviews, artistic collaborations and events. Messages go to Mohammad Albasyouny's manager, his father, Eng. Wael Albasyouny.")}</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact">
    <div class="form-card reveal">
    <div class="form-card-head"><h2>{L.t("أرسل لنا رسالة", "Send us a message")}</h2><p>{L.t("تُفتح الرسالة جاهزة في Gmail، وما عليك إلا الضغط على إرسال.", "Your message opens ready in Gmail. Just press send.")}</p></div>
    <form class="form" action="mailto:{EMAIL}" method="post" enctype="text/plain" data-gmail="{EMAIL}">
      <div class="field reveal" style="--d:0ms"><label for="f-name">{L.t("الاسم", "Name")}</label><input id="f-name" name="{L.t('الاسم', 'Name')}" autocomplete="name" required></div>
      <div class="field reveal" style="--d:90ms"><label for="f-email">{L.t("البريد الإلكتروني", "Email")}</label><input id="f-email" name="{L.t('البريد الإلكتروني', 'Email')}" type="email" autocomplete="email" dir="ltr" required><span class="hint">{L.t("سنردّ عليك على هذا البريد.", "We'll reply to this email.")}</span></div>
      <div class="field reveal" style="--d:180ms"><label for="f-type">{L.t("نوع الطلب", "Request type")}</label>
        <select id="f-type" name="{L.t('نوع الطلب', 'Request type')}">{"".join(f"<option>{o}</option>" for o in types)}</select></div>
      <div class="field reveal" style="--d:270ms"><label for="f-msg">{L.t("الرسالة", "Message")}</label><textarea id="f-msg" name="{L.t('الرسالة', 'Message')}" required></textarea></div>
      <div class="reveal" style="--d:360ms"><button class="btn btn-primary" type="submit">{ICON_MAIL}{L.t("افتح الرسالة في Gmail", "Open in Gmail")}</button></div>
    </form>
    </div>
    <div class="press">
      <div class="contact-card is-dark reveal" style="--d:120ms">
        <span class="contact-band" aria-hidden="true"></span>
        <h3>{L.t("تواصل مباشر", "Reach us directly")}</h3>
        <p>{L.t("أسرع طريقة للوصول إلى عائلة محمد.", "The quickest way to reach Mohammad's family.")}</p>
        <a class="contact-line" href="{WHATSAPP}" target="_blank" rel="noopener"><i>{ICON_WA}</i><span><small>{L.t("واتساب", "WhatsApp")}</small><b dir="ltr">{PHONE_DISPLAY}</b></span></a>
        <a class="contact-line" href="{GMAIL}" target="_blank" rel="noopener"><i>{ICON_MAIL}</i><span><small>Email</small><b>{L.t("أرسل بريدًا إلكترونيًا", "Send an email")}</b></span></a>
      </div>
      <div class="press-card reveal" style="--d:200ms">
        <h3>{L.t("نبذة جاهزة للإعلام", "Press bio")}</h3>
        <p id="bio-ar" lang="ar" dir="rtl">محمد وائل البسيوني منشد فلسطيني من غزة. بدأ مسيرته الفنية في الخامسة من عمره بكليب «على الحدود» عام 2014، وأنتج حتى عام 2023 أكثر من 75 كليبًا وطنيًا فلسطينيًا وعربيًا وإسلاميًا. شارك في احتفالات وطنية في غزة وقطر والجزائر ومصر، ونال عددًا من الجوائز المحلية. لقناته Albasyouny TV أكثر من 100 ألف مشترك، ومن أشهر كليباته «يحياو أولاد بلادي» الذي تجاوز مليوني مشاهدة، و«اليمن خير أمة».</p>
        <button class="btn btn-ghost copy-btn" type="button" data-copy="bio-ar">{L.t("انسخ النبذة بالعربي", "Copy Arabic bio")}</button>
        <p id="bio-en" class="bio-en" lang="en">Mohammad Wael Albasyouny is a Palestinian nasheed artist from Gaza. He began at age five with the clip “On the Border” in 2014, and by 2023 had produced more than 75 Palestinian, Arab and Islamic national clips. He has performed at national celebrations in Gaza, Qatar, Algeria and Egypt, and won several local awards. His channel, Albasyouny TV, has over 100,000 subscribers; his best-known clips include “Yahyaw Ouled Bladi,” with over two million views, and “Yemen, the Best of Nations.”</p>
        <button class="btn btn-ghost copy-btn" type="button" data-copy="bio-en">{L.t("انسخ النبذة بالإنجليزي", "Copy English bio")}</button>
      </div>
      <div class="socials reveal" style="--d:300ms">
        <a class="btn btn-ghost" href="{YT}" target="_blank" rel="noopener">{ICON_YT}{L.t("يوتيوب", "YouTube")}</a>
        <a class="btn btn-ghost" href="{FB}" target="_blank" rel="noopener">{ICON_FB}{L.t("فيسبوك", "Facebook")}</a>
      </div>
    </div>
  </div>
</section>
'''


def not_found():
    """One 404 page for both languages; root-absolute paths because it can be served at any URL."""
    return f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>الصفحة غير موجودة | محمد البسيوني</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Reem+Kufi:wght@500;700&family=Readex+Pro:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v={V}">
<script data-goatcounter="https://albasyouny.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head>
<body class="page-dark">
<main id="main" class="page-hero is-dark ph-wave" style="min-height:100svh">
  {big_wave()}
  <div class="wrap ph-copy">
    <h1 class="page-title" style="font-size:clamp(4rem,14vw,9rem)">404</h1>
    <p class="page-lead">الصفحة التي تبحث عنها غير موجودة، أو نُقلت إلى مكان آخر.</p>
    <p class="page-lead" lang="en" dir="ltr">This page doesn't exist or has moved.</p>
    <div class="hero-actions" style="justify-content:center;margin-top:1.5rem">
      <a class="btn btn-primary" href="/">العودة إلى الرئيسية</a>
      <a class="btn btn-ghost" href="/en/" lang="en">Go to the English home</a>
    </div>
  </div>
</main>
<script src="/assets/js/main.js?v={V}"></script>
</body>
</html>
'''


def build():
    for code in ("ar", "en"):
        L = Lang(code)
        L.out.mkdir(exist_ok=True)
        pages = [
            ("index.html", L.t("محمد البسيوني | منشد فلسطيني من غزة", "Mohammad Albasyouny | Palestinian nasheed artist from Gaza"),
             L.t("الموقع الرسمي لمحمد وائل البسيوني، منشد فلسطيني من غزة. كليبات ورسائل ويوميات، وطرق لدعمه.", "The official site of Mohammad Wael Albasyouny, a Palestinian nasheed artist from Gaza. Songs, messages, diaries, and ways to support him."),
             home(L), "", True),
            ("about.html", L.t("قصتي | محمد البسيوني", "My story | Mohammad Albasyouny"),
             L.t("قصة محمد وائل البسيوني، من برنامج «ياقمري» في الجزائر إلى كليبات الصمود من غزة.", "Mohammad Wael Albasyouny's story, from the Ya Qamari travel show in Algeria to songs of steadfastness from Gaza."),
             about(L), "", False),
            ("works.html", L.t("أعمالي | محمد البسيوني", "My work | Mohammad Albasyouny"),
             L.t("كليبات محمد البسيوني ورسائله للشعوب ويومياته من غزة.", "Mohammad Albasyouny's songs, messages to nations and diaries from Gaza."),
             works_page(L), "page-dark", False),
            ("support.html", L.t("ادعم محمد | محمد البسيوني", "Support Mohammad | Mohammad Albasyouny"),
             L.t("كيف تدعم محمد البسيوني: دراسة الموسيقى، واستوديو جديد، وحياة جديدة لعائلته.", "How to support Mohammad Albasyouny: music studies, a new studio, and a new life for his family."),
             support(L), "", False),
            ("contact.html", L.t("تواصل | محمد البسيوني", "Contact | Mohammad Albasyouny"),
             L.t("للمقابلات الصحفية والتعاون الفني والفعاليات مع محمد البسيوني.", "Interviews, artistic collaborations and events with Mohammad Albasyouny."),
             contact(L), "", False),
        ]
        for fn, title, desc, body, cls, pre in pages:
            (L.out / fn).write_text(page(L, fn, title, desc, body, cls, pre), encoding="utf-8")
            print("wrote", (L.out / fn).relative_to(ROOT))

    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    urls = "".join(
        f"<url><loc>{Lang(c).url(fn)}</loc>"
        f'<xhtml:link rel="alternate" hreflang="ar" href="{Lang("ar").url(fn)}"/>'
        f'<xhtml:link rel="alternate" hreflang="en" href="{Lang("en").url(fn)}"/></url>\n'
        for c in ("ar", "en") for fn in PAGE_FILES)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    print("wrote 404.html, sitemap.xml, robots.txt")


if __name__ == "__main__":
    build()
