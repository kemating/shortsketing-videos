"""브랜드 블로그 페이지 (/brandblog) — 숏제이 서브페이지 구성 기반"""
import re
from km_lib import *

d = Doc(recolor(load('pkg_code.html')))
d.sub('<!-- 숏제이 서브페이지 (자동 생성) -->', '<!-- 케마팅 브랜드 블로그 페이지 (숏제이 구성 기반, 남색) -->')

# 휴대폰 속 블로그 화면 (CSS로 그린 목업)
BLOG_MOCK = '''<div class="km-bl">
  <div class="bn"><small>BRAND BLOG</small><b>우리 동네<br>믿고 찾는 브랜드</b></div>
  <div class="ct"><span class="on">브랜드 이야기</span><span>시술 안내</span><span>고객 후기</span></div>
  <div class="ps"><i></i><div><b>처음 오신 분들이 가장 많이 묻는 질문</b><small>조회 1,284 · 공감 96</small></div></div>
  <div class="ps"><i></i><div><b>저희가 이 방식을 고집하는 이유</b><small>조회 942 · 공감 71</small></div></div>
  <div class="ps"><i></i><div><b>상담 예약 전 꼭 확인하세요</b><small>조회 2,031 · 공감 133</small></div></div>
</div>'''

# ---------- 히어로 ----------
d.section('sk-hero', f'''<section class="sk sk-hero">
  <div class="wrap grid">
    <div class="copy reveal">
      <span class="sk_badge"><i></i>퍼널형 브랜드 블로그</span>
      <h1>이제 광고하지 마세요.<br><em>브랜드를</em><br>만드세요.</h1>
      <p>케마팅은 퍼널형 브랜드 블로그로 <b class="hl2">평균 214%의 매출</b>을 올렸습니다.</p>
      <div class="chips"><span>4단계 퍼널 설계</span><span>블로그 디자인 세팅</span><span>매출 키워드 전략</span><span>일일 보고</span></div>
    </div>
    <div class="vzA km-vz" aria-hidden="true"><div class="stg">
  <div class="ph"><div class="scr km-scr">{BLOG_MOCK}</div></div>
  <div class="gl k1"><div class="hd"><span class="lb">퍼널 설계</span><small>4단계</small></div><div class="frs"><div class="fr"><i></i><small>유입</small></div><div class="fr"><i></i><small>신뢰</small></div><div class="fr"><i></i><small>구매</small></div></div></div>
  <div class="gl k4"><div class="hd"><span class="lb">오늘의 작업 보고</span><small>매일</small></div><div class="up"><div><span class="ic"><svg viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="3"/><path d="M9 8h6M9 12h6"/></svg></span><span>원고 보고서<span class="br"></span></span><span class="ok">전달</span></div><div><span class="ic"><svg viewBox="0 0 24 24"><path d="M4 18l5-6 4 3 7-9"/></svg></span><span>키워드 노출<span class="br"></span></span><span class="ok">확인</span></div></div></div>
  <div class="gl k5"><div class="hd"><span class="lb">브랜드 블로그 이후</span><small>평균</small></div><div class="big km-big">+214%<small>▲ 매출</small></div><div class="bars"><i style="height:12px"></i><i style="height:18px"></i><i style="height:26px"></i><i style="height:36px"></i><i style="height:46px"></i><i style="height:56px"></i></div><div class="ms"><span>퍼널 설계 가치<b>1,100만 원</b></span><span>글 수정<b>무제한</b></span></div></div>
</div></div>
  </div>
</section>''')
d.kill_script_after('<section class="sk sk-hero">')

# ---------- 4가지 차별점 ----------
pts = [
 ('퍼널 설계', '브랜드 블로그의 핵심', '일기장 같은 글이 아니라, 유입 한 번이 구매까지 이어지는 파이프라인을 설계합니다. 퍼널이 없으면 소비자는 광고로 여기고 떠납니다.', ['유입 대비 전환', '4단계 구조'],
  '<path d="M4 5h16l-6 7v6l-4 2v-8z"/>'),
 ('디자인 세팅', '전문성을 더하는', '블로그에 들어오면 가장 먼저 보이는 건 글이 아니라 디자인입니다. 회사의 철학을 담은 상단 이미지·배너·카테고리를 기획하고 제작합니다.', ['상단 이미지', '배너', '카테고리'],
  '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M3 9h18M8 9v11"/>'),
 ('키워드 전략', '오직 매출을 위한', '평균 3,300개의 키워드 중 구매 욕구가 가장 큰 사람들이 검색하는 키워드를, 타깃과 셀링 포인트 기준으로 골라냅니다.', ['타깃 분석', '셀링 포인트'],
  '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>'),
 ('일일 보고', '철저한 관리 체계', '매일 글 작성 전 보고서, 매주 관리 보고서, 매월 성과 보고서. 대행사가 아니라 파트너로서 브랜드를 책임집니다.', ['매일', '매주', '매월'],
  '<rect x="5" y="3" width="14" height="18" rx="3"/><path d="M9 8h6M9 12h6M9 16h4"/>'),
]
cards = ''.join(f'''<div class="c reveal"><span class="n">{i+1:02d}</span>
        <div class="ic"><svg viewBox="0 0 24 24">{svg}</svg></div>
        <h3><small class="km-sub">{sub}</small>{h}</h3><p>{p}</p>
        <ul>{''.join(f'<li>{x}</li>' for x in tags)}</ul></div>''' for i, (h, sub, p, tags, svg) in enumerate(pts))
d.section('sk-pab', f'''<section class="sk sk-pab">
  <div class="wrap">
    <div class="head reveal">
      <span class="eyebrow">Why Kemating Blog</span>
      <h2>타 업체와의 <em>명확한 차별점</em></h2>
      <p>소비자의 니즈를 모른 채 노출만 잡으면 <b>구매 전환은 일어나지 않습니다.</b><br>케마팅은 정확한 타깃과 4단계 퍼널로, 소비자가 자연스럽게 구매까지 이어지도록 블로그를 설계합니다.</p>
    </div>
    <div class="cards km-c4">{cards}</div>
    <div class="facts">
      <div class="f reveal"><b>214%</b><span>브랜드 블로그 이후 평균 매출 상승</span></div>
      <div class="f reveal"><b>1,100만 원</b><span>퍼널 설계 한 번의 가치</span></div>
      <div class="f reveal"><b>300만 원</b><span>월 평균 광고비를 아끼는 구조</span></div>
    </div>
  </div>
</section>''')

# ---------- 퍼널 4단계 (블루프린트) ----------
d.section('sk-pin', '')   # 이 페이지에는 포트폴리오 그리드 대신 퍼널을 크게 보여줌
d.sub('<span class="eyebrow">Built on Data</span>', '<span class="eyebrow">What is Funnel</span>')
d.sub('<p class="l1"><s>벤치마킹</s>이 아니라,</p>', '<p class="l1"><s>글 잘 쓰는 블로그</s>가 아니라,</p>')
d.sub('<h2><em>수 년간의 데이터<svg', '<h2><em>구매로 이어지는 퍼널<svg')
d.sub('</svg></em>로 움직입니다.</h2>', '</svg></em>을 설계합니다.</h2>')
d.sub('<p>릴스 한 편에 들어가는 요소 하나하나를<br>수 년간 쌓아 온 성과 데이터로 결정합니다.</p>',
      '<p>고객은 똑똑합니다. 4단계 구조가 없으면<br>매출 증대로 이어질 수 없습니다.</p>')
d.sub('<h3><b>소비자의 극심한 고민</b>을 주제로</h3><p class="ef">채널의 관심도를 올리고</p>',
      '<h3><b>구매 키워드</b>로 검색한 사람이</h3><p class="ef">우리 블로그에 들어오고</p>')
d.sub('<h3><b>사업체 소구점</b>을 스토리로</h3><p class="ef">채널의 궁금증을 유발시키고</p>',
      '<h3><b>브랜드 디자인</b>에서 전문성을 느끼고</h3><p class="ef">다른 글까지 읽으며 머무르고</p>')
d.sub('<h3><b>소비자의 고민</b>을 소구점으로 대변하여</h3><p class="ef">머물러야 하는 이유를 만들고</p>',
      '<h3><b>셀링 포인트</b>가 고민을 대변해</h3><p class="ef">광고가 아닌 정보로 받아들이고</p>')
d.sub('<h3><b>사람들과의 신뢰 관계</b>를 형성합니다.</h3>', '<h3><b>문의와 구매</b>로 이어집니다.</h3>')
d.sub('<p class="o1">사람들과의 신뢰를 쌓는 채널 운영,<br><em><span>숏제이밖에 없습니다.</span></em></p><p class="o2">그 <b>전환율의 차이</b>는 여러분들도 아실 겁니다.</p>',
      '<p class="o1">퍼널은 선택이 아니라<br><em><span>필수입니다.</span></em></p><p class="o2">아직 대부분의 업체는 <b>퍼널의 중요성</b>을 놓친 채 마케팅을 합니다.</p>')

# ---------- 역할표 ----------
d.section('sk-ppt', '''<section class="sk sk-ppt">
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">We Run It All</span>
      <p class="pre">대표님은 <b>원고 확인만</b> 해 주세요.</p>
      <h2><em>설계부터 발행·보고까지</em><br>모든 것을 맡겠습니다.</h2>
    </div>
    <div class="tb reveal">
      <div class="th">단계</div><div class="th">대표님</div><div class="th me">케마팅</div>
      <div class="st">분석</div><div class="you">사업체 정보 제공</div><div class="ours">타깃층·경쟁사·셀링 포인트 분석</div>
      <div class="st">퍼널 설계</div><div class="you none">없음</div><div class="ours">4단계 퍼널과 카테고리 구조 설계</div>
      <div class="st">디자인</div><div class="you">시안 확인</div><div class="ours">상단 이미지·배너·카테고리 기획과 제작</div>
      <div class="st">키워드</div><div class="you none">없음</div><div class="ours">구매 욕구가 큰 키워드 추출</div>
      <div class="st">원고 발행</div><div class="you">보고서 확인</div><div class="ours">발행 전 보고서 전달, 무제한 수정 후 발행</div>
      <div class="st">보고</div><div class="you">성과 확인</div><div class="ours">매일·매주·매월 보고서</div>
    </div>
  </div>
</section>''')

# ---------- 가격 ----------
def plan(name, sub, desc, amt, note, items, best=None):
    b = ' best' if best else ''
    rib = f'<span class="rib">{best}</span>' if best else ''
    arrow = ' →' if best else ''
    return (f'<div class="plan{b} reveal">{rib}<span class="name">{name}<em>{sub}</em></span><span class="desc">{desc}</span>'
            f'<div class="dc sp" aria-hidden="true">&nbsp;</div><div class="amt">{amt}<small>원</small><i>견적</i></div><span class="note">{note}</span>'
            f'<ul>{"".join(f"<li>{x}</li>" for x in items)}</ul><a class="cta" href="/Inquiry">상담 신청{arrow}</a></div>')
base = ['4단계 퍼널 설계', '블로그 디자인 세팅', '매출 키워드 전략', '일일 보고 · 무제한 수정']
d.section('sk-ppr', f'''<section class="sk sk-ppr" id="price">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">Pricing</span>
      <p class="l1">케마팅의 <s>진입 장벽</s>은 낮추고,</p>
      <h2>브랜드가 누려야 할 <em>가치</em>는 높였습니다.</h2>
    </div>
    <div class="ttl reveal"><h3>브랜드 블로그 가격</h3></div>
    <div class="grid km-g3">
      <div class="side reveal"><span class="sk-k">Free Extras</span><h4>부가 서비스는<br><em>무료로 드립니다.</em></h4><p>브랜드 블로그의 모든 것을 담았습니다.<br>업체마다 견적이 다를 수 있습니다.</p><a class="go" href="/Inquiry">무료 상담 신청 <i>›</i></a></div>
      {plan('10회', '브랜드 블로그', '처음 시작하는 브랜드', '70만', '원고 10회 발행', base)}
      {plan('20회', '브랜드 블로그', '퍼널이 자리 잡는 분량', '120만', '원고 20회 발행', base, '고객사 84% 이용')}
      {plan('30회', '브랜드 블로그', '키워드를 넓게 장악', '150만', '원고 30회 발행', base)}
    </div>
    <p class="fn reveal">* 결제는 한 달 단위로도, 3개월 단위로도 가능합니다. 상담 후 결정하시길 추천드립니다.<br>* 글 수정에는 추가 비용이 없습니다.</p>
  </div>
</section>''')

# ---------- 진행 과정 (6단계) ----------
d.sub('<h2>풀패키지는 <em>이렇게 진행됩니다</em></h2><p>분석부터 채널 운영까지, 숏제이가 모두 맡습니다.</p>',
      '<h2>브랜드 블로그는 <em>이렇게 진행됩니다</em></h2><p>상담부터 성과 보고까지, 케마팅이 모두 맡습니다.</p>')
steps = [('무료 상담', '목표와 현재 블로그 상황을 듣습니다.'), ('브랜드 분석', '타깃·경쟁사·셀링 포인트를 뽑습니다.'),
         ('퍼널 · 디자인', '4단계 퍼널과 블로그 디자인을 세팅합니다.'), ('키워드 추출', '구매로 이어지는 키워드를 고릅니다.'),
         ('원고 보고 · 발행', '발행 전 보고서로 먼저 확인받습니다.'), ('성과 보고', '매일·매주·매월 성과를 보고합니다.')]
s_ = d.t.index('<div class="skf r4">'); e_ = d.t.index('</div></section>', s_)
def sv(i):
    h, p_ = steps[i]; on = ' on2' if i == 5 else ''
    return f'<div class="sv reveal{on}"><span class="no">{i+1:02d}</span><div class="ic"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/></svg></div><h3>{h}</h3><p>{p_}</p></div>'
d.t = d.t[:s_] + '<div class="skf r3">' + '<i class="ar">→</i>'.join(sv(i) for i in range(3)) + '</div><div class="skf r3">' + '<i class="ar">→</i>'.join(sv(i) for i in range(3, 6)) + '</div>\n' + d.t[e_:]

# ---------- FAQ (진행 과정 뒤) ----------
faqs = [('효과를 보려면 얼마나 걸릴까요?', '어떤 업체도 효과를 보장할 수는 없습니다. 다만 퍼널을 설계하면 그 시간을 크게 줄일 수 있습니다.'),
        ('다른 분들은 몇 달씩 결제하나요?', '3개월 단위로 결제하는 업체도, 한 달 결제 후 연장하는 업체도 많습니다. 상담 후 결정하시길 추천드립니다.'),
        ('소통은 잘 되는 편인가요?', '자신 있습니다. 글 작성 전·후, 매일·매주·매월 보고까지, 귀찮으실 정도로 소통합니다.'),
        ('글 수정 시 추가 비용이 있나요?', '없습니다. 무제한 수정이며, 발행 전에 보고서로 먼저 확인받기 때문에 수정 요청은 드문 편입니다.')]
faq_html = ''.join(f'<details class="km-q"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)
cta_at = d.t.index('<section class="sk sk-cta sec"')
d.t = d.t[:cta_at] + f'''<section class="sk km-faq">
  <div class="wrap"><div class="reveal km-fh"><span class="eyebrow">FAQ</span><h2>자주 묻는 질문</h2></div><div class="km-ql">{faq_html}</div></div>
</section>
''' + d.t[cta_at:]

# ---------- CTA ----------
d.sub('<a class="sk_btn" href="/consult">', '<a class="sk_btn" href="/Inquiry">', 0)
cta_h2 = re.search(r'<section class="sk sk-cta sec"[^>]*>[\s\S]*?<h2>[\s\S]*?</h2>', d.t).group(0)
d.t = d.t.replace(cta_h2, re.sub(r'<h2>[\s\S]*?</h2>', '<h2>광고하지 마세요.<br><em>브랜드</em>를 만드세요.</h2>', cta_h2))
btn = re.search(r'<div class="btns">[\s\S]*?</div>', d.t[d.t.index('sk-cta'):]).group(0)
d.sub(btn, '<div class="btns"><a class="sk_btn" href="/Inquiry">무료 상담 신청 →</a><a class="sk_btn ghost" href="/31">성공 사례 보기</a></div>')
d.between('<div class="vzB" aria-hidden="true">', '</div></div>\n  </div>\n</section>', f'''<div class="vzB" aria-hidden="true"><div class="stg">
  <div class="ph pc km-ph"><div class="scr">{BLOG_MOCK}</div></div>
  <div class="nt n1"><i>✓</i><div>원고 보고서 전달<small>발행 전 확인</small></div></div>
  <div class="nt n2"><i>↗</i><div>매출 +214%<small>평균 상승</small></div></div>
  <div class="nt n3"><i>✉</i><div>새 상담 문의 3건<small>블로그 유입</small></div></div>
  <div class="nt n4"><i>↻</i><div>이번 주 보고서<small>매주</small></div></div>
  <div class="pill"><span class="on">퍼널 설계</span><span>키워드</span><span>일일 보고</span></div>
</div></div>''', False)

extra = '<style>\n' + MOBILE_TPL_CSS + '''
.sk .km-bl{position:absolute;inset:0;background:#f4f6fb;font-family:inherit;color:#1b2440;overflow:hidden;text-align:left}
.sk .km-bl .bn{height:38%;background:linear-gradient(150deg,#1f3f9a,#0b1633);color:#fff;padding:22% 9% 0;display:flex;flex-direction:column;gap:6px}
.sk .km-bl .bn small{font-size:9px;letter-spacing:.12em;opacity:.7}
.sk .km-bl .bn b{font-size:17px;line-height:1.3;font-weight:800}
.sk .km-bl .ct{display:flex;gap:5px;padding:10px 8% 6px;overflow:hidden}
.sk .km-bl .ct span{font-size:9.5px;padding:4px 8px;border-radius:999px;background:#e3e8f4;white-space:nowrap;font-weight:700;color:#5b6684}
.sk .km-bl .ct span.on{background:#1b2440;color:#fff}
.sk .km-bl .ps{display:flex;gap:9px;align-items:center;margin:7px 8% 0;padding:9px;background:#fff;border-radius:10px;box-shadow:0 4px 10px -6px rgba(10,20,50,.25)}
.sk .km-bl .ps i{flex:0 0 34px;height:34px;border-radius:7px;background:linear-gradient(135deg,#c9d6f5,#8fa7e6)}
.sk .km-bl .ps b{display:block;font-size:10.5px;line-height:1.35;font-weight:700}
.sk .km-bl .ps small{font-size:9px;color:#8a93ab}
.sk-hero .km-vz .ph .scr.km-scr,.sk-cta .vzB .km-ph .scr{position:relative;overflow:hidden}
.sk-hero .km-vz .km-big{font-size:30px!important;letter-spacing:-.03em}
.sk-pab .cards.km-c4{grid-template-columns:repeat(4,1fr)!important}
.sk-pab .km-sub{display:block;font-size:13px;font-weight:600;color:#5d7bd6;margin-bottom:4px}
.sk-ppr .grid.km-g3{grid-template-columns:1.05fr 1fr 1fr 1fr!important}
.sk.km-faq{padding:110px 0;background:#f5f7fc}
.sk.km-faq .km-fh{text-align:center;margin-bottom:40px}
.sk.km-faq .km-ql{max-width:820px;margin:0 auto;display:flex;flex-direction:column;gap:12px}
.sk.km-faq .km-q{background:#fff;border:1px solid #e2e7f2;border-radius:16px;padding:0 26px}
.sk.km-faq .km-q summary{cursor:pointer;list-style:none;padding:22px 0;font-size:18px;font-weight:700;color:#0b1633;display:flex;justify-content:space-between;gap:16px}
.sk.km-faq .km-q summary::-webkit-details-marker{display:none}
.sk.km-faq .km-q summary::after{content:"+";font-size:22px;color:#3767E0;transition:transform .2s}
.sk.km-faq .km-q[open] summary::after{transform:rotate(45deg)}
.sk.km-faq .km-q summary:focus-visible{outline:3px solid #8eb0ff;outline-offset:4px;border-radius:6px}
.sk.km-faq .km-q p{margin:0 0 22px;color:#4d5872;font-size:16px;line-height:1.75}
@media(max-width:1024px){.sk-pab .cards.km-c4{grid-template-columns:1fr 1fr!important}.sk-ppr .grid.km-g3{grid-template-columns:1fr 1fr!important}.sk-ppr .grid.km-g3 .side{grid-column:1/-1}}
@media(max-width:640px){.sk-pab .cards.km-c4{grid-template-columns:1fr!important}.sk-ppr .grid.km-g3{grid-template-columns:1fr!important}.sk.km-faq{padding:72px 0}.sk.km-faq .km-q{padding:0 18px}.sk.km-faq .km-q summary{font-size:16px;padding:18px 0}.sk.km-faq .km-q p{font-size:15px}}
</style>
'''
d.sub('<!-- [모바일 보정] PC 영향 없음 -->', extra + '<!-- [모바일 보정] PC 영향 없음 -->')
write('km_blog_code.html', d.t, 'preview_km_blog.html', '케마팅 브랜드 블로그 미리보기')
