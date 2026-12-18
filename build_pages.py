import json
import os
from datetime import date
from html import escape

TODAY = date.today().isoformat()

with open("data.json", "r", encoding="utf-8") as f:
    DATA = json.load(f)

SITE_NAME = DATA["site_name"]
SITE_URL = DATA["site_url"].rstrip("/")
CATEGORIES = DATA["categories"]
DONGS = DATA["dongs"]

# 출장마사지 카테고리 및 4개 업체 데이터 추출
OUTCALL_CAT = next((c for c in CATEGORIES if c["slug"] == "outcall-massage"), None)
OUTCALL_VENDORS = OUTCALL_CAT.get("vendors", []) if OUTCALL_CAT else []

for folder in ("category", "dong", "posts"):
    os.makedirs(folder, exist_ok=True)


def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def build_css():
    css = """
:root {
  --bg: #faf8f6;
  --surface: #ffffff;
  --surface-alt: #f3eee9;
  --text: #1f1b18;
  --muted: #6b6158;
  --line: #e6ddd4;
  --accent: #b86f5b;
  --accent-dark: #965543;
  --accent-soft: #f5e6e0;
  --radius: 16px;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Pretendard", "Noto Sans KR", sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.65;
}
a { color: inherit; text-decoration: none; }
.container { width: min(1120px, 92%); margin: 0 auto; }
.site-header {
  position: sticky; top: 0; z-index: 20;
  background: rgba(250, 248, 246, 0.94);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--line);
}
.header-inner {
  display: flex; align-items: center; justify-content: space-between;
  height: 64px; gap: 16px;
}
.brand { display: inline-flex; align-items: center; gap: 8px; font-weight: 800; font-size: 1.12rem; }
.brand-dot { width: 10px; height: 10px; border-radius: 50%; background: var(--accent); }
.nav { display: flex; gap: 16px; font-size: 0.92rem; color: var(--muted); }
.nav a:hover { color: var(--text); }
.hero {
  padding: 46px 0 38px;
  background: linear-gradient(180deg, #f5ede6 0%, var(--bg) 100%);
  border-bottom: 1px solid var(--line);
}
.eyebrow { margin: 0 0 8px; font-size: 0.78rem; font-weight: 700; letter-spacing: 0.1em; color: var(--accent-dark); }
.hero h1 { margin: 0 0 12px; font-size: clamp(1.6rem, 3.6vw, 2.35rem); line-height: 1.3; letter-spacing: -0.02em; }
.hero h1 span { color: var(--accent-dark); }
.hero p { margin: 0; max-width: 680px; color: var(--muted); }
.breadcrumb { display: flex; flex-wrap: wrap; gap: 6px; font-size: 0.86rem; color: var(--muted); margin-bottom: 10px; }
.section { padding: 40px 0; }
.section-alt { background: var(--surface-alt); border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
h2 { margin: 0 0 16px; font-size: 1.32rem; letter-spacing: -0.02em; }
.pill-grid { display: flex; flex-wrap: wrap; gap: 10px; }
.pill {
  display: inline-block; padding: 9px 15px; border-radius: 999px;
  background: var(--surface); border: 1px solid var(--line);
  font-size: 0.92rem; font-weight: 600; transition: all 0.15s ease;
}
.pill:hover { border-color: var(--accent); background: var(--accent-soft); color: var(--accent-dark); }
.grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
.card {
  display: flex; flex-direction: column; gap: 8px;
  padding: 20px; background: var(--surface);
  border: 1px solid var(--line); border-radius: var(--radius);
  transition: border-color 0.15s ease;
}
.card:hover { border-color: var(--accent); }
.card h3 { margin: 0; font-size: 1.05rem; line-height: 1.4; }
.card p { margin: 0; font-size: 0.92rem; color: var(--muted); }
.badges { display: flex; flex-wrap: wrap; gap: 6px; }
.badge { font-size: 0.76rem; font-weight: 700; padding: 3px 9px; border-radius: 999px; }
.badge.area { background: var(--accent-soft); color: var(--accent-dark); }
.badge.cat { background: #f1eeea; color: var(--muted); }

/* Vendor cards (출장마사지 전용) */
.vendor-card {
  display: flex; flex-direction: column; gap: 10px;
  padding: 22px; background: var(--surface);
  border: 1px solid var(--line); border-radius: var(--radius);
}
.vendor-card h3 { margin: 0; font-size: 1.15rem; }
.vendor-phone {
  font-size: 1.12rem; font-weight: 800; color: var(--accent-dark);
  letter-spacing: 0.02em; margin: 2px 0;
}
.vendor-meta { margin: 0; font-size: 0.88rem; color: var(--muted); }
.vendor-actions { display: flex; gap: 8px; margin-top: 6px; }
.btn {
  flex: 1; text-align: center; padding: 10px 12px; border-radius: 10px;
  font-size: 0.9rem; font-weight: 700; border: 1px solid var(--line);
}
.btn-call { background: var(--accent); border-color: var(--accent); color: #fff; }
.btn-call:hover { background: var(--accent-dark); }
.btn-sms { background: var(--surface-alt); color: var(--text); }
.btn-sms:hover { border-color: var(--accent); }

.article-box {
  background: var(--surface); border: 1px solid var(--line);
  border-radius: var(--radius); padding: 28px;
}
.article-box h2 { margin-top: 24px; font-size: 1.18rem; }
.article-box h2:first-child { margin-top: 0; }
.article-box ul { margin: 8px 0 16px; padding-left: 20px; color: var(--muted); }
.note-box {
  margin-top: 18px; padding: 14px 16px; border-radius: 12px;
  background: var(--surface-alt); font-size: 0.9rem; color: var(--muted);
}
.site-footer { padding: 28px 0 38px; border-top: 1px solid var(--line); background: var(--surface); font-size: 0.9rem; color: var(--muted); }
@media (max-width: 900px) { .grid-3 { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 640px) {
  .nav { display: none; }
  .grid-3, .grid-2 { grid-template-columns: 1fr; }
  .article-box { padding: 20px; }
}
""".strip()
    write_file("styles.css", css)


def render_vendors_section(vendors, heading="마포구 출장마사지 안내 업체", area_label=None):
    if not vendors:
        return ""
    cards = []
    for v in vendors:
        tel_href = v["phone"].replace("-", "")
        area_text = f"서울 마포구 {area_label} 및 인근 전 지역 방문 가능" if area_label else v["area"]
        cards.append(
            f'<article class="vendor-card">'
            f'<div class="badges"><span class="badge area">출장마사지</span><span class="badge cat">방문 홈케어</span></div>'
            f'<h3>{escape(v["name"])}</h3>'
            f'<p class="vendor-phone">{escape(v["phone"])}</p>'
            f'<p class="vendor-meta">{escape(area_text)}</p>'
            f'<p class="vendor-meta">{escape(v["note"])}</p>'
            f'<div class="vendor-actions">'
            f'<a class="btn btn-call" href="tel:{tel_href}">전화 문의</a>'
            f'<a class="btn btn-sms" href="sms:{tel_href}">문자 문의</a>'
            f'</div>'
            f'</article>'
        )
    cards_html = "\n".join(cards)
    shuffle_js = """
    <script>
      (function () {
        const list = document.getElementById("vendorList");
        if (!list) return;
        const items = Array.from(list.children);
        for (let i = items.length - 1; i > 0; i--) {
          const j = Math.floor(Math.random() * (i + 1));
          list.appendChild(items[j]);
          items.splice(j, 1);
        }
      })();
    </script>
    """
    return f"""
    <section class="section">
      <div class="container">
        <h2>{escape(heading)}</h2>
        <div id="vendorList" class="grid-2">
          {cards_html}
        </div>
      </div>
    </section>
    {shuffle_js}
    """


def layout(title, description, canonical_path, body_html, depth=0, json_ld=None):
    prefix = "../" * depth
    canonical = f"{SITE_URL}{canonical_path}"
    ld_script = ""
    if json_ld:
        ld_script = f'<script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>'

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}" />
  <meta name="robots" content="index,follow" />
  <link rel="canonical" href="{canonical}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{escape(SITE_NAME)}" />
  <meta property="og:title" content="{escape(title)}" />
  <meta property="og:description" content="{escape(description)}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:locale" content="ko_KR" />
  {ld_script}
  <link rel="stylesheet" href="{prefix}styles.css" />
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <a href="{prefix}index.html" class="brand"><span class="brand-dot"></span><span>{escape(SITE_NAME)}</span></a>
      <nav class="nav" aria-label="주요 메뉴">
        <a href="{prefix}index.html#categories">카테고리</a>
        <a href="{prefix}index.html#dongs">동별 정보</a>
        <a href="{prefix}index.html#posts">정보글</a>
      </nav>
    </div>
  </header>
  <main>{body_html}</main>
  <footer class="site-footer">
    <div class="container">
      <strong>{escape(SITE_NAME)}</strong> · 서울 마포구 뷰티·케어 정보채널 · {SITE_URL.replace("https://", "")}<br />
      <small>© 2026 {escape(SITE_NAME)}. 안내된 소요 시간·체크리스트는 초기 샘플 기준 추정치입니다.</small>
    </div>
  </footer>
</body>
</html>"""


def generate_posts():
    posts = []
    for i, cat in enumerate(CATEGORIES):
        dong1 = DONGS[i % len(DONGS)]
        dong2 = DONGS[(i + 2) % len(DONGS)]
        for dong in (dong1, dong2):
            slug = f"{dong['slug']}-{cat['slug']}-guide"
            posts.append({
                "slug": slug,
                "title": f"{dong['name']} {cat['name']} 이용 전 체크리스트 및 선택 팁",
                "summary": f"서울 마포구 {dong['name']}에서 {cat['name']} 정보를 찾을 때 확인해야 할 운영 기준, 소요 시간, 예약 체크포인트를 정리했습니다.",
                "cat": cat,
                "dong": dong,
            })
    return posts


def main():
    build_css()
    posts = generate_posts()
    sitemap_urls = ["/"]

    # 1. 메인 페이지 (index.html)
    cat_cards = "\n".join(
        f'<a class="card" href="category/{c["slug"]}.html">'
        f'<div class="badges"><span class="badge cat">채널</span></div>'
        f'<h3>{escape(c["name"])}</h3><p>{escape(c["desc"])}</p></a>'
        for c in CATEGORIES
    )
    dong_pills = "\n".join(
        f'<a class="pill" href="dong/{d["slug"]}.html">{escape(d["name"])}</a>'
        for d in DONGS
    )
    outcall_dong_pills = "\n".join(
        f'<a class="pill" href="dong/{d["slug"]}-outcall-massage.html">{escape(d["name"])} 출장마사지</a>'
        for d in DONGS
    )
    post_cards = "\n".join(
        f'<a class="card" href="posts/{p["slug"]}.html">'
        f'<div class="badges"><span class="badge area">{escape(p["dong"]["name"])}</span>'
        f'<span class="badge cat">{escape(p["cat"]["name"])}</span></div>'
        f'<h3>{escape(p["title"])}</h3><p>{escape(p["summary"])}</p></a>'
        for p in posts
    )
    home_body = f"""
    <section class="hero">
      <div class="container">
        <p class="eyebrow">SEOUL MAPO BEAUTY INFO CHANNEL</p>
        <h1>서울 마포구 뷰티·케어 정보채널 <span>{escape(SITE_NAME)}</span></h1>
        <p>스킨케어·에스테틱·바디케어·헤어·두피·네일·속눈썹·왁싱·브로우·출장마사지 정보와 서교동·연남동·합정동·망원동·공덕동·도화동·상암동 동별 가이드를 한곳에서 확인하세요.</p>
      </div>
    </section>
    <section id="dongs" class="section">
      <div class="container">
        <h2>마포구 동별 뷰티정보</h2>
        <div class="pill-grid">{dong_pills}</div>
      </div>
    </section>
    <section id="categories" class="section section-alt">
      <div class="container">
        <h2>하위 카테고리 채널</h2>
        <div class="grid-3">{cat_cards}</div>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <h2>동별 출장마사지 바로가기</h2>
        <div class="pill-grid">{outcall_dong_pills}</div>
      </div>
    </section>
    <section id="posts" class="section section-alt">
      <div class="container">
        <h2>최신 뷰티 정보글</h2>
        <div class="grid-3">{post_cards}</div>
      </div>
    </section>
    """
    home_ld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": SITE_NAME,
        "url": f"{SITE_URL}/",
        "inLanguage": "ko-KR",
    }
    write_file(
        "index.html",
        layout(
            f"{SITE_NAME} | 서울 마포구 뷰티·케어 정보채널",
            "서울 마포구 7개 동과 7개 뷰티·케어 카테고리 정보글을 정리한 마포글로우입니다.",
            "/",
            home_body,
            depth=0,
            json_ld=home_ld,
        ),
    )

    # 2. 하위 카테고리 페이지 (/category/{slug}.html)
    for cat in CATEGORIES:
        rel_posts = [p for p in posts if p["cat"]["slug"] == cat["slug"]]
        rel_html = "\n".join(
            f'<a class="card" href="../posts/{p["slug"]}.html">'
            f'<div class="badges"><span class="badge area">{escape(p["dong"]["name"])}</span></div>'
            f'<h3>{escape(p["title"])}</h3><p>{escape(p["summary"])}</p></a>'
            for p in rel_posts
        )
        if cat["slug"] == "outcall-massage":
            dong_links = "\n".join(
                f'<a class="pill" href="../dong/{d["slug"]}-outcall-massage.html">{escape(d["name"])} 출장마사지</a>'
                for d in DONGS
            )
        else:
            dong_links = "\n".join(
                f'<a class="pill" href="../dong/{d["slug"]}.html">{escape(d["name"])} {escape(cat["name"])}</a>'
                for d in DONGS
            )
        vendors_html = render_vendors_section(
            cat.get("vendors", []),
            heading=f"마포구 {cat['name']} 안내 업체",
        )
        body = f"""
        <section class="hero">
          <div class="container">
            <div class="breadcrumb"><a href="../index.html">홈</a> &gt; <span>{escape(cat["name"])}</span></div>
            <h1>마포구 <span>{escape(cat["name"])}</span> 정보채널</h1>
            <p>{escape(cat["desc"])}</p>
          </div>
        </section>
        {vendors_html}
        <section class="section">
          <div class="container">
            <h2>동별 {escape(cat["name"])} 바로가기</h2>
            <div class="pill-grid">{dong_links}</div>
          </div>
        </section>
        <section class="section section-alt">
          <div class="container">
            <h2>{escape(cat["name"])} 관련 정보글</h2>
            <div class="grid-2">{rel_html}</div>
          </div>
        </section>
        """
        path = f"/category/{cat['slug']}.html"
        sitemap_urls.append(path)
        write_file(
            f"category/{cat['slug']}.html",
            layout(
                f"마포구 {cat['name']} 정보 | {SITE_NAME}",
                f"서울 마포구 {cat['name']} 정보글과 동별 가이드를 확인하세요.",
                path,
                body,
                depth=1,
            ),
        )

    # 3. 동별 페이지 (/dong/{slug}.html) + 동별 출장마사지 전용 페이지 (/dong/{slug}-outcall-massage.html)
    for dong in DONGS:
        rel_posts = [p for p in posts if p["dong"]["slug"] == dong["slug"]]
        rel_html = "\n".join(
            f'<a class="card" href="../posts/{p["slug"]}.html">'
            f'<div class="badges"><span class="badge cat">{escape(p["cat"]["name"])}</span></div>'
            f'<h3>{escape(p["title"])}</h3><p>{escape(p["summary"])}</p></a>'
            for p in rel_posts
        )
        cat_links = "\n".join(
            (
                f'<a class="pill" href="{dong["slug"]}-outcall-massage.html">{escape(dong["name"])} 출장마사지</a>'
                if c["slug"] == "outcall-massage"
                else f'<a class="pill" href="../category/{c["slug"]}.html">{escape(c["name"])}</a>'
            )
            for c in CATEGORIES
        )
        dong_vendors_html = render_vendors_section(
            OUTCALL_VENDORS,
            heading=f"{dong['name']} 출장마사지 안내 업체",
            area_label=dong["name"],
        )
        body = f"""
        <section class="hero">
          <div class="container">
            <div class="breadcrumb"><a href="../index.html">홈</a> &gt; <span>{escape(dong["name"])}</span></div>
            <h1><span>{escape(dong["name"])}</span> 뷰티·케어 정보</h1>
            <p>{escape(dong["desc"])}</p>
          </div>
        </section>
        <section class="section">
          <div class="container">
            <h2>{escape(dong["name"])}에서 찾는 카테고리</h2>
            <div class="pill-grid">{cat_links}</div>
          </div>
        </section>
        {dong_vendors_html}
        <section class="section section-alt">
          <div class="container">
            <h2>{escape(dong["name"])} 추천 정보글</h2>
            <div class="grid-2">{rel_html}</div>
          </div>
        </section>
        """
        path = f"/dong/{dong['slug']}.html"
        sitemap_urls.append(path)
        write_file(
            f"dong/{dong['slug']}.html",
            layout(
                f"{dong['name']} 뷰티정보·출장마사지 | {SITE_NAME}",
                f"서울 마포구 {dong['name']}의 스킨케어, 에스테틱, 바디케어, 헤어, 네일, 왁싱, 출장마사지 정보 및 업체 안내.",
                path,
                body,
                depth=1,
            ),
        )

        # 신규: 동별 출장마사지 전용 페이지
        other_dong_links = "\n".join(
            f'<a class="pill" href="{od["slug"]}-outcall-massage.html">{escape(od["name"])} 출장마사지</a>'
            for od in DONGS
            if od["slug"] != dong["slug"]
        )
        outcall_body = f"""
        <section class="hero">
          <div class="container">
            <div class="breadcrumb">
              <a href="../index.html">홈</a> &gt;
              <a href="../category/outcall-massage.html">출장마사지</a> &gt;
              <span>{escape(dong["name"])} 출장마사지</span>
            </div>
            <h1><span>{escape(dong["name"])} 출장마사지</span> 안내</h1>
            <p>서울 마포구 {escape(dong["name"])} 전 지역 방문 홈케어·출장 바디테라피 업체 연락처와 이용 전 확인 사항을 정리했습니다.</p>
          </div>
        </section>
        {dong_vendors_html}
        <section class="section section-alt">
          <div class="container">
            <h2>{escape(dong["name"])} 출장마사지 이용 전 체크리스트</h2>
            <article class="article-box">
              <ul>
                <li>희망 시간대 및 {escape(dong["name"])} 방문 가능 여부를 전화·문자로 사전 확인하세요.</li>
                <li>기본 관리 프로그램과 추가 옵션, 예상 소요 시간(샘플 추정치: 약 60~90분)을 예약 전 안내받으세요.</li>
                <li>더 많은 정보는 <a href="{dong['slug']}.html"><strong>{escape(dong["name"])} 전체 뷰티정보</strong></a> 또는 <a href="../category/outcall-massage.html"><strong>마포구 출장마사지 채널</strong></a>에서 확인할 수 있습니다.</li>
              </ul>
            </article>
          </div>
        </section>
        <section class="section">
          <div class="container">
            <h2>마포구 다른 동 출장마사지 보기</h2>
            <div class="pill-grid">{other_dong_links}</div>
          </div>
        </section>
        """
        outcall_path = f"/dong/{dong['slug']}-outcall-massage.html"
        sitemap_urls.append(outcall_path)
        write_file(
            f"dong/{dong['slug']}-outcall-massage.html",
            layout(
                f"{dong['name']} 출장마사지 | {SITE_NAME}",
                f"서울 마포구 {dong['name']} 출장마사지·방문 홈케어 4개 업체 연락처 및 예약 전 확인 사항 안내.",
                outcall_path,
                outcall_body,
                depth=1,
            ),
        )

    # 4. 정보글 상세 페이지 (/posts/{slug}.html)
    for p in posts:
        d, c = p["dong"], p["cat"]
        vendors_html = render_vendors_section(
            c.get("vendors", []),
            heading=f"{d['name']} {c['name']} 안내 업체",
            area_label=d["name"],
        )
        body = f"""
        <section class="hero">
          <div class="container">
            <div class="breadcrumb">
              <a href="../index.html">홈</a> &gt;
              <a href="../dong/{d['slug']}.html">{escape(d['name'])}</a> &gt;
              <a href="../category/{c['slug']}.html">{escape(c['name'])}</a>
            </div>
            <h1>{escape(p["title"])}</h1>
            <p>{escape(p["summary"])}</p>
          </div>
        </section>
        <section class="section">
          <div class="container">
            <article class="article-box">
              <h2>1. {escape(d["name"])} {escape(c["name"])} 특징</h2>
              <p>{escape(d["desc"])} 환경적 특성을 고려해 예약 가능 시간, 접근성(역세권/주차), 1:1 상담 여부를 먼저 확인하는 것이 좋습니다.</p>
              <h2>2. 예약 전 확인 체크리스트</h2>
              <ul>
                <li>기본 포함 프로그램과 추가 옵션 비용 구분 여부</li>
                <li>예상 소요 시간(샘플 추정치: 약 50~90분 내외) 및 당일 예약 가능 여부</li>
                <li>피부·두피 민감도나 컨디션에 따른 사전 안내 사항</li>
              </ul>
              <h2>3. 자주 묻는 질문</h2>
              <p><strong>Q. 초보 이용자도 상담 후 선택할 수 있나요?</strong><br />대부분의 {escape(c["name"])} 채널은 방문 또는 문의 시 현재 컨디션에 맞춰 기본 코스를 안내해 줍니다.</p>
              <div class="note-box">
                관련 페이지 더 보기:
                <a href="../dong/{d['slug']}.html"><strong>{escape(d["name"])} 전체 정보</strong></a> ·
                <a href="../category/{c['slug']}.html"><strong>{escape(c["name"])} 채널</strong></a>
              </div>
            </article>
          </div>
        </section>
        {vendors_html}
        """
        path = f"/posts/{p['slug']}.html"
        sitemap_urls.append(path)
        write_file(
            f"posts/{p['slug']}.html",
            layout(
                f"{p['title']} | {SITE_NAME}",
                p["summary"],
                path,
                body,
                depth=1,
            ),
        )

    # 5. sitemap.xml / robots.txt / netlify.toml
    url_tags = "\n".join(
        f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{TODAY}</lastmod><priority>{'1.0' if u == '/' else '0.8'}</priority></url>"
        for u in sitemap_urls
    )
    write_file(
        "sitemap.xml",
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{url_tags}\n</urlset>\n',
    )
    write_file(
        "robots.txt",
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n",
    )
    write_file(
        "netlify.toml",
        '[build]\n  publish = "."\n\n[[headers]]\n  for = "/*"\n  [headers.values]\n    X-Content-Type-Options = "nosniff"\n    X-Frame-Options = "SAMEORIGIN"\n    Referrer-Policy = "strict-origin-when-cross-origin"\n',
    )

    print(f"생성 완료: 총 {len(sitemap_urls)}개 페이지 (동별 출장마사지 {len(DONGS)}개 포함)")


if __name__ == "__main__":
    main()