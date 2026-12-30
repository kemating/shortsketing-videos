"""서비스 소개 (/serviceintroduction) + 고급 칼럼(/article)·문의하기(/Inquiry) 상단 헤더"""
import re
from km_lib import *
V1 = '''<div class="mock km-v km-v1" aria-hidden="true">
          <div class="win"><div class="bar"><i></i><i></i><i></i><span>blog.naver.com</span></div>
            <div class="ban"><small>BRAND BLOG</small><b>믿고 찾는 브랜드</b></div>
            <div class="tabs"><span class="on">브랜드 이야기</span><span>고객 후기</span><span>상담 안내</span></div>
            <div class="post"><i></i><div><b></b><b class="s"></b></div></div>
            <div class="post"><i></i><div><b></b><b class="s"></b></div></div></div>
          <div class="fnl"><span>인지</span><span>흥미</span><span>고려</span><span class="on">구매</span></div>
          <div class="chip"><small>평균 매출</small><b>+214%</b></div>
        </div>'''
V3 = '''<div class="mock km-v km-v3" aria-hidden="true">
          <div class="sh s3"></div><div class="sh s2"></div>
          <div class="sh s1"><span class="st">극비</span><small>KEMATING COLUMN · No.07</small><b>월 광고비 300만 원을<br>아끼는 방법</b><i></i><i></i><i class="s"></i><div class="hl"></div></div>
          <div class="chip"><small>월 광고비</small><b>−300만</b></div>
        </div>'''
def V2(): return f'''<div class="mock km-v km-v2"><div class="glow" aria-hidden="true"></div>
          <img class="p3d" src="https://kemating.github.io/shortsketing-videos/img/km_place_phone3d.webp" alt="네이버 플레이스 모바일 검색 화면에서 1위에 노출된 치과" width="965" height="1119" loading="lazy" decoding="async">
          <div class="chip l" aria-hidden="true"><b>1</b><span>플레이스<br>1페이지</span></div>
          <div class="chip r" aria-hidden="true"><small>월 매출</small><b>+5,000만</b></div>
        </div>'''

# ===================== 서비스 소개 =====================
d = Doc(recolor(load('pkg_code.html')))
d.sub('<!-- 숏제이 서브페이지 (자동 생성) -->', '<!-- 케마팅 서비스 소개 페이지 (숏제이 구성 기반, 남색) -->')
d.section('sk-hero', f'''<section class="sk sk-hero km-sv">
  <div class="wrap grid">
    <div class="copy reveal">
      <span class="sk_badge"><i></i>서비스 소개</span>
      <h1>저희가<br><em>가장 잘하는</em><br>두 가지입니다.</h1>
      <p>여러 서비스를 묶어 파는 대신, <b class="hl2">실제 성공 사례가 있는 서비스</b>만 합니다.</p>
      <div class="chips"><span>네이버 플레이스</span><span>브랜드 블로그</span></div>
    </div>
    <div class="km-two" aria-hidden="true">
      <div class="km-card a">{crop('20261111/afbdd93f16595.png')}<span class="km-kw">구로디지털단지역 치과</span></div>
      <div class="km-card b">{crop('20240828/537193b608bf3.png')}<span class="km-kw">노원역 맛집</span></div>
    </div>
  </div>
</section>''')
d.kill_script_after('<section class="sk sk-hero km-sv">')

svc = [
 ('/Nsmartplace', 'BEST', '네이버 플레이스', '플레이스 하나로 월 매출 5,000만 원 상승', ['1~5위 노출 + 월 25일 유지', '어뷰징 없는 순위 작업', '구매 전환 키워드 추출'], '플레이스 서비스 보기',
  '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'),
 ('/brandblog', '', '브랜드 블로그', '퍼널형 블로그로 평균 매출 214% 상승', ['4단계 퍼널 설계', '블로그 디자인 세팅', '매출 키워드 전략'], '브랜드 블로그 보기',
  '<rect x="5" y="3" width="14" height="18" rx="3"/><path d="M9 8h6M9 12h6M9 16h4"/>'),
 ('/article', 'FREE', '고급 칼럼', '월 평균 광고비 약 300만 원을 아끼는 극비 문서', ['네이버 로직', '매출 키워드 찾는 법', '대행사 고르는 법'], '칼럼 읽으러 가기',
  '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>'),
]
VIS = {'/Nsmartplace': V2(), '/brandblog': V1, '/article': V3}
cards = ''.join(f'''<a class="c reveal km-sl" href="{href}">{f'<span class="km-tag">{tag}</span>' if tag else ''}
        {VIS[href]}
        <h3>{h}</h3><p>{p}</p><ul>{''.join(f'<li>{x}</li>' for x in tags)}</ul><span class="km-go">{go} →</span></a>''' for href, tag, h, p, tags, go, svg in svc)
d.section('sk-pab', f'''<section class="sk sk-pab">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Services</span>
      <h2>필요한 서비스를 <em>골라 보세요</em></h2>
      <p>어떤 서비스가 맞을지 모르겠다면, 무료 상담에서 먼저 진단해 드립니다.</p></div>
    <div class="cards">{cards}</div>
  </div>
</section>''')
for cls in ['sk-pin', 'sk-ppt', 'sk-ppr']:
    d.section(cls, '')
for cls in ['sk-pdB', 'sk-pproc']:
    if f'<section class="sk {cls}' in d.t:
        s_ = d.t.index(f'<section class="sk {cls}'); e_ = d.t.index('</section>', s_) + len('</section>'); d.t = d.t[:s_] + d.t[e_:]
d.sub('<a class="sk_btn" href="/consult">', '<a class="sk_btn" href="/Inquiry">', 0)
cta_h2 = re.search(r'<section class="sk sk-cta sec"[^>]*>[\s\S]*?<h2>[\s\S]*?</h2>', d.t).group(0)
d.t = d.t.replace(cta_h2, re.sub(r'<h2>[\s\S]*?</h2>', '<h2>광고하지 마세요.<br><em>브랜드</em>를 만드세요.</h2>', cta_h2))
btn = re.search(r'<div class="btns">[\s\S]*?</div>', d.t[d.t.index('sk-cta'):]).group(0)
d.sub(btn, '<div class="btns"><a class="sk_btn" href="/Inquiry">무료 상담 신청 →</a><a class="sk_btn ghost" href="/31">성공 사례 보기</a></div>')
d.between('<div class="vzB" aria-hidden="true">', '</div></div>\n  </div>\n</section>', f'''<div class="vzB" aria-hidden="true"><div class="stg">
  <div class="ph pc km-ph"><div class="scr">{phone('20240828/72d4a2a00ea4f.png')}</div></div>
  <div class="nt n1"><i>1</i><div>경주 펜션 1위<small>네이버 플레이스</small></div></div>
  <div class="nt n2"><i>↗</i><div>평균 매출 +214%<small>브랜드 블로그</small></div></div>
  <div class="nt n3"><i>✓</i><div>오늘 작업 보고 완료<small>일일 보고</small></div></div>
  <div class="nt n4"><i>✉</i><div>새 상담 문의<small>케마팅</small></div></div>
  <div class="pill"><span class="on">플레이스</span><span>블로그</span><span>칼럼</span></div>
</div></div>''', False)
extra = '<style>\n' + MOBILE_TPL_CSS + PHONE_CSS + CARD_CSS + '''.sk-cta .vzB .km-ph .scr{position:relative;background:#fff;overflow:hidden}
.sk-hero.km-sv .km-two{position:relative;height:500px}
.sk-hero.km-sv .km-two .km-card{position:absolute;width:250px}
.sk-hero.km-sv .km-two .a{left:8%;top:10px;transform:rotate(-5deg)}
.sk-hero.km-sv .km-two .b{right:8%;top:80px;transform:rotate(5deg)}
.sk-pab .km-sl{position:relative;display:flex;flex-direction:column;text-decoration:none;color:inherit;transition:transform .2s,box-shadow .2s}
.sk-pab .km-sl:hover{transform:translateY(-4px);box-shadow:0 24px 50px -24px rgba(11,22,51,.45)}
.sk-pab .km-sl:focus-visible{outline:3px solid #8eb0ff;outline-offset:3px}
.sk-pab .km-tag{position:absolute;z-index:6;top:18px;left:18px;font-size:12px;font-weight:800;background:#0b1633;color:#fff;border-radius:999px;padding:5px 11px}
.sk-pab .km-go{margin-top:auto;padding-top:22px;font-weight:800;color:#3767E0}
/*VIS*//* 서비스 안내 비주얼 (리디자인) */
.sk-pab .km-v{position:relative;overflow:hidden;height:250px;background:radial-gradient(260px 180px at 70% 0%,rgba(92,132,235,.45),transparent 70%),linear-gradient(160deg,#16296a 0%,#0b1633 70%);isolation:isolate}
.sk-pab .km-v::after{content:"";position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'120\' height=\'120\'%3E%3Cfilter id=\'n\'%3E%3CfeTurbulence baseFrequency=\'.9\' numOctaves=\'2\'/%3E%3C/filter%3E%3Crect width=\'120\' height=\'120\' filter=\'url(%23n)\' opacity=\'.06\'/%3E%3C/svg%3E");pointer-events:none;mix-blend-mode:overlay}
.sk-pab .km-v .chip{position:absolute;z-index:5;display:flex;flex-direction:column;gap:1px;padding:9px 13px;border-radius:14px;background:rgba(9,18,44,.86);border:1px solid rgba(160,185,255,.28);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);color:#fff;box-shadow:0 14px 30px -14px rgba(0,0,0,.6)}
.sk-pab .km-v .chip small{font-size:10px;font-weight:600;opacity:.75}
.sk-pab .km-v .chip b{font-size:19px;font-weight:900;letter-spacing:-.03em;line-height:1.1}
/* 블로그 */
.sk-pab .km-v1 .win{position:absolute;left:7%;top:34px;width:70%;height:240px;background:#f5f7fc;border-radius:12px;box-shadow:0 24px 50px -20px rgba(0,0,0,.7);overflow:hidden;transform:rotate(-3deg)}
.sk-pab .km-v1 .bar{display:flex;align-items:center;gap:4px;height:22px;padding:0 9px;background:#e7ebf4}
.sk-pab .km-v1 .bar i{width:6px;height:6px;border-radius:50%;background:#c3cbdc}
.sk-pab .km-v1 .bar span{margin-left:8px;font-size:8.5px;color:#8b94ab;background:#fff;border-radius:5px;padding:1px 8px}
.sk-pab .km-v1 .ban{height:62px;background:linear-gradient(120deg,#2b50bf,#0f1f4f);color:#fff;padding:12px 14px;display:flex;flex-direction:column;gap:2px}
.sk-pab .km-v1 .ban small{font-size:8px;letter-spacing:.14em;opacity:.7}
.sk-pab .km-v1 .ban b{font-size:14px;font-weight:800}
.sk-pab .km-v1 .tabs{display:flex;gap:4px;padding:8px 12px 2px}
.sk-pab .km-v1 .tabs span{font-size:8.5px;font-weight:700;color:#5b6684;background:#e3e8f4;border-radius:999px;padding:3px 7px}
.sk-pab .km-v1 .tabs span.on{background:#0b1633;color:#fff}
.sk-pab .km-v1 .post{display:flex;gap:8px;align-items:center;margin:7px 12px 0;padding:7px;background:#fff;border-radius:8px}
.sk-pab .km-v1 .post i{flex:0 0 26px;height:26px;border-radius:6px;background:linear-gradient(135deg,#c9d6f5,#7f9be4)}
.sk-pab .km-v1 .post div{flex:1;display:flex;flex-direction:column;gap:4px}
.sk-pab .km-v1 .post b{display:block;height:6px;border-radius:3px;background:#dfe4ef}.sk-pab .km-v1 .post b.s{width:55%}
.sk-pab .km-v1 .fnl{position:absolute;z-index:5;left:14px;bottom:14px;display:flex;gap:3px;padding:4px;border-radius:999px;background:rgba(11,22,51,.75);border:1px solid rgba(255,255,255,.15);backdrop-filter:blur(8px)}
.sk-pab .km-v1 .fnl span{font-size:10.5px;font-weight:700;color:#aebbdb;padding:4px 9px;border-radius:999px}
.sk-pab .km-v1 .fnl span.on{background:#fff;color:#0b1633}
.sk-pab .km-v1 .chip{right:12px;top:22px}
/* 플레이스 */
.sk-pab .km-v2{height:290px}
.sk-pab .km-v2 .p3d{position:absolute;z-index:2;left:50%;top:22px;width:320px;height:auto;transform:translateX(-46%);filter:drop-shadow(0 28px 34px rgba(0,0,0,.55))}\n.sk-pab .km-v2 .glow{position:absolute;left:50%;bottom:-60px;width:320px;height:200px;transform:translateX(-50%);background:radial-gradient(closest-side,rgba(98,140,255,.55),transparent);z-index:0}
.sk-pab .km-v2 .ph{position:absolute;z-index:2;left:50%;top:44px;width:168px;height:330px;transform:translateX(-50%);border-radius:26px;background:#0a0f1e;padding:7px;box-shadow:0 30px 60px -20px rgba(0,0,0,.8),inset 0 0 0 1px rgba(255,255,255,.12)}
.sk-pab .km-v2 .ph .scr{position:absolute;inset:7px;border-radius:20px;overflow:hidden;background:#fff}
.sk-pab .km-v2 .ph .km-fill{position:absolute;top:0;bottom:0;left:50%;transform:translateX(-50%);aspect-ratio:966/1360;height:100%;overflow:hidden}
.sk-pab .km-v2 .kw{position:absolute;z-index:3;left:50%;top:72px;transform:translateX(-50%);font-size:9.5px;font-weight:700;color:#fff;background:rgba(10,20,48,.82);border-radius:999px;padding:3px 9px;white-space:nowrap}
.sk-pab .km-v2 .chip.l{left:14px;top:78px;flex-direction:row;align-items:center;gap:8px}
.sk-pab .km-v2 .chip.l b{width:30px;height:30px;border-radius:10px;background:#fff;color:#0b1633;display:grid;place-items:center;font-size:17px}
.sk-pab .km-v2 .chip.l span{font-size:11px;font-weight:700;line-height:1.3}
.sk-pab .km-v2 .chip.r{right:14px;top:150px}
/* 칼럼 */
.sk-pab .km-v3 .sh{position:absolute;left:46%;top:34px;width:56%;height:230px;border-radius:10px;background:#fff;box-shadow:0 20px 40px -18px rgba(0,0,0,.7)}
.sk-pab .km-v3 .s3{transform:translateX(-38%) rotate(9deg);background:#c9d3ec}
.sk-pab .km-v3 .s2{transform:translateX(-46%) rotate(4deg);background:#e4e9f6}
.sk-pab .km-v3 .s1{transform:translateX(-58%) rotate(-4deg);padding:20px 18px;display:flex;flex-direction:column;gap:8px;background:#fffdf8}
.sk-pab .km-v3 .s1 small{font-size:8.5px;font-weight:800;letter-spacing:.08em;color:#8a96b4}
.sk-pab .km-v3 .s1 b{font-size:15px;line-height:1.35;color:#0e1a3c;font-weight:800}
.sk-pab .km-v3 .s1 i{display:block;height:6px;border-radius:3px;background:#e6eaf3}.sk-pab .km-v3 .s1 i.s{width:62%}
.sk-pab .km-v3 .s1 .hl{position:absolute;left:18px;top:78px;width:104px;height:9px;background:rgba(255,214,70,.55);z-index:-1;border-radius:2px}
.sk-pab .km-v3 .st{position:absolute;right:12px;top:14px;font-size:12px;font-weight:900;color:#d23a3a;border:2px solid #d23a3a;border-radius:6px;padding:1px 7px;transform:rotate(10deg);opacity:.9}
.sk-pab .km-v3 .chip{right:12px;bottom:16px}
@media(max-width:640px){.sk-pab .km-v{height:230px}.sk-pab .km-v2{height:260px}.sk-pab .km-v2 .ph{width:150px}}

.sk-pab .km-sl{overflow:hidden}
.sk-pab .km-sl .mock.km-v{margin:-34px -30px 24px;border-radius:24px 24px 0 0}
.sk-pab .km-sl .km-v2{height:250px}
@media(max-width:640px){.sk-pab .km-sl .mock.km-v{margin:-24px -22px 20px}}
@media(prefers-reduced-motion:reduce){.sk-pab .km-sl{transition:none}.sk-pab .km-sl:hover{transform:none}}
@media(max-width:640px){.sk-hero.km-sv .km-two{height:330px;margin-top:20px}.sk-hero.km-sv .km-two .km-card{width:160px}.sk-hero.km-sv .km-two .a{left:2%}.sk-hero.km-sv .km-two .b{right:2%;top:50px}}
</style>
'''
d.sub('<!-- [모바일 보정] PC 영향 없음 -->', extra + '<!-- [모바일 보정] PC 영향 없음 -->')
write('km_service_code.html', d.t, 'preview_km_service.html', '케마팅 서비스 소개 미리보기')

# ===================== 칼럼·문의 상단 헤더 =====================
HEAD_CSS = '''<style>
.kmh{font-family:'Pretendard Variable',Pretendard,-apple-system,sans-serif;background:radial-gradient(120% 140% at 85% 0%,#1f3f9a 0%,#0b1633 55%,#070e22 100%);color:#fff;padding:150px 24px 90px;text-align:center;position:relative;overflow:hidden}
.kmh::after{content:"";position:absolute;inset:auto 0 0;height:1px;background:linear-gradient(90deg,transparent,rgba(142,176,255,.4),transparent)}
.kmh .in{max-width:860px;margin:0 auto}
.kmh .bd{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;color:#b9c8f2;border:1px solid rgba(185,200,242,.3);border-radius:999px;padding:7px 16px}
.kmh .bd i{width:7px;height:7px;border-radius:50%;background:#6f95ff}
.kmh h1{font-size:52px;line-height:1.25;letter-spacing:-.03em;font-weight:800;margin:22px 0 0;word-break:keep-all}
.kmh h1 em{font-style:normal;color:#8eb0ff}
.kmh p{font-size:18px;line-height:1.7;color:#b8c3dd;margin:20px auto 0;max-width:620px;word-break:keep-all}
.kmh .pts{display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin-top:30px}
.kmh .pts span{font-size:14px;font-weight:700;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);border-radius:999px;padding:8px 16px}
@media(max-width:640px){.kmh{padding:110px 20px 60px}.kmh h1{font-size:32px}.kmh p{font-size:15.5px}.kmh .pts span{font-size:13px;padding:7px 12px}}
</style>'''
def header(badge, h1, p, pts):
    return (f'<!-- 케마팅 상단 헤더 (아래 아임웹 게시판·폼은 그대로 사용) -->\n{HEAD_CSS}\n<section class="kmh"><div class="in"><span class="bd"><i></i>{badge}</span>'
            f'<h1>{h1}</h1><p>{p}</p><div class="pts">{"".join(f"<span>{x}</span>" for x in pts)}</div></div></section>')
BOARD = '<div style="max-width:1100px;margin:0 auto;padding:60px 24px;font:15px/1.7 sans-serif;color:#8a93ab;text-align:center;border:2px dashed #dfe4ef;border-radius:16px;margin-top:40px;margin-bottom:40px">↓ 이 자리에 지금 아임웹 {0}이 그대로 나옵니다 (미리보기 자리 표시)</div>'
write('km_article_code.html', header('고급 칼럼', '광고비를 아끼는<br><em>극비 문서</em>를 공개합니다', '월 평균 광고비 약 300만 원을 세이브하는 네이버 마케팅의 진짜 정보, 대행사에서는 잘 알려 주지 않는 이야기를 담았습니다.', ['네이버 로직', '매출 키워드', '플레이스 · 블로그 노하우']),
      'preview_km_article.html', '케마팅 고급 칼럼 미리보기', BOARD.format('칼럼 게시판'))
write('km_inquiry_code.html', header('무료 상담', '다음 성공 사례의<br><em>주인공</em>은 여러분입니다', '지금 마케팅이 왜 매출로 이어지지 않는지, 무료 상담에서 먼저 진단해 드립니다. 남겨 주시면 빠르게 연락드리겠습니다.', ['상담 무료', '무리한 계약 권유 없음', '경쟁도 진단']),
      'preview_km_inquiry.html', '케마팅 문의하기 미리보기', BOARD.format('문의 폼'))
