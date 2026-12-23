"""서비스 소개 (/serviceintroduction) + 고급 칼럼(/article)·문의하기(/Inquiry) 상단 헤더"""
import re
from km_lib import *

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
      <div class="km-card a">{crop('20261111/c01c9741f097b.png')}<span class="km-kw">신논현역 한의원</span></div>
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
cards = ''.join(f'''<a class="c reveal km-sl" href="{href}">{f'<span class="km-tag">{tag}</span>' if tag else ''}
        <div class="ic"><svg viewBox="0 0 24 24">{svg}</svg></div>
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
extra = '<style>\n' + PHONE_CSS + CARD_CSS + '''.sk-cta .vzB .km-ph .scr{position:relative;background:#fff;overflow:hidden}
.sk-hero.km-sv .km-two{position:relative;height:500px}
.sk-hero.km-sv .km-two .km-card{position:absolute;width:250px}
.sk-hero.km-sv .km-two .a{left:8%;top:10px;transform:rotate(-5deg)}
.sk-hero.km-sv .km-two .b{right:8%;top:80px;transform:rotate(5deg)}
.sk-pab .km-sl{position:relative;display:flex;flex-direction:column;text-decoration:none;color:inherit;transition:transform .2s,box-shadow .2s}
.sk-pab .km-sl:hover{transform:translateY(-4px);box-shadow:0 24px 50px -24px rgba(11,22,51,.45)}
.sk-pab .km-sl:focus-visible{outline:3px solid #8eb0ff;outline-offset:3px}
.sk-pab .km-tag{position:absolute;top:22px;right:22px;font-size:12px;font-weight:800;background:#0b1633;color:#fff;border-radius:999px;padding:5px 11px}
.sk-pab .km-go{margin-top:auto;padding-top:22px;font-weight:800;color:#3767E0}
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
