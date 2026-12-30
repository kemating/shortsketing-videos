"""회사 소개 페이지 (/Companyintroduction)"""
import re
from km_lib import *

d = Doc(recolor(load('pkg_code.html')))
d.sub('<!-- 숏제이 서브페이지 (자동 생성) -->', '<!-- 케마팅 회사 소개 페이지 (숏제이 구성 기반, 남색) -->')

LETTER_CARD = '''<div class="km-lt"><span class="to">케마팅 대표가 드리는 글</span>
<p>여기는 뭐 하는 곳이야?<br>믿을 만한 업체인가?</p>
<p class="sm">그 질문에 달콤한 말이 아니라<br><b>실제 성공 사례</b>로 대답합니다.</p>
<span class="sg">케마팅 대표 김준상</span></div>'''

# ---------- 히어로 ----------
d.section('sk-hero', f'''<section class="sk sk-hero km-co">
  <div class="wrap grid">
    <div class="copy reveal">
      <span class="sk_badge"><i></i>회사 소개</span>
      <h1>수많은 광고 대행사 중<br>케마팅은 <em>다르다는</em><br>확신이 있습니다.</h1>
      <p>네이버로 매출을 만드는 퍼포먼스 마케팅 회사, <b class="hl2">브랜드 블로그와 네이버 플레이스</b> 두 가지만 합니다.</p>
      <div class="chips"><span>대행이 아니라 마케팅</span><span>일일 보고 체계</span><span>매출 자료로 증명</span></div>
    </div>
    <div class="km-ltw" aria-hidden="true">{LETTER_CARD}</div>
  </div>
</section>''')
d.kill_script_after('<section class="sk sk-hero km-co">')

# ---------- 차별점 3가지 ----------
pts = [('대행이 아니라 마케팅을 잘 합니다', '노출만으로는 구매가 일어나지 않습니다. 승패 원인·철학·경쟁사·타깃을 분석해 셀링 포인트를 뽑고, 구매를 이끄는 콘텐츠를 기획합니다.', ['시장·타깃 분석', '콘텐츠 기획', '네이버 로직'], '<path d="M4 18l5-6 4 3 7-9"/><path d="M15 6h5v5"/>'),
       ('마케팅의 시작과 끝에 본질을 대변합니다', '광고 대행은 결국 서비스업입니다. 어떤 작업을 했고 성과가 어떤지 매일 보고하고, 구매 전환율에 집착합니다.', ['비즈니스 매너', '일일 보고', '구매 전환'], '<path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'),
       ('실제 성공 사례를 갖고 얘기합니다', '그럴싸한 카톡 캡처가 아니라 고객사의 매출 자료를 보여드립니다. 비용 이상의 가치를 돌려드릴 수 있는 서비스만 다룹니다.', ['매출 자료', '검증된 서비스'], '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M8 15v-3M12 15V9M16 15v-5"/>')]
cards = ''.join(f'''<div class="c reveal"><span class="n">{i+1:02d}</span>
        <div class="ic"><svg viewBox="0 0 24 24">{svg}</svg></div>
        <h3>{h}</h3><p>{p}</p><ul>{''.join(f'<li>{x}</li>' for x in tags)}</ul></div>''' for i, (h, p, tags, svg) in enumerate(pts))
d.section('sk-pab', f'''<section class="sk sk-pab">
  <div class="wrap">
    <div class="head reveal">
      <span class="eyebrow">Slogan</span>
      <h2>매출로 직결되는 가장 확실한 방법으로<br><em>회사의 파트너</em>가 되겠습니다.</h2>
      <p>케마팅의 철학을 지키는, 타 업체와의 차별점 세 가지입니다.</p>
    </div>
    <div class="cards">{cards}</div>
    <div class="facts">
      <div class="f reveal"><b>2가지</b><span>가장 잘하는 서비스만 합니다</span></div>
      <div class="f reveal"><b>매일</b><span>작업과 성과를 보고합니다</span></div>
      <div class="f reveal"><b>TOP 3</b><span>네이버 퍼포먼스 마케팅 회사 목표</span></div>
    </div>
  </div>
</section>''')

# ---------- 대표 편지 ----------
d.section('sk-pin', '''<section class="sk sk-pin km-letter">
  <div class="wrap">
    <article class="km-lp reveal">
      <span class="eyebrow">From the CEO</span>
      <h2>안녕하세요,<br>케마팅 대표 김준상입니다.</h2>
      <p>고객사의 매출 증대를 말하는 업체는 많지만, 실제로 매출에 기여하는 업체를 찾기는 쉽지 않습니다. 대부분은 그럴싸한 카톡 내역과 노출 화면으로 스스로를 포장하기 바쁩니다. 매출 자료야말로 가장 확실한 증거일 텐데, 왜 보여주지 못할까요?</p>
      <p>저는 블로그 마케팅, 파워 링크 광고, 유튜브 영상 기획까지 여러 매체에서 마케팅을 해 왔습니다. 그 과정에서 어떤 방법이 가장 효율적이고 실제 매출로 이어지는지 알게 되었습니다.</p>
      <p>여러 서비스를 묶어 객단가를 높였다면 회사는 더 많이 벌었을 겁니다. 하지만 대표님들이 수백만 원을 들여 얻고 싶은 건 단순한 노출이 아니라는 걸 알기에, 그렇게 하지 않았습니다. <b>가장 잘하는 방식으로, 지불한 비용 이상을 돌려드릴 수 있는 서비스로, 실제 성공 사례가 있는 서비스로만</b> 함께하기로 했습니다.</p>
      <p>그래서 자신 있게 말씀드립니다. 수십 가지 마케팅 방법 중 브랜드 블로그와 네이버 플레이스를 가장 잘합니다. 마케팅의 시작과 끝에서 의뢰인을 대변하고, 투명한 방법으로 파트너가 되겠습니다.</p>
      <p>마케팅으로 문의가 들어오고 매출이 올랐다는 감사 인사를 들을 때, 올바른 길을 가고 있다고 느낍니다. 이 말을 앞으로 수천 번, 수만 번 더 들을 수 있도록 묵묵히 나아가겠습니다.</p>
      <p class="sg">케마팅 대표 <b>김준상</b></p>
    </article>
  </div>
</section>''')

# ---------- 보고 체계 ----------
d.section('sk-ppt', '''<section class="sk sk-ppt">
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Reporting</span>
      <p class="pre">"제대로 관리되고 있는 건가?"</p>
      <h2>그런 걱정이 들지 않도록<br><em>모든 것을 보고드립니다.</em></h2>
    </div>
    <div class="tb reveal">
      <div class="th">주기</div><div class="th">대표님</div><div class="th me">케마팅</div>
      <div class="st">매일</div><div class="you">확인만</div><div class="ours">당일 작업 여부와 성과 보고</div>
      <div class="st">매주</div><div class="you">확인만</div><div class="ours">일주일간의 작업과 성과를 정리한 보고서</div>
      <div class="st">매월</div><div class="you">다음 달 방향 결정</div><div class="ours">한 달간의 성과 보고서와 다음 전략 제안</div>
    </div>
  </div>
</section>''')

# ---------- 일하는 방식 (블루프린트) ----------
d.sub('<span class="eyebrow">Built on Data</span>', '<span class="eyebrow">How We Work</span>')
d.sub('<p class="l1"><s>벤치마킹</s>이 아니라,</p>', '<p class="l1"><s>노출만 잡는 대행</s>이 아니라,</p>')
d.sub('<h2><em>수 년간의 데이터<svg', '<h2><em>매출을 만드는 순서<svg')
d.sub('</svg></em>로 움직입니다.</h2>', '</svg></em>로 일합니다.</h2>')
d.sub('<p>릴스 한 편에 들어가는 요소 하나하나를<br>수 년간 쌓아 온 성과 데이터로 결정합니다.</p>',
      '<p>병원·학원·요식업부터 변호사·세무사까지,<br>쌓아 온 업종별 데이터를 매 단계에 녹입니다.</p>')
d.sub('<h3><b>소비자의 극심한 고민</b>을 주제로</h3><p class="ef">채널의 관심도를 올리고</p>',
      '<h3><b>지금 마케팅의 승패 원인</b>을 분석하고</h3><p class="ef">해결 방안을 먼저 제시하고</p>')
d.sub('<h3><b>사업체 소구점</b>을 스토리로</h3><p class="ef">채널의 궁금증을 유발시키고</p>',
      '<h3><b>타깃과 시장</b>을 분석해</h3><p class="ef">셀링 포인트를 뽑고</p>')
d.sub('<h3><b>소비자의 고민</b>을 소구점으로 대변하여</h3><p class="ef">머물러야 하는 이유를 만들고</p>',
      '<h3><b>콘텐츠 기획</b>으로 녹여내</h3><p class="ef">소비자를 끌어당기고</p>')
d.sub('<h3><b>사람들과의 신뢰 관계</b>를 형성합니다.</h3>', '<h3><b>네이버 로직</b>으로 노출을 잡습니다.</h3>')
d.sub('<p class="o1">사람들과의 신뢰를 쌓는 채널 운영,<br><em><span>숏제이밖에 없습니다.</span></em></p><p class="o2">그 <b>전환율의 차이</b>는 여러분들도 아실 겁니다.</p>',
      '<p class="o1">노출이 곧 성과인 대행사가 아니라,<br><em><span>구매 전환율을 올리는 회사</span></em></p><p class="o2">직접 매출을 올린 방법을 <b>업종별 템플릿</b>으로 만들어 갑니다.</p>')
d.section('sk-ppr', '')
s_ = d.t.index('<section class="sk sk-pproc'); e_ = d.t.index('</section>', s_) + len('</section>')
d.t = d.t[:s_] + d.t[e_:]

# ---------- CTA ----------
d.sub('<a class="sk_btn" href="/consult">', '<a class="sk_btn" href="/Inquiry">', 0)
cta_h2 = re.search(r'<section class="sk sk-cta sec"[^>]*>[\s\S]*?<h2>[\s\S]*?</h2>', d.t).group(0)
d.t = d.t.replace(cta_h2, re.sub(r'<h2>[\s\S]*?</h2>', '<h2>돈과 시간을 낭비하지 않도록,<br><em>언제나 함께</em>하겠습니다.</h2>', cta_h2))
btn = re.search(r'<div class="btns">[\s\S]*?</div>', d.t[d.t.index('sk-cta'):]).group(0)
d.sub(btn, '<div class="btns"><a class="sk_btn" href="/Inquiry">무료 상담 신청 →</a><a class="sk_btn ghost" href="/31">성공 사례 보기</a></div>')
d.between('<div class="vzB" aria-hidden="true">', '</div></div>\n  </div>\n</section>', f'''<div class="vzB" aria-hidden="true"><div class="stg">
  <div class="ph pc km-ph"><div class="scr">{phone('20261111/131a93663c7c9.png')}</div></div>
  <div class="nt n1"><i>✓</i><div>오늘 작업 보고<small>매일</small></div></div>
  <div class="nt n2"><i>↗</i><div>월 매출 +5,000만 원<small>고객사 사례</small></div></div>
  <div class="nt n3"><i>✉</i><div>주간 보고서 도착<small>매주</small></div></div>
  <div class="nt n4"><i>★</i><div>"믿는 구석이 되어 주셔서 감사합니다"<small>고객사</small></div></div>
  <div class="pill"><span class="on">브랜드 블로그</span><span>네이버 플레이스</span></div>
</div></div>''', False)

extra = '<style>\n' + MOBILE_TPL_CSS + PHONE_CSS + '''.sk img.km-cr{position:absolute;max-width:none;display:block}
.sk-cta .vzB .km-ph .scr{position:relative;background:#fff;overflow:hidden}
.sk-hero.km-co .km-ltw{display:flex;justify-content:center;align-items:center;min-height:460px}
.sk-hero.km-co .km-lt{position:relative;width:min(440px,100%);background:#fffdf8;color:#1b2440;border-radius:6px;padding:46px 40px 40px;box-shadow:0 40px 80px -30px rgba(0,0,0,.6),0 0 0 1px rgba(255,255,255,.06);transform:rotate(-2.5deg)}
.sk-hero.km-co .km-lt::before{content:"";position:absolute;inset:10px;border:1px solid #e7e1d2;border-radius:3px;pointer-events:none}
.sk-hero.km-co .km-lt .to{font-size:13px;font-weight:700;color:#3767E0;letter-spacing:.02em}
.sk-hero.km-co .km-lt p{font-size:26px;font-weight:800;line-height:1.45;margin:18px 0 0;color:#1b2440!important;opacity:1!important;max-width:none}
.sk-hero.km-co .km-lt p.sm{font-size:16px;font-weight:500;color:#4d5872;line-height:1.7}
.sk-hero.km-co .km-lt p.sm b{color:#1b2440}
.sk-hero.km-co .km-lt .sg{display:block;margin-top:28px;text-align:right;font-size:15px;font-weight:700;color:#1b2440}
.sk-pin.km-letter{background:#f5f7fc}
.sk-pin.km-letter .km-lp{max-width:760px;margin:0 auto;background:#fff;border:1px solid #e3e8f3;border-radius:24px;padding:64px 72px;text-align:left}
.sk-pin.km-letter .km-lp h2{margin:12px 0 30px;color:#0b1633}
.sk-pin.km-letter .km-lp p{font-size:17px;line-height:1.9;color:#3f4a63;margin:0 0 20px;max-width:none}
.sk-pin.km-letter .km-lp p b{color:#0b1633}
.sk-pin.km-letter .km-lp .sg{text-align:right;margin-top:36px;font-size:16px}
.sk-pin.km-letter .km-lp .sg b{font-size:22px;margin-left:6px}
@media(max-width:640px){.sk-hero.km-co .km-ltw{min-height:0;margin-top:30px}.sk-hero.km-co .km-lt{padding:34px 26px 28px}.sk-hero.km-co .km-lt p{font-size:20px}.sk-hero.km-co .km-lt p.sm{font-size:15px}
.sk-pin.km-letter .km-lp{padding:36px 22px;border-radius:18px}.sk-pin.km-letter .km-lp p{font-size:15.5px;line-height:1.85}}
</style>
'''
d.sub('<!-- [모바일 보정] PC 영향 없음 -->', extra + '<!-- [모바일 보정] PC 영향 없음 -->')
write('km_company_code.html', d.t, 'preview_km_company.html', '케마팅 회사 소개 미리보기')
