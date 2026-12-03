"""Builds the static pages of Mohammad Albasyouny's site next to this file."""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent
YT = "https://www.youtube.com/@MALBASYOUNY"
FB = "https://www.facebook.com/ALBASYOUNYM"
EMAIL = "waelsrs@hotmail.com"
DONATE = "https://www.gofundme.com/f/support-the-young-palestinian-singer-from-Gaza"

PLAY = '<svg aria-hidden="true" width="14" height="16" viewBox="0 0 14 16"><path d="M1 1.5v13l12-6.5z" fill="currentColor"/></svg>'
ICON_YT = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path fill="currentColor" d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .6 12a31 31 0 0 0 .4 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-4.8 31 31 0 0 0-.4-4.8ZM9.7 15.1V8.9l5.8 3.1-5.8 3.1Z"/></svg>'
ICON_FB = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path fill="currentColor" d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21h3.1Z"/></svg>'
CLOSE = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 18 18"><path d="M2 2l14 14M16 2L2 16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'

NAV = [("index.html", "الرئيسية"), ("about.html", "قصتي"), ("works.html", "أعمالي"), ("contact.html", "تواصل")]

# Real videos from the YouTube channel (id, title, category)
WORKS = [
    ("CVwDsbOeKno", "صمود — Sumud", "homeland"),
    ("04SxpAon_rk", "علم اليمن يرفرف في سماء غزة", "nations"),
    ("uFkPhUFpXhg", "رسالة لليمن الحبيب", "nations"),
    ("XZURilQoD7A", "Ireland's Call", "world"),
    ("gzq7WMqZiDc", "جباليا.. أصمدي", "homeland"),
    ("bvWDpSEGDt4", "علم الجزائر يرفرف في سماء غزة", "nations"),
    ("p8JBPt8sw8M", "علم سلطنة عمان يرفرف في سماء غزة", "nations"),
    ("L1uNAbseTtg", "Shosholoza", "world"),
    ("e6ZRNXVrtzw", "كل ذكرياتي", "homeland"),
    ("dAPa-AEI0z8", "اليمن.. من جديد", "nations"),
    ("wEZ4g2xC6Ak", "Pakistan & Afghanistan", "world"),
    ("bBbKYY7op60", "سامحوني أصدقائي", "homeland"),
    ("JYf0v8ZSWKM", "هل غرقت خيمتنا؟", "diary"),
    ("igAeY0v1eA4", "بسبب المجاعة تعلّمنا الزراعة", "diary"),
    ("27XGbll17NQ", "البسباس اليمني في غزة", "diary"),
    ("7mmJ8jzsDzQ", "ياقمري — الحلقة 24: زيارة واستقبال سرايدي", "qamari"),
    ("wcA-QgQj-iU", "ياقمري — الحلقة 22: ولاية عنابة", "qamari"),
    ("zuO30sVUBHI", "ياقمري — الحلقة 21: زاوية الهامل بالمسيلة", "qamari"),
]
SELECTED = [WORKS[i] for i in (1, 3, 4, 2, 7, 5, 0, 8, 6)]
CATS = {"homeland": "أغاني الوطن", "nations": "رسائل للشعوب", "world": "بلغات العالم", "diary": "يوميات غزة", "qamari": "برنامج ياقمري"}


def esc(s):
    return html.escape(s, quote=True)


def video_button(vid, title, extra_class=""):
    return f'''<button class="video {extra_class}" type="button" data-video="{vid}" data-title="{esc(title)}" aria-label="شغّل: {esc(title)}">
        <img src="https://i.ytimg.com/vi/{vid}/maxresdefault.jpg" data-fallback="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" width="1280" height="720">
        <span class="fallback-title" aria-hidden="true">{esc(title)}</span>
        <span class="play">{PLAY}</span>
      </button>'''


def work_item(vid, title, cat, hidden=False, delay=None):
    attrs = ' aria-hidden="true"' if hidden else ''
    if delay is not None:
        attrs += f' style="--d:{delay}ms"'
    cls = "work reveal" if delay is not None else "work"
    btn = video_button(vid, title)
    if hidden:
        btn = btn.replace('<button ', '<button tabindex="-1" ', 1)
    return f'''<article class="{cls}" data-cat="{cat}"{attrs}>
      {btn}
      <div><h3>{esc(title)}</h3><span class="tag">{CATS[cat]}</span></div>
    </article>'''


def wave(n=24, cls="wave"):
    import math
    bars = []
    for i in range(n):
        h = 30 + int(70 * abs(math.sin(i * 1.7) * math.cos(i * .45)))
        bars.append(f'<i style="--h:{h}%;--i:{i}"></i>')
    return f'<div class="{cls}" aria-hidden="true">{"".join(bars)}</div>'


def big_wave(n=100):
    """A wave of sound bars across the whole banner; the bars near the title are brighter."""
    import math
    mid = (n - 1) / 2
    bars = []
    for i in range(n):
        h = 40 + int(190 * abs(math.sin(i * 0.37) * math.cos(i * 0.11)))
        dist = abs(i - mid)
        a = .9 if dist < 13 else (.5 if dist < 20 else .2)
        bars.append(f'<i style="--h:{h}px;--a:{a};--d:{int(dist * 45)}"></i>')
    return f'<div class="ph-bars" aria-hidden="true">{"".join(bars)}</div>'


def page(filename, title, description, body, active, body_class=""):
    links = "\n".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a></li>' for href, label in NAV)
    return f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="assets/img/og.jpg">
<meta property="og:type" content="website">
<meta name="theme-color" content="#F6F1E9">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Reem+Kufi:wght@500;700&family=Readex+Pro:wght@300;400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v=12">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Person","name":"محمد وائل البسيوني","alternateName":"Mohammad Albasyouny","jobTitle":"مغني","homeLocation":{{"@type":"Place","name":"غزة، فلسطين"}},"sameAs":["{YT}","{FB}"]}}</script>
</head>
<body{f' class="{body_class}"' if body_class else ""}>
<a class="skip" href="#main">انتقل للمحتوى</a>
<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="index.html">البسيوني</a>
    <nav aria-label="القائمة الرئيسية"><ul class="nav-links" id="menu">
{links}
    </ul></nav>
    <div class="nav-actions">
      <a class="btn btn-support" href="support.html"{" aria-current=\"page\"" if active == "support.html" else ""}>ادعم محمد</a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu" aria-label="فتح القائمة"><span></span></button>
    </div>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer is-dark">
  <div class="footer-ornament">
    <span class="footer-band" aria-hidden="true"></span>
    <a class="footer-name" href="index.html"><b>محمد البسيوني</b><span>صوتٌ من غزة</span></a>
    <span class="footer-band" aria-hidden="true"></span>
  </div>
  <div class="wrap footer-body">
    <nav aria-label="روابط التذييل"><ul class="footer-links">
      <li><a href="index.html">الرئيسية</a></li><li><a href="about.html">قصتي</a></li><li><a href="works.html">أعمالي</a></li><li><a href="contact.html">تواصل</a></li>
    </ul></nav>
    <div class="footer-actions">
      <ul class="social-links">
        <li><a href="{YT}" target="_blank" rel="noopener" aria-label="قناة يوتيوب">{ICON_YT}</a></li>
        <li><a href="{FB}" target="_blank" rel="noopener" aria-label="صفحة فيسبوك">{ICON_FB}</a></li>
      </ul>
      <a class="btn btn-support" href="{DONATE}" target="_blank" rel="noopener">تبرّع عبر GoFundMe</a>
    </div>
  </div>
  <p class="copyright">© <span data-year>2026</span> محمد وائل البسيوني</p>
</footer>
<div class="mobile-support"><span>ادعم محمد</span><a class="btn btn-support" href="{DONATE}" target="_blank" rel="noopener">تبرّع الآن</a></div>
<div class="modal" aria-hidden="true" role="dialog" aria-modal="true" aria-label="مشغّل الفيديو">
  <div class="modal-backdrop"></div>
  <div class="modal-dialog">
    <button class="modal-close" type="button" aria-label="إغلاق الفيديو">{CLOSE}</button>
    <div class="modal-frame"></div>
    <p class="modal-title"></p>
  </div>
</div>
<div class="toast" role="status" aria-live="polite"></div>
<script src="assets/js/main.js?v=12"></script>
</body>
</html>
'''


# ---------------- Home ----------------
home = f'''
<section class="hero is-dark" aria-labelledby="hero-name">
  <div class="hero-media">
    <picture>
      <source media="(max-width: 860px)" srcset="assets/img/hero-mobile.webp">
      <img src="assets/img/hero-desktop.webp" alt="محمد البسيوني مبتسماً" width="1742" height="980" fetchpriority="high">
    </picture>
  </div>
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <span class="hero-role">مغني فلسطيني من غزة</span>
      <h1 class="hero-name" id="hero-name"><span class="line"><span>محمد</span></span><span class="line"><span>البسيوني</span></span></h1>
      <p class="hero-tagline">صوتٌ من غزة</p>
      {wave(22)}
      <p class="hero-text">بغنّي للأرض والناس والأمل، ولكل شعب وقف مع غزة.</p>
      <div class="hero-actions">
        <button class="btn btn-primary" type="button" data-video="CVwDsbOeKno" data-title="صمود — Sumud, for peace and freedom">{PLAY}اسمع آخر أغنية</button>
        <a class="btn btn-ghost" href="{YT}" target="_blank" rel="noopener">شاهد القناة على يوتيوب</a>
      </div>
      <div class="hero-stats">
        <div class="stat"><strong data-count="107" data-prefix="+" data-suffix=" ألف">+107 ألف</strong><span>مشترك على يوتيوب</span></div>
        <div class="stat"><strong data-count="90">90</strong><span>عمل منشور</span></div>
        <div class="stat"><strong data-count="563" data-prefix="+" data-suffix=" ألف">+563 ألف</strong><span>مشاهدة لـ«علم اليمن»</span></div>
      </div>
    </div>
  </div>
  <button class="now-playing" type="button" data-video="CVwDsbOeKno" data-title="صمود — Sumud, for peace and freedom">
    <span class="disc">{PLAY}</span>
    <span><small>أحدث عمل</small><b dir="ltr">Sumud — for peace and freedom</b></span>
  </button>
</section>

<section class="section">
  <div class="wrap intro">
    <blockquote class="quote reveal">«١٧ عاماً من الحروب والحصار منذ ولادتي… لن تُثنينا عن إيماننا وطموحنا.»</blockquote>
    <div class="intro-copy reveal">
      <h2>مين أنا</h2>
      <p>أنا محمد البسيوني، من غزة. بدأت على يوتيوب ببرنامج سفر اسمه «ياقمري» صوّرته بالجزائر. لما بلشت الحرب صرت أوثّق حياتنا بالنزوح، وأغنّي لكل شعب وقف معنا، وأشتغل مع عيلتي بمبادرات للناس حوالينا.</p>
      <a class="link-more" href="about.html">اقرأ قصتي كاملة</a>
    </div>
  </div>
</section>

<section class="section is-dark">
  <div class="wrap featured">
    <div class="reveal-img">{video_button("CVwDsbOeKno", "صمود — Sumud, for peace and freedom")}</div>
    <div class="featured-copy reveal">
      <h2>أحدث أعمالي: صمود</h2>
      <p>أغنية لأسطول الصمود العالمي، رسالة سلام وحرية من غزة للعالم.</p>
      <div><button class="btn btn-primary" type="button" data-video="CVwDsbOeKno" data-title="صمود — Sumud, for peace and freedom">{PLAY}شغّل الأغنية</button></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <h2>أعمال مختارة</h2>
      <a class="link-more" href="works.html">كل الأعمال</a>
    </div>
    <div class="marquee reveal" aria-label="أعمال مختارة">
      <div class="marquee-track">
        {"".join(work_item(*w) for w in SELECTED)}
        {"".join(work_item(*w, hidden=True) for w in SELECTED)}
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="support-band reveal">
      <div class="support-band-copy">
        <h2>ادعم محمد</h2>
        <p>بيته والاستوديو تبعه تدمّروا بالحرب. تبرّعك بيساعده يكمّل دراسة الموسيقى ويبني استوديو جديد يعيل منه عيلته.</p>
      </div>
      <div class="support-band-actions">
        <a class="btn btn-support" href="{DONATE}" target="_blank" rel="noopener">تبرّع الآن</a>
        <small>التبرع آمن عبر GoFundMe</small>
      </div>
    </div>
  </div>
</section>
'''

# ---------------- About ----------------
about = f'''
<section class="page-hero is-dark">
  <div class="wrap">
    <h1 class="page-title"><span class="line"><span>قصتي</span></span></h1>
    {wave(18)}
    <p class="page-lead">من برنامج سفر بالجزائر، لصوت بيحكي عن غزة للعالم.</p>
  </div>
</section>
<section class="section">
  <div class="wrap story">
    <div class="story-photo reveal-img"><img src="assets/img/mohammad-albasyouny.jpg" alt="محمد البسيوني" width="858" height="980" loading="lazy"></div>
    <div class="story-copy">
      <p class="reveal">أنا محمد وائل البسيوني، مغني فلسطيني من غزة. من صغري بحب الغنا والكاميرا، وبلّشت أنشر على يوتيوب مع عيلتي.</p>
      <p class="reveal">كتبت مرة: «١٧ عاماً من الحروب المتقطّعة والحصار منذ ولادتي… لن تُثنينا عن إيماننا، طموحنا». وهاد اللي بحاول أعمله بكل أغنية.</p>
      <div class="timeline"><span class="line-fill" aria-hidden="true"></span><ol>
        <li class="reveal"><time>قبل الحرب</time><h3>برنامج «ياقمري»</h3><p>برنامج سفر قدّمته على القناة، زرت فيه ولايات جزائرية متل عنابة والمسيلة، وتعرّفت على ناسها وتراثها. وصل لأكثر من ٢٤ حلقة.</p></li>
        <li class="reveal"><time>أكتوبر ٢٠٢٣</time><h3>الحرب والنزوح</h3><p>تغيّر كل إشي. انقطعت عن النشر فترة، وبعدها رجعت أوثّق حياتنا بالخيمة: من غرق الخيمة بالشتا، للزراعة اللي تعلّمناها بسبب المجاعة.</p></li>
        <li class="reveal"><time>٢٠٢٤</time><h3>رسائل للشعوب</h3><p>غنّيت لليمن والجزائر وعُمان وباكستان وأفغانستان، شكراً لكل شعب وقف معنا. أغنية «علم اليمن يرفرف في سماء غزة» وصلت لأكثر من نص مليون مشاهدة.</p></li>
        <li class="reveal"><time>٢٠٢٥</time><h3>١٠٠ ألف مشترك</h3><p>وصلت القناة لـ١٠٠ ألف مشترك، وغنّيت بلغات وتراث شعوب ثانية، متل Ireland's Call وShosholoza، و«صمود» لأسطول الصمود العالمي.</p></li>
        <li class="reveal"><time>اليوم</time><h3>بكمّل</h3><p>بكمّل الغنا والتوثيق، ومع عيلتي بنشتغل بمبادرات سقيا المي وتوزيع الأكل للعائلات النازحة.</p></li>
      </ol></div>
      <div class="hero-actions" style="margin-top:3rem">
        <a class="btn btn-primary" href="works.html">شاهد أعمالي</a>
        <a class="btn btn-ghost" href="support.html">ادعمني</a>
      </div>
    </div>
  </div>
</section>
'''

# ---------------- Works ----------------
filters = '<button class="filter" type="button" data-filter="all" aria-pressed="true">الكل</button>' + "".join(
    f'<button class="filter" type="button" data-filter="{k}" aria-pressed="false">{v}</button>' for k, v in CATS.items())
works_page = f'''
<section class="page-hero is-dark ph-vinyl">
  <div class="ph-object" aria-hidden="true">
    <div class="vinyl"><div class="vinyl-label"><b>البسيوني</b><span>صوتٌ من غزة</span></div></div>
    <div class="sleeve"><img src="assets/img/hero-mobile.webp" alt="" width="858" height="980"><span>الألبوم الكامل</span></div>
  </div>
  <div class="wrap ph-copy">
    <span class="crumb page-lead"><a href="index.html">الرئيسية</a> / أعمالي</span>
    <h1 class="page-title"><span class="line"><span>أعمالي</span></span></h1>
    <p class="page-lead">أغاني ورسائل ويوميات من غزة، كلها هون. اضغط على أي عمل ليشتغل.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="filters tabs reveal" role="group" aria-label="تصفية الأعمال">{filters}</div>
    <p class="sr-only filter-status" role="status" aria-live="polite"></p>
    <div class="works">
      {"".join(work_item(*w, delay=(i % 3) * 110) for i, w in enumerate(WORKS))}
    </div>
    <div class="works-more"><a class="btn btn-ghost" href="{YT}/videos" target="_blank" rel="noopener">كل الـ90 عمل على يوتيوب</a></div>
  </div>
</section>
'''

# ---------------- Support ----------------
ICON_MIC = '<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'
ICON_DROP = '<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11Z"/></svg>'
ICON_CAP = '<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>'
ICON_HOME = '<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M3 11 12 4l9 7M5 10v10h14V10"/></svg>'
support = f'''
<section class="page-hero is-dark">
  <div class="wrap">
    <h1 class="page-title"><span class="line"><span>ادعم محمد</span></span></h1>
    {wave(18)}
    <p class="page-lead">الحرب دمّرت بيت محمد والاستوديو اللي كان يسجّل فيه. تبرّعك بيساعده يبني حياة جديدة هو وعيلته، ويكمّل طريقه بالموسيقى.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><h2>وين بيروح دعمك</h2></div>
    <div class="ways">
      <div class="way reveal">{ICON_CAP}<h3>دراسة الموسيقى</h3><p>يكمّل محمد دراسته الموسيقية برا، ويطوّر صوته وموهبته.</p></div>
      <div class="way reveal">{ICON_MIC}<h3>استوديو جديد</h3><p>بدل الاستوديو اللي تدمّر، مكان يسجّل فيه أغانيه ويشتغل منه.</p></div>
      <div class="way reveal">{ICON_HOME}<h3>حياة جديدة للعيلة</h3><p>دخل ثابت لمحمد وعيلته بعد ما خسروا بيتهم.</p></div>
    </div>
    <div class="support-band donate-box reveal">
      <div class="support-band-copy">
        <h2>الحملة الرسمية</h2>
        <p>«Gaza — Help Mohamad &amp; his Family to build a new life». الحملة باسم محمد البسيوني نفسه على GoFundMe.</p>
      </div>
      <div class="support-band-actions">
        <a class="btn btn-support" href="{DONATE}" target="_blank" rel="noopener">تبرّع الآن</a>
        <small>التبرع آمن عبر GoFundMe</small>
      </div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><h2>مبادراته على الأرض</h2><p>حتى بعز الحرب، محمد وعيلته ما وقّفوا يساعدوا الناس حواليهم.</p></div>
    <div class="proof">
      {"".join(f'<article class="work">{video_button(v, t)}<div><h3>{esc(t)}</h3><span class="tag">مبادرة</span></div></article>' for v, t in [("vtItf9l6WPs", "مبادرة البسيوني الخيرية"), ("0o773geRZkA", "مشروع سُقيا الماء"), ("0VXBQVonhCU", "توزيع سلة غذائية بتبرع يمني")])}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><h2>خلّي صوته يوصل</h2><p>مشاركة وحدة ممكن توصّل أغنيته لناس جديدة.</p></div>
    <div class="free-ways">
      <a href="{YT}?sub_confirmation=1" target="_blank" rel="noopener">{ICON_YT}<span><b>اشترك بالقناة</b><small>يوتيوب · Albasyouny TV</small></span></a>
      <a href="{FB}" target="_blank" rel="noopener">{ICON_FB}<span><b>تابع الصفحة</b><small>فيسبوك</small></span></a>
      <a href="https://www.youtube.com/watch?v=CVwDsbOeKno" target="_blank" rel="noopener">{PLAY}<span><b>شارك آخر أغنية</b><small>صمود — Sumud</small></span></a>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><h2>أسئلة شائعة</h2></div>
    <div class="faq">
      <details><summary>مين بيستلم التبرعات؟</summary><p class="answer">الحملة على GoFundMe باسم محمد البسيوني نفسه، والتبرعات بتروح له ولعيلته مباشرة.</p></details>
      <details><summary>على شو بتنصرف التبرعات؟</summary><p class="answer">على دراسة محمد للموسيقى برا، واستوديو جديد بدل اللي تدمّر، ومصدر دخل للعيلة.</p></details>
      <details><summary>كيف بعرف إنه المساعدات وصلت؟</summary><p class="answer">بننشر صور وفيديوهات من كل توزيع على قناة يوتيوب وصفحة فيسبوك، متل الفيديوهات اللي فوق.</p></details>
    </div>
  </div>
</section>
'''

# ---------------- Contact / press ----------------
contact = f'''
<section class="page-hero is-dark ph-wave">
  {big_wave()}
  <div class="wrap ph-copy">
    <span class="crumb page-lead"><a href="index.html">الرئيسية</a> / تواصل</span>
    <h1 class="page-title"><span class="line"><span>تواصل</span></span></h1>
    <p class="page-lead">للمقابلات الصحفية، والتعاون الفني، والفعاليات. الرسائل بتوصل لعائلة محمد مباشرة.</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact">
    <form class="form" action="mailto:{EMAIL}" method="post" enctype="text/plain">
      <div class="field reveal" style="--d:0ms"><label for="f-name">الاسم</label><input id="f-name" name="الاسم" autocomplete="name" required></div>
      <div class="field reveal" style="--d:90ms"><label for="f-email">الإيميل</label><input id="f-email" name="الإيميل" type="email" autocomplete="email" dir="ltr" required><span class="hint">بنرد عليك على هاد الإيميل.</span></div>
      <div class="field reveal" style="--d:180ms"><label for="f-type">نوع الطلب</label>
        <select id="f-type" name="نوع الطلب"><option>مقابلة صحفية</option><option>تعاون فني</option><option>فعالية أو حفلة</option><option>دعم وتبرع</option><option>إشي ثاني</option></select></div>
      <div class="field reveal" style="--d:270ms"><label for="f-msg">الرسالة</label><textarea id="f-msg" name="الرسالة" required></textarea></div>
      <div class="reveal" style="--d:360ms"><button class="btn btn-primary" type="submit">ابعت الرسالة</button></div>
    </form>
    <div class="press">
      <div class="press-card reveal" style="--d:150ms">
        <h3>نبذة جاهزة للإعلام</h3>
        <p id="bio-ar">محمد وائل البسيوني مغني فلسطيني من غزة. بدأ على يوتيوب ببرنامج السفر «ياقمري» الذي صوّره في الجزائر، ومع الحرب صار صوته يوثّق حياة النزوح ويوجّه رسائل شكر لشعوب العالم التي وقفت مع غزة. لقناته Albasyouny TV أكثر من ١٠٠ ألف مشترك، ومن أشهر أعماله «علم اليمن يرفرف في سماء غزة» و«Ireland's Call» و«صمود».</p>
        <button class="btn btn-ghost copy-btn" type="button" data-copy="bio-ar">انسخ النبذة بالعربي</button>
        <p id="bio-en" class="bio-en" lang="en">Mohammad Wael Albasyouny is a Palestinian singer from Gaza. He started on YouTube with “Ya Qamari,” a travel show filmed in Algeria. Since the war began, his songs and videos have documented life in displacement and thanked the peoples who stood with Gaza. His channel, Albasyouny TV, has over 100,000 subscribers; his best-known works include “The Flag of Yemen Over Gaza,” “Ireland's Call” and “Sumud.”</p>
        <button class="btn btn-ghost copy-btn" type="button" data-copy="bio-en">Copy English bio</button>
      </div>
      <div class="socials reveal" style="--d:300ms">
        <a class="btn btn-ghost" href="{YT}" target="_blank" rel="noopener">{ICON_YT}يوتيوب</a>
        <a class="btn btn-ghost" href="{FB}" target="_blank" rel="noopener">{ICON_FB}فيسبوك</a>
      </div>
    </div>
  </div>
</section>
'''

PAGES = [
    ("index.html", "محمد البسيوني | مغني فلسطيني من غزة", "الموقع الرسمي لمحمد وائل البسيوني، مغني فلسطيني من غزة. أغاني ورسائل ويوميات، وطرق لدعم مبادراته.", home),
    ("about.html", "قصتي | محمد البسيوني", "قصة محمد وائل البسيوني، من برنامج «ياقمري» بالجزائر لأغاني الصمود من غزة.", about),
    ("works.html", "أعمالي | محمد البسيوني", "أغاني محمد البسيوني ورسائله للشعوب ويومياته من غزة.", works_page),
    ("support.html", "ادعم محمد | محمد البسيوني", "طرق دعم محمد البسيوني ومبادراته الخيرية في غزة.", support),
    ("contact.html", "تواصل | محمد البسيوني", "للمقابلات الصحفية والتعاون الفني والفعاليات مع محمد البسيوني.", contact),
]
DARK_PAGES = {"works.html"}
for fn, title, desc, body in PAGES:
    (OUT / fn).write_text(page(fn, title, desc, body, fn, "page-dark" if fn in DARK_PAGES else ""), encoding="utf-8")
    print("wrote", fn)
