import json
import os
import shutil
from datetime import date
from html import escape

TODAY = date.today().isoformat()

with open("data.json", "r", encoding="utf-8") as f:
    DATA = json.load(f)

SITE_NAME = DATA["site_name"]
SITE_URL = DATA["site_url"].rstrip("/")
NAVER_VERIFICATION = DATA.get("naver_verification", "").strip()
CATEGORIES = DATA["categories"]
DONGS = DATA["dongs"]
CAT_MAP = {c["slug"]: c for c in CATEGORIES}

if os.path.exists("posts"):
    shutil.rmtree("posts")
os.makedirs("category", exist_ok=True)
os.makedirs("dong", exist_ok=True)
for fname in os.listdir("dong"):
    if fname.endswith("-outcall-massage.html"):
        os.remove(os.path.join("dong", fname))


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
  line-height: 1.7;
}
a { color: inherit; text-decoration: none; }
.container { width: min(1100px, 92%); margin: 0 auto; }
.site-header {
  position: sticky; top: 0; z-index: 20;
  background: rgba(250, 248, 246, 0.94);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--line);
}
.header-inner { display: flex; align-items: center; justify-content: space-between; height: 64px; gap: 16px; }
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
.hero h1 { margin: 0 0 12px; font-size: clamp(1.6rem, 3.6vw, 2.3rem); line-height: 1.3; letter-spacing: -0.02em; }
.hero h1 span { color: var(--accent-dark); }
.hero p { margin: 0; max-width: 700px; color: var(--muted); }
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
.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; align-items: start; }
.card {
  display: flex; flex-direction: column; gap: 8px;
  padding: 20px; background: var(--surface);
  border: 1px solid var(--line); border-radius: var(--radius);
  transition: border-color 0.15s ease;
}
.card:hover { border-color: var(--accent); }
.card h3 { margin: 0; font-size: 1.05rem; }
.card p { margin: 0; font-size: 0.92rem; color: var(--muted); }
.badges { display: flex; flex-wrap: wrap; gap: 6px; }
.badge { font-size: 0.76rem; font-weight: 700; padding: 3px 9px; border-radius: 999px; }
.badge.area { background: var(--accent-soft); color: var(--accent-dark); }
.badge.cat { background: #f1eeea; color: var(--muted); }
.badge.hours { background: #e8f1eb; color: #2d5a3f; }
.vendor-card {
  display: flex; flex-direction: column; gap: 10px;
  padding: 22px; background: var(--surface);
  border: 1px solid var(--line); border-radius: var(--radius);
}
.vendor-card h3 { margin: 0; font-size: 1.18rem; }
.vendor-phone-row { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
.vendor-phone { font-size: 1.14rem; font-weight: 800; color: var(--accent-dark); letter-spacing: 0.02em; margin: 0; user-select: all; }
.btn-copy {
  padding: 6px 12px; border-radius: 8px; border: 1px solid var(--line);
  background: var(--surface-alt); color: var(--text); font-size: 0.82rem; font-weight: 700; cursor: pointer;
}
.btn-copy:hover { border-color: var(--accent); }
.vendor-meta { margin: 0; font-size: 0.88rem; color: var(--muted); }
.course-list { display: flex; flex-direction: column; gap: 10px; margin-top: 6px; padding-top: 12px; border-top: 1px dashed var(--line); }
.course-block h4 { margin: 0 0 4px; font-size: 0.94rem; color: var(--text); }
.price-table { width: 100%; border-collapse: collapse; font-size: 0.88rem; }
.price-table td { padding: 4px 0; border-bottom: 1px solid #f2ece6; color: var(--muted); }
.price-table td:last-child { text-align: right; font-weight: 700; color: var(--text); white-space: nowrap; }
.article-box {
  background: var(--surface); border: 1px solid var(--line);
  border-radius: var(--radius); padding: 28px;
}
.article-box h3 { margin: 0 0 8px; font-size: 1.08rem; }
.article-box p { margin: 0 0 14px; color: var(--muted); }
.article-box ul { margin: 0 0 16px; padding-left: 20px; color: var(--muted); }
.faq-list { display: flex; flex-direction: column; gap: 10px; }
.faq-item { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 14px 18px; }
.faq-item summary { cursor: pointer; font-weight: 700; list-style: none; }
.faq-item summary::-webkit-details-marker { display: none; }
.faq-item p { margin: 8px 0 0; color: var(--muted); font-size: 0.94rem; }
.note-box {
  margin-top: 14px; padding: 14px 16px; border-radius: 12px;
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


def make_graph_ld(breadcrumbs=None, faq_items=None):
    graph = [
        {"@type": "WebSite", "@id": f"{SITE_URL}/#website", "url": f"{SITE_URL}/", "name": SITE_NAME, "inLanguage": "ko-KR"},
        {"@type": "Organization", "@id": f"{SITE_URL}/#organization", "name": SITE_NAME, "url": f"{SITE_URL}/"},
    ]
    if breadcrumbs:
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": name, "item": f"{SITE_URL}{path}"}
                for i, (name, path) in enumerate(breadcrumbs)
            ],
        })
    if faq_items:
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faq_items
            ],
        })
    return {"@context": "https://schema.org", "@graph": graph}


def render_faq_html(faq_items):
    return "\n".join(
        f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{escape(q)}</summary><p>{escape(a)}</p></details>'
        for i, (q, a) in enumerate(faq_items)
    )


def render_courses(courses):
    if not courses:
        return ""
    blocks = []
    for c in courses:
        rows = "".join(
            f"<tr><td>{escape(dur)}</td><td>{escape(price)}</td></tr>"
            for dur, price in c["items"]
        )
        blocks.append(
            f'<div class="course-block">'
            f'<h4>{escape(c["title"])}</h4>'
            f'<table class="price-table"><tbody>{rows}</tbody></table>'
            f'</div>'
        )
    return f'<div class="course-list">{"".join(blocks)}</div>'


def render_vendors_section(vendors):
    if not vendors:
        return ""
    cards = []
    for v in vendors:
        cards.append(
            f'<article class="vendor-card">'
            f'<div class="badges">'
            f'<span class="badge area">마포구 전 지역</span>'
            f'<span class="badge hours">{escape(v.get("hours", "24시간 운영"))}</span>'
            f'</div>'
            f'<h3>{escape(v["name"])}</h3>'
            f'<div class="vendor-phone-row">'
            f'<p class="vendor-phone">{escape(v["phone"])}</p>'
            f'<button type="button" class="btn-copy" data-phone="{escape(v["phone"])}">번호 복사</button>'
            f'</div>'
            f'<p class="vendor-meta">{escape(v["area"])} · {escape(v["note"])}</p>'
            f'{render_courses(v.get("courses", []))}'
            f'</article>'
        )
    js = """
    <script>
      (function () {
        const list = document.getElementById("vendorList");
        if (list) {
          const items = Array.from(list.children);
          for (let i = items.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            list.appendChild(items[j]);
            items.splice(j, 1);
          }
        }
        document.querySelectorAll(".btn-copy").forEach((btn) => {
          btn.addEventListener("click", () => {
            const phone = btn.dataset.phone;
            if (navigator.clipboard) {
              navigator.clipboard.writeText(phone).then(() => {
                const orig = btn.textContent;
                btn.textContent = "복사됨";
                setTimeout(() => (btn.textContent = orig), 1200);
              });
            }
          });
        });
      })();
    </script>
    """
    return f"""
    <section class="section">
      <div class="container">
        <h2>마포구 출장마사지 통합 안내 및 코스표</h2>
        <p class="vendor-meta" style="margin-bottom:14px;">4개 업체 모두 24시간 운영하며, 중복 노출 방지를 위해 연락처와 코스·가격표는 이 페이지에서만 통합 제공합니다. (갱신일: {TODAY})</p>
        <div id="vendorList" class="grid-2">{"".join(cards)}</div>
      </div>
    </section>
    {js}
    """


def layout(title, description, canonical_path, body_html, depth=0, json_ld=None):
    prefix = "../" * depth
    canonical = f"{SITE_URL}{canonical_path}"
    ld_script = f'<script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>' if json_ld else ""
    naver_meta = (
        f'<meta name="naver-site-verification" content="{escape(NAVER_VERIFICATION)}" />'
        if NAVER_VERIFICATION
        else ""
    )
    favicon = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='14' fill='%23b86f5b'/%3E%3C/svg%3E"

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}" />
  <meta name="robots" content="index,follow" />
  <link rel="canonical" href="{canonical}" />
  <link rel="icon" type="image/svg+xml" href="{favicon}" />
  {naver_meta}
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
        <a href="{prefix}index.html#dongs">동별 정보</a>
        <a href="{prefix}index.html#categories">카테고리</a>
        <a href="{prefix}category/outcall-massage.html">출장마사지 안내</a>
      </nav>
    </div>
  </header>
  <main>{body_html}</main>
  <footer class="site-footer">
    <div class="container">
      <strong>{escape(SITE_NAME)}</strong> · 서울 마포구 뷰티·케어 정보채널 · {SITE_URL.replace("https://", "")}<br />
      <small>© 2026 {escape(SITE_NAME)}. 최종 업데이트: {TODAY} · 가격·운영 조건은 변동될 수 있으니 이용 전 업체에 직접 확인해 주세요.</small>
    </div>
  </footer>
</body>
</html>"""

def build_llms_txt():
    lines = [
        f"# {SITE_NAME}",
        "",
        f"> 서울 마포구(서교동·연남동·합정동·망원동·공덕동·도화동·상암동) 뷰티·케어 정보채널입니다.",
        f"- 공식 URL: {SITE_URL}/",
        f"- 사이트맵: {SITE_URL}/sitemap.xml",
        f"- 최종 업데이트: {TODAY}",
        "",
        "## 하위 카테고리 채널",
    ]
    for c in CATEGORIES:
        lines.append(f"- [{c['name']}]({SITE_URL}/category/{c['slug']}.html): {c['desc']}")

    lines.append("")
    lines.append("## 마포구 7개 동별 상권·주차 가이드")
    for d in DONGS:
        lines.append(f"- [{d['name']}]({SITE_URL}/dong/{d['slug']}.html): {d['station']} · {d['profile']}")

    outcall = CAT_MAP.get("outcall-massage")
    if outcall and outcall.get("vendors"):
        lines.append("")
        lines.append("## 출장마사지 통합 안내 (24시간 운영)")
        lines.append(f"- 상세 페이지: {SITE_URL}/category/outcall-massage.html")
        for v in outcall["vendors"]:
            lines.append("")
            lines.append(f"### {v['name']}")
            lines.append(f"- 연락처: {v['phone']}")
            lines.append(f"- 운영시간: {v.get('hours', '24시간 운영')}")
            lines.append(f"- 지역: {v['area']}")
            for course in v.get("courses", []):
                price_str = ", ".join(f"{dur} {price}" for dur, price in course["items"])
                lines.append(f"- {course['title']}: {price_str}")

    write_file("llms.txt", "\n".join(lines) + "\n")

def main():
    build_css()
    sitemap_urls = ["/"]

    # 1. 메인 페이지
    cat_cards = "\n".join(
        f'<a class="card" href="category/{c["slug"]}.html">'
        f'<div class="badges"><span class="badge cat">카테고리</span></div>'
        f'<h3>{escape(c["name"])}</h3><p>{escape(c["desc"])}</p></a>'
        for c in CATEGORIES
    )
    dong_cards = "\n".join(
        f'<a class="card" href="dong/{d["slug"]}.html">'
        f'<div class="badges"><span class="badge area">{escape(d["station"])}</span></div>'
        f'<h3>{escape(d["name"])} 뷰티정보</h3><p>{escape(d["profile"])}</p></a>'
        for d in DONGS
    )
    home_faq = [
        ("마포글로우는 어떤 정보를 제공하나요?", "서울 마포구 7개 동(서교·연남·합정·망원·공덕·도화·상암)의 상권·주차 특징과 7개 뷰티·케어 카테고리별 체크리스트를 제공합니다."),
        ("출장마사지 안내 번호와 코스 가격은 어디에서 확인하나요?", "중복 콘텐츠 방지를 위해 모든 마포구 24시간 출장마사지 안내 번호와 코스·가격표는 '출장마사지' 카테고리 페이지 한곳에 통합 정리되어 있습니다."),
    ]
    home_body = f"""
    <section class="hero">
      <div class="container">
        <p class="eyebrow">SEOUL MAPO BEAUTY INFO CHANNEL</p>
        <h1>서울 마포구 뷰티·케어 정보채널 <span>{escape(SITE_NAME)}</span></h1>
        <p>스킨케어부터 에스테틱·바디케어·헤어·두피·네일·속눈썹·왁싱·브로우·출장마사지까지, 마포구 7개 생활권별 이용 팁과 체크리스트를 중복 없이 깔끔하게 정리했습니다.</p>
      </div>
    </section>
    <section id="categories" class="section">
      <div class="container"><h2>분야별 뷰티·케어 채널</h2><div class="grid-3">{cat_cards}</div></div>
    </section>
    <section id="dongs" class="section section-alt">
      <div class="container"><h2>마포구 7개 동별 상권·이용 가이드</h2><div class="grid-2">{dong_cards}</div></div>
    </section>
    <section class="section">
      <div class="container"><h2>자주 묻는 질문</h2><div class="faq-list">{render_faq_html(home_faq)}</div></div>
    </section>
    """
    write_file(
        "index.html",
        layout(
            f"{SITE_NAME} | 서울 마포구 뷰티·케어 정보채널",
            "서울 마포구 7개 동 상권·주차 가이드와 7개 뷰티·케어 카테고리별 체크리스트 및 출장마사지 코스 정보를 제공하는 마포글로우입니다.",
            "/",
            home_body,
            depth=0,
            json_ld=make_graph_ld(breadcrumbs=[("홈", "/")], faq_items=home_faq),
        ),
    )

    # 2. 카테고리 페이지 (7개)
    for cat in CATEGORIES:
        dong_links = "\n".join(
            f'<a class="pill" href="../dong/{d["slug"]}.html">{escape(d["name"])}</a>'
            for d in DONGS
        )
        checks_html = "".join(f"<li>{escape(x)}</li>" for x in cat.get("checks", []))
        faqs = cat.get("faqs", [])
        vendors_html = render_vendors_section(cat.get("vendors", [])) if cat["slug"] == "outcall-massage" else ""
        body = f"""
        <section class="hero">
          <div class="container">
            <div class="breadcrumb"><a href="../index.html">홈</a> &gt; <span>{escape(cat["name"])}</span></div>
            <h1>마포구 <span>{escape(cat["name"])}</span> 가이드</h1>
            <p>{escape(cat["desc"])}</p>
          </div>
        </section>
        {vendors_html}
        <section class="section">
          <div class="container">
            <h2>{escape(cat["guide_title"])}</h2>
            <article class="article-box">
              <p>{escape(cat["guide_body"])}</p>
              <h3>예약 전 핵심 체크리스트</h3>
              <ul>{checks_html}</ul>
            </article>
          </div>
        </section>
        <section class="section section-alt">
          <div class="container"><h2>자주 묻는 질문</h2><div class="faq-list">{render_faq_html(faqs)}</div></div>
        </section>
        <section class="section">
          <div class="container"><h2>마포구 동별 상권·주차 정보 보기</h2><div class="pill-grid">{dong_links}</div></div>
        </section>
        """
        path = f"/category/{cat['slug']}.html"
        sitemap_urls.append(path)
        write_file(
            f"category/{cat['slug']}.html",
            layout(
                f"마포구 {cat['name']} {'24시간 코스·가격 안내' if cat['slug'] == 'outcall-massage' else '이용 가이드'} | {SITE_NAME}",
                f"서울 마포구 {cat['name']} {'24시간 운영 4개 업체 코스·가격표 및 연락처' if cat['slug'] == 'outcall-massage' else '선택 기준, 예약 체크리스트 및 자주 묻는 질문'}.",
                path,
                body,
                depth=1,
                json_ld=make_graph_ld(breadcrumbs=[("홈", "/"), (cat["name"], path)], faq_items=faqs),
            ),
        )

    # 3. 동별 페이지 (7개)
    for dong in DONGS:
        rec_cards = "\n".join(
            f'<a class="card" href="../category/{slug}.html">'
            f'<div class="badges"><span class="badge area">{escape(dong["name"])} 추천</span></div>'
            f'<h3>{escape(CAT_MAP[slug]["name"])}</h3>'
            f'<p>{escape(CAT_MAP[slug]["desc"])}</p></a>'
            for slug in dong.get("recommend", [])
            if slug in CAT_MAP
        )
        other_dongs = "\n".join(
            f'<a class="pill" href="{od["slug"]}.html">{escape(od["name"])}</a>'
            for od in DONGS
            if od["slug"] != dong["slug"]
        )
        dong_faqs = [(dong["faq_q"], dong["faq_a"])]
        body = f"""
        <section class="hero">
          <div class="container">
            <div class="breadcrumb"><a href="../index.html">홈</a> &gt; <span>{escape(dong["name"])}</span></div>
            <h1><span>{escape(dong["name"])}</span> 뷰티·케어 상권 가이드</h1>
            <p>{escape(dong["profile"])}</p>
          </div>
        </section>
        <section class="section">
          <div class="container">
            <h2>{escape(dong["name"])} 교통·주차 및 이용 특징</h2>
            <article class="article-box">
              <ul>
                <li><strong>주요 생활권:</strong> {escape(dong["station"])}</li>
                <li><strong>주차·이동 팁:</strong> {escape(dong["parking"])}</li>
              </ul>
              <div class="note-box">
                {escape(dong["name"])} 24시간 방문 홈케어(출장마사지) 코스·가격표 및 안내 번호는
                <a href="../category/outcall-massage.html"><strong>마포구 출장마사지 통합 안내 페이지</strong></a>에서 확인하실 수 있습니다.
              </div>
            </article>
          </div>
        </section>
        <section class="section section-alt">
          <div class="container"><h2>{escape(dong["name"])} 주요 수요 카테고리</h2><div class="grid-3">{rec_cards}</div></div>
        </section>
        <section class="section">
          <div class="container"><h2>자주 묻는 질문</h2><div class="faq-list">{render_faq_html(dong_faqs)}</div></div>
        </section>
        <section class="section section-alt">
          <div class="container"><h2>마포구 다른 동 보기</h2><div class="pill-grid">{other_dongs}</div></div>
        </section>
        """
        path = f"/dong/{dong['slug']}.html"
        sitemap_urls.append(path)
        write_file(
            f"dong/{dong['slug']}.html",
            layout(
                f"{dong['name']} 뷰티정보·상권·주차 팁 | {SITE_NAME}",
                f"서울 마포구 {dong['name']}({dong['station']}) 상권 특징, 주차 팁 및 추천 뷰티 카테고리 안내.",
                path,
                body,
                depth=1,
                json_ld=make_graph_ld(breadcrumbs=[("홈", "/"), (dong["name"], path)], faq_items=dong_faqs),
            ),
        )

    # 4. sitemap.xml / robots.txt / netlify.toml
    url_tags = "\n".join(
        f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>{'weekly' if u == '/' else 'monthly'}</changefreq><priority>{'1.0' if u == '/' else '0.8'}</priority></url>"
        for u in sitemap_urls
    )
    write_file(
        "sitemap.xml",
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{url_tags}\n</urlset>\n',
    )
    write_file("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    write_file(
        "netlify.toml",
        '[build]\n  publish = "."\n\n[[headers]]\n  for = "/*"\n  [headers.values]\n    X-Content-Type-Options = "nosniff"\n    X-Frame-Options = "SAMEORIGIN"\n    Referrer-Policy = "strict-origin-when-cross-origin"\n',
    )
    print(f"생성 완료: 총 {len(sitemap_urls)}개 페이지 (네이버 인증코드 + 4개 업체 24시간·코스표 반영)")


if __name__ == "__main__":
    main()