"""성공 사례 페이지 (/31)"""
import re
from km_lib import *

d = Doc(recolor(load('pkg_code.html')))
d.sub('<!-- 숏제이 서브페이지 (자동 생성) -->', '<!-- 케마팅 성공 사례 페이지 (숏제이 구성 기반, 남색) -->')

CASES = [  # (업종, 키워드, 월 검색량, 시작→결과, 설명, 캡처, 그룹)
 ('요식업', '순천 맛집', '11만', ('18위', '1위'), '10년 넘게 다른 대행사와 함께했지만 떨어진 순위를 되찾지 못했던 매장. 구매 전환 키워드를 따로 뽑아 업장 관련 키워드를 모두 노출했습니다.', '20240828/41175095e20c7.png', 'food'),
 ('요식업', '성수 술집', '2만', ('24위', '1위'), '상권을 고려해 성수·뚝섬역으로 작업, 지역 키워드와 이자카야·술집 키워드를 전부 노출했습니다.', '20240828/8cb8b8bcab0b0.png', 'food'),
 ('요식업', '노원 맛집', '5만', ('285위', '1위'), '2호점 마케팅을 위한 작업. 노원 맛집만 작업했는데 월 검색량 4만 3천의 노원역 맛집까지 함께 올라갔습니다.', '20240828/537193b608bf3.png', 'food'),
 ('요식업', '여수 카페', '7만 3천', ('300위', '2위'), '관광지라는 지역 특색으로 키워드를 따로 뽑아, 이순신 광장 카페·맛집까지 함께 노출했습니다.', '20240828/be659f36763a0.png', 'food'),
 ('전문직', '부산 한의원', '6천', ('27위', '4위'), '연산역 한의원 9위→2위, 연제구 한의원 23위→3위. 지역 상권 키워드를 모두 노출했습니다.', '20240828/5b907ea62fa77.png', 'pro'),
 ('숙박업', '경주 펜션', '9만 2천', ('28위', '1위'), '극성수기에 맞춰 작업을 시작해, 경주와 감포까지 펜션 관련 키워드를 모두 노출했습니다.', '20240828/72d4a2a00ea4f.png', 'stay'),
 ('스포츠업', '수내역 필라테스', '1,700', ('14위', '1위'), '분당 필라테스 23위→1위, 수내 필라테스 15위→1위. 한 키워드 작업으로 주변 지역까지 함께 노출했습니다.', '20240829/831463407904c.png', 'sport'),
]
SALES = [('20240911/9ad899efbfdb6', '월 매출 +5,000만 원'), ('20240911/1f64ffe70c604', '월 매출 +1,700만 원'), ('20240911/3e355a6dcaa00', '월 매출 +800만 원'),
         ('20240911/c5c4a165bd933', '매출 600% 상승'), ('20240911/f2e1eb625fd36', '매출 300% 상승'), ('20240911/a79bb9c16bcf7', '방문자 300% 증가')]

# ---------- 히어로 ----------
hero_cards = ''.join(f'<div class="km-hc">{card(c[5], c[1])}<span class="km-rk"><s>{c[3][0]}</s><b>{c[3][1]}</b></span></div>' for c in CASES[:3])
d.section('sk-hero', f'''<section class="sk sk-hero km-ch">
  <div class="wrap grid">
    <div class="copy reveal">
      <span class="sk_badge"><i></i>성공 사례</span>
      <h1>눈에 보이지 않는<br>장담은 이제<br><em>믿지 마세요.</em></h1>
      <p>업종 불문하고 쏟아지는 성공 사례. <b class="hl2">다음 주인공은 대표님입니다.</b></p>
      <div class="chips"><span>플레이스 1~5위 노출</span><span>월 25일 유지</span><span>월 매출 +5,000만 원</span></div>
    </div>
    <div class="km-hst" aria-hidden="true">{hero_cards}</div>
  </div>
</section>''')
d.kill_script_after('<section class="sk sk-hero km-ch">')

# ---------- 케이스 스터디 ----------
case_html = ''.join(f'''<article class="km-cs" data-g="{g}">
  <div class="km-cv">{card(img, kw)}</div>
  <div class="km-ct"><span class="km-ind">{ind} · CASE {i+1:02d}</span><h3>{kw}</h3>
    <div class="km-rank"><span><small>시작 순위</small><s>{a}</s></span><i aria-hidden="true">→</i><span class="up"><small>현재 순위</small><b>{b}</b></span><span class="vol"><small>월 검색량</small><b>{vol}</b></span></div>
    <p>{desc}</p></div>
</article>''' for i, (ind, kw, vol, (a, b), desc, img, g) in enumerate(CASES))
d.section('sk-pab', f'''<section class="sk sk-pab km-cases">
  <div class="wrap">
    <div class="head reveal">
      <span class="eyebrow">Place cases</span>
      <h2>순위가 <em>이렇게</em> 바뀌었습니다</h2>
      <p>다른 대행사에서 올리지 못했던 순위, 케마팅에서 되찾았습니다.<br>월 검색량 10만이 넘는 대형 키워드부터 세부 전환 키워드까지 잡습니다.</p>
    </div>
    <div class="km-flt km-flt-l" role="tablist" aria-label="업종별로 보기"><button type="button" class="on" data-f="all" data-t="업종, 업체 불문한 성공 사례" aria-selected="true">전체</button><button type="button" data-f="pro" data-t="“소비자들이 우리 업장을 알아야 PR 할 수 있어요.”" aria-selected="false">전문직</button><button type="button" data-f="food" data-t="“인스타? 유튜브? 비교 불가한 구매 전환율”" aria-selected="false">요식업</button><button type="button" data-f="stay" data-t="“시즌기 마케팅 최적화”" aria-selected="false">숙박업</button><button type="button" data-f="sport" data-t="“구매 의사가 명확한 소비자에게 우리 매장을 소개해요”" aria-selected="false">스포츠업</button></div>
    <p class="km-tg" aria-live="polite">업종, 업체 불문한 성공 사례</p>
    <div class="km-csl">{case_html}</div>
  </div>
</section>
<script>(function(){{var r=document.querySelector('.km-cases');if(!r||r.dataset.init)return;r.dataset.init=1;var B=r.querySelectorAll('.km-flt button'),C=r.querySelectorAll('.km-cs');B.forEach(function(b){{b.addEventListener('click',function(){{r.querySelector('.km-tg').textContent=b.getAttribute('data-t');var f=b.getAttribute('data-f');B.forEach(function(x){{x.classList.toggle('on',x===b);x.setAttribute('aria-selected',x===b)}});C.forEach(function(c){{c.hidden=!(f==='all'||c.getAttribute('data-g')===f)}})}})}})}})();</script>''')

# ---------- 매출 증가 자료 ----------
sales_html = ''.join(f'<figure class="km-sf"><img src="{I}{p}.png" alt="{t} — 케마팅 고객사 매출 자료" loading="lazy" decoding="async"><figcaption>{t}</figcaption></figure>' for p, t in SALES)
d.section('sk-pin', f'''<section class="sk sk-pin km-sales">
  <div class="wrap">
    <div class="reveal km-sh"><span class="eyebrow">Revenue proof</span>
      <h2>카톡 캡처가 아니라<br><em>매출 자료</em>로 증명합니다</h2>
      <p>그럴싸한 노출 화면 대신, 고객사의 실제 매출 변화를 보여드립니다.</p></div>
    <div class="km-sg">{sales_html}</div>
  </div>
</section>''')

# ---------- 순위 추적 케이스 (원래 /Nsmartplace) ----------
_s = d.t.index('<section class="sk sk-ppt') if 'sk-ppt' in d.t and 'build_cases.py' == 'build_place.py' else d.t.index('<section class="sk sk-pin')
d.t = d.t[:_s] + rank_section() + '\n' + d.t[_s:]

# ---------- 고객 카톡: 삭제 (요청) ----------
d.section('sk-ppt', '')

# 나머지(블루프린트·가격·진행) 대신 플레이스 흐름 한 섹션만 남김
d.sub('<span class="eyebrow">Built on Data</span>', '<span class="eyebrow">Why Place?</span>')
d.sub('<p class="l1"><s>벤치마킹</s>이 아니라,</p>', '<p class="l1">맛? 서비스? 별로라서 <s>안</s> 오는 게 아니라,</p>')
d.sub('<h2><em>수 년간의 데이터<svg', '<h2><em>몰라서 못 오는<svg')
d.sub('</svg></em>로 움직입니다.</h2>', '</svg></em> 겁니다.</h2>')
d.sub('<p>릴스 한 편에 들어가는 요소 하나하나를<br>수 년간 쌓아 온 성과 데이터로 결정합니다.</p>',
      '<p>플레이스 1페이지에 노출된다는 건,<br>초역세권 좋은 상권에 단독으로 입점하는 것과 같습니다.</p>')
d.sub('<h3><b>소비자의 극심한 고민</b>을 주제로</h3><p class="ef">채널의 관심도를 올리고</p>',
      '<h3><b>"지역 + 서비스명"</b>을 검색하고</h3><p class="ef">네이버에서 최종 결정을 내리고</p>')
d.sub('<h3><b>사업체 소구점</b>을 스토리로</h3><p class="ef">채널의 궁금증을 유발시키고</p>',
      '<h3><b>1페이지 업체</b>부터 살펴보고</h3><p class="ef">랭킹 높은 곳을 믿을 만한 곳으로 여기고</p>')
d.sub('<h3><b>소비자의 고민</b>을 소구점으로 대변하여</h3><p class="ef">머물러야 하는 이유를 만들고</p>',
      '<h3><b>3곳으로 추려</b> 리뷰와 블로그를 보고</h3><p class="ef">방문할 곳을 정하고</p>')
d.sub('<h3><b>사람들과의 신뢰 관계</b>를 형성합니다.</h3>', '<h3><b>빠른 시일 안에</b> 방문합니다.</h3>')
d.sub('<p class="o1">사람들과의 신뢰를 쌓는 채널 운영,<br><em><span>숏제이밖에 없습니다.</span></em></p><p class="o2">그 <b>전환율의 차이</b>는 여러분들도 아실 겁니다.</p>',
      '<p class="o1">월 검색량 10만 기준,<br><em><span>하루 평균 300명이 들어옵니다.</span></em></p><p class="o2">방문 의사가 분명한 사람들에게 <b>내 매장이 보인다면</b> 어떨까요?</p>')
d.section('sk-ppr', '')
s_ = d.t.index('<section class="sk sk-pproc'); e_ = d.t.index('</section>', s_) + len('</section>')
d.t = d.t[:s_] + d.t[e_:]

# ---------- CTA ----------
d.sub('<a class="sk_btn" href="/consult">', '<a class="sk_btn" href="/Inquiry">', 0)
cta_h2 = re.search(r'<section class="sk sk-cta sec"[^>]*>[\s\S]*?<h2>[\s\S]*?</h2>', d.t).group(0)
d.t = d.t.replace(cta_h2, re.sub(r'<h2>[\s\S]*?</h2>', '<h2>다음 성공 사례의<br><em>주인공</em>은 대표님입니다.</h2>', cta_h2))
btn = re.search(r'<div class="btns">[\s\S]*?</div>', d.t[d.t.index('sk-cta'):]).group(0)
d.sub(btn, '<div class="btns"><a class="sk_btn" href="/Inquiry">무료 상담 신청 →</a><a class="sk_btn ghost" href="/Nsmartplace">플레이스 서비스 보기</a></div>')
d.between('<div class="vzB" aria-hidden="true">', '</div></div>\n  </div>\n</section>', f'''<div class="vzB" aria-hidden="true"><div class="stg">
  <div class="ph pc km-ph"><div class="scr">{phone('20240828/72d4a2a00ea4f.png')}</div></div>
  <div class="nt n1"><i>1</i><div>경주 펜션 28위 → 1위<small>극성수기 작업</small></div></div>
  <div class="nt n2"><i>↗</i><div>월 매출 +5,000만 원<small>플레이스 마케팅 이후</small></div></div>
  <div class="nt n3"><i>✓</i><div>오늘 작업 보고 완료<small>일일 보고</small></div></div>
  <div class="nt n4"><i>↻</i><div>월 25일 유지<small>1~5위 노출</small></div></div>
  <div class="pill"><span class="on">노출</span><span>유지</span><span>매출</span></div>
</div></div>''', False)

extra = '<style>\n' + PHONE_CSS + RANK_CSS + CARD_CSS + '''
.sk-hero.km-ch .km-hst{position:relative;height:520px}
.sk-hero.km-ch .km-hc{position:absolute;width:230px}
.sk-hero.km-ch .km-hc:nth-child(1){left:2%;top:70px;transform:rotate(-6deg)}
.sk-hero.km-ch .km-hc:nth-child(2){left:31%;top:0;z-index:2}
.sk-hero.km-ch .km-hc:nth-child(3){left:60%;top:90px;transform:rotate(6deg)}
.sk .km-rk{position:absolute;left:50%;bottom:-18px;transform:translateX(-50%);z-index:4;display:flex;gap:8px;align-items:center;background:#fff;border-radius:999px;padding:8px 16px;box-shadow:0 12px 28px -10px rgba(8,14,34,.5);font-weight:800;white-space:nowrap}
.sk .km-rk s{color:#9aa3b8;font-size:14px}
.sk .km-rk b{color:#3767E0;font-size:20px}
.sk .km-rk s::after{content:" →";color:#9aa3b8;text-decoration:none;display:inline-block;margin-left:6px}
.sk .km-flt{display:flex;justify-content:center;gap:8px;margin:34px 0 0;flex-wrap:wrap}
.sk .km-flt button{height:44px;padding:0 22px;border-radius:999px;border:1px solid #d7deee;background:#fff;color:#5d6778;font:inherit;font-size:15px;font-weight:700;cursor:pointer}
.sk .km-flt button.on{background:#0b1633;border-color:#0b1633;color:#fff}
.sk .km-tg{text-align:center;margin:14px 0 0;font-size:15px;color:#5d6778;font-weight:600}
.sk .km-flt button:focus-visible{outline:3px solid #8eb0ff;outline-offset:2px}
.sk-pab.km-cases .km-csl{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:40px}
.sk-pab.km-cases .km-cs{display:grid;grid-template-columns:190px 1fr;gap:26px;align-items:center;background:#fff;border:1px solid #e3e8f3;border-radius:22px;padding:22px;text-align:left}
.sk-pab.km-cases .km-cs[hidden]{display:none}
.sk-pab.km-cases .km-ind{font-size:13px;font-weight:700;color:#5d7bd6}
.sk-pab.km-cases .km-ct h3{font-size:24px;margin:6px 0 14px;color:#0b1633}
.sk-pab.km-cases .km-rank{display:flex;align-items:flex-end;gap:12px;flex-wrap:wrap;padding:14px 16px;background:#f3f6fd;border-radius:14px}
.sk-pab.km-cases .km-rank span{display:flex;flex-direction:column;gap:2px}
.sk-pab.km-cases .km-rank small{font-size:12px;color:#7d879e;font-weight:600}
.sk-pab.km-cases .km-rank s{font-size:20px;font-weight:800;color:#9aa3b8}
.sk-pab.km-cases .km-rank b{font-size:26px;font-weight:900;color:#3767E0;line-height:1.1}
.sk-pab.km-cases .km-rank i{font-style:normal;color:#9aa3b8;font-size:20px;padding-bottom:3px}
.sk-pab.km-cases .km-rank .vol{margin-left:auto}
.sk-pab.km-cases .km-rank .vol b{font-size:18px;color:#0b1633}
.sk-pab.km-cases .km-ct p{margin:14px 0 0;font-size:15px;line-height:1.7;color:#4d5872}
.sk-pin.km-sales{background:#0b1633;color:#fff}
.sk-pin.km-sales .km-sh{text-align:center;max-width:720px;margin:0 auto}
.sk-pin.km-sales h2{color:#fff}.sk-pin.km-sales .km-sh p{color:#b8c3dd;margin-top:16px}
.sk-pin.km-sales .km-sg{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:44px}
.sk .km-sf,.sk .km-kf{margin:0;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)}
.sk .km-sf img,.sk .km-kf img{display:block;width:100%;height:auto}
.sk .km-sf figcaption{padding:14px 18px;font-weight:800;color:#0b1633;font-size:16px}
.sk-ppt.km-voice .km-kg{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin-top:44px;align-items:start}
.sk .km-kf figcaption{padding:10px 14px;font-size:13.5px;font-weight:700;color:#4d5872}
@media(max-width:1024px){.sk-pab.km-cases .km-csl{grid-template-columns:1fr}.sk-ppt.km-voice .km-kg{grid-template-columns:repeat(3,1fr)}}
@media(max-width:640px){
.sk-hero.km-ch .km-hst{height:380px;margin-top:20px}.sk-hero.km-ch .km-hc{width:150px}.sk-hero.km-ch .km-hc:nth-child(1){left:0;top:50px}.sk-hero.km-ch .km-hc:nth-child(2){left:calc(50% - 75px)}.sk-hero.km-ch .km-hc:nth-child(3){left:auto;right:0;top:60px}
.sk .km-rk{padding:6px 12px}.sk .km-rk b{font-size:16px}.sk .km-rk s{font-size:12px}
.sk .km-flt{gap:6px;flex-wrap:nowrap;overflow-x:auto;justify-content:safe center;margin-left:-20px;margin-right:-20px;padding:0 16px 4px;scrollbar-width:none}.sk .km-flt::-webkit-scrollbar{display:none}.sk .km-flt button{flex:0 0 auto;height:36px;padding:0 11px;font-size:13px;white-space:nowrap}.sk .km-tg{font-size:13.5px}
.sk-pab.km-cases .km-cs{grid-template-columns:110px 1fr;gap:14px;padding:14px;align-items:start}
.sk-pab.km-cases .km-ct h3{font-size:19px;margin:4px 0 10px}
.sk-pab.km-cases .km-rank{padding:10px 12px;gap:8px}.sk-pab.km-cases .km-rank b{font-size:21px}.sk-pab.km-cases .km-rank .vol{margin-left:0}
.sk-pab.km-cases .km-ct p{grid-column:1/-1;font-size:14px}
.sk-pin.km-sales .km-sg{grid-template-columns:1fr 1fr;gap:12px}.sk .km-sf figcaption{font-size:13.5px;padding:10px 12px}
.sk-ppt.km-voice .km-kg{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin:32px -20px 0;padding:0 20px 8px}
.sk-ppt.km-voice .km-kf{flex:0 0 62%;scroll-snap-align:start}}
</style>
'''
d.sub('<!-- [모바일 보정] PC 영향 없음 -->', extra + '<!-- [모바일 보정] PC 영향 없음 -->')
write('km_cases_code.html', d.t, 'preview_km_cases.html', '케마팅 성공 사례 미리보기')
