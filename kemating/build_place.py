"""네이버 플레이스 페이지 (/Nsmartplace) — 숏제이 풀패키지 페이지 구성 기반"""
import re
from km_lib import *

d = Doc(recolor(load('pkg_code.html')))
d.sub('<!-- 숏제이 서브페이지 (자동 생성) -->', '<!-- 케마팅 네이버 플레이스 페이지 (숏제이 구성 기반, 남색) -->')

# ---------- 히어로 ----------
pro = [s for s in SHOTS if s[2] == 'pro']
d.section('sk-hero', f'''<section class="sk sk-hero">
  <div class="wrap grid">
    <div class="copy reveal">
      <span class="sk_badge"><i></i>네이버 플레이스 마케팅 · BEST</span>
      <h1>플레이스 하나로<br>월 매출<br><em>5,000만 원 상승</em></h1>
      <p><b class="hl2">2,000건이 넘는 성공 사례</b>, 다음 주인공은 여러분입니다.</p>
      <div class="chips"><span>검색 엔진 최적화 SEO 세팅</span><span>어뷰징 없는 순위 작업</span><span>매일 보고하는 작업·성과 리포트</span></div>
    </div>
    <div class="vzA km-vz" aria-hidden="true"><div class="stg">
  <div class="ph"><div class="scr km-scr">{phone(pro[0][0])}</div></div>
  <div class="gl k1"><div class="hd"><span class="lb">키워드 분석</span><small>지역 + 업종</small></div><div class="frs"><div class="fr"><i></i><small>지역 키워드</small></div><div class="fr"><i></i><small>업종 키워드</small></div><div class="fr"><i></i><small>경쟁도</small></div></div></div>
  <div class="gl k4"><div class="hd"><span class="lb">오늘의 작업 보고</span><small>매일</small></div><div class="up"><div><span class="ic"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/></svg></span><span>SEO 세팅<span class="br"></span></span><span class="ok">완료</span></div><div><span class="ic"><svg viewBox="0 0 24 24"><path d="M4 18l5-6 4 3 7-9"/></svg></span><span>순위 리포트<span class="br"></span></span><span class="ok">발송</span></div></div></div>
  <div class="gl k5"><div class="hd"><span class="lb">플레이스 순위</span><small>강남 부동산 전문 변호사</small></div><div class="big km-big">1페이지<small>▲ 상위 노출</small></div><div class="bars"><i style="height:56px"></i><i style="height:44px"></i><i style="height:36px"></i><i style="height:25px"></i><i style="height:17px"></i><i style="height:10px"></i></div><div class="ms"><span>평균 노출<b>7~30일</b></span><span>재계약<b>32곳</b></span></div></div>
</div></div>
  </div>
</section>''')
d.kill_script_after('<section class="sk sk-hero">')   # 숏폼 조회수 숫자 애니메이션 스크립트

# ---------- 서비스란? ----------
d.section('sk-pab', '''<section class="sk sk-pab">
  <div class="wrap">
    <div class="head reveal">
      <span class="eyebrow">What is Place Marketing</span>
      <h2>케마팅 플레이스 마케팅은 <em>뭐가 다를까요?</em></h2>
      <p>네이버 플레이스는 <b>구매 의사가 분명한 소비자</b>에게 우리 매장을 먼저 보여주는 곳입니다.<br>단순한 노출이 아니라, <b>방문과 예약으로 이어지는 구조</b>를 만듭니다.</p>
    </div>
    <div class="cards">
      <div class="c reveal"><span class="n">01</span>
        <div class="ic"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/><path d="M8.5 11h5"/></svg></div>
        <h3>검색 엔진 최적화</h3><p>업장명·업종·대표 키워드·소개글·찾아오는 길까지, 네이버가 좋아하는 구조로 세팅합니다.</p>
        <ul><li>SEO 세팅</li><li>대표 키워드</li><li>소개글</li></ul></div>
      <div class="c reveal"><span class="n">02</span>
        <div class="ic"><svg viewBox="0 0 24 24"><path d="M4 18l5-6 4 3 7-9"/><path d="M15 6h5v5"/></svg></div>
        <h3>어뷰징 없는 순위 작업</h3><p>지역 + 키워드, 타 업체 작업 여부까지 보고 순위를 올립니다. 매장이 다칠 일은 하지 않습니다.</p>
        <ul><li>순위 작업</li><li>경쟁도 분석</li></ul></div>
      <div class="c reveal"><span class="n">03</span>
        <div class="ic"><svg viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="3"/><path d="M9 8h6M9 12h6M9 16h4"/></svg></div>
        <h3>블로그 연동 키워드</h3><p>구매 전환 키워드를 뽑아 블로그와 플레이스를 함께 엮어, 검색한 사람을 매장까지 데려옵니다.</p>
        <ul><li>전환 키워드</li><li>블로그 연동</li></ul></div>
    </div>
    <div class="flow reveal">
      <div class="lb">ONE TEAM, ALL IN ONE<b>분석부터 보고까지 한 팀이</b></div>
      <div class="steps"><span>지역·키워드 분석</span><i>→</i><span>SEO 세팅</span><i>→</i><span>순위 작업</span><i>→</i><span>블로그 연동</span><i>→</i><span class="on">일일 보고</span></div>
    </div>
    <div class="facts">
      <div class="f reveal"><b>2,000건+</b><span>업종 불문 플레이스 성공 사례</span></div>
      <div class="f reveal"><b>32곳</b><span>1년 이상 재계약한 업체</span></div>
      <div class="f reveal"><b>7~30일</b><span>경쟁도별 평균 노출 소요 기간</span></div>
    </div>
  </div>
</section>''')

# ---------- 업종별 사례 (제공 서비스 자리를 포트폴리오로) ----------
def pcard(pp, kk):
    r = RANK_OF.get(kk)
    rb = f'<span class="km-rb"><s>{r[0]}</s> → <b>{r[1]}</b></span>' if r else ''
    return card(pp, kk).replace('</div>', rb + '</div>', 1) if False else f'<div class="km-card">{crop(pp, kk + " 네이버 플레이스 노출 화면")}<span class="km-kw">{kk}</span>{rb}</div>'
def grp(key, title, quote, cards, cols):
    return (f'<div class="km-grp g-{key}"><div class="gh"><h3>{title}</h3><p>“{quote}”</p><span class="sw" aria-hidden="true">옆으로 넘겨 보기 →</span></div>'
            f'<div class="km-grid" style="--c:{cols}">{"".join(cards)}</div></div>')
RC = {}
for g, k, c, h in rank_cards():
    RC.setdefault(g, []).append((k, h))
rc = lambda g, keep=False: [f'<div class="km-card rk">{h}</div>' for k, h in RC.get(g, []) if ('순위 유지' in k) == keep]
pl = lambda names: [pcard(p_, k_) for p_, k_, g_ in SHOTS if k_ in names]
dent_pl = pl(['구로디지털단지역 치과', '구로동 치과'])
law_pl = pl(['강남 부동산 전문 변호사', '부산 도산 변호사', '부산 변호사', '강남 변호사'])
food_pl = [pcard(p_, k_) for p_, k_, g_ in SHOTS if g_ == 'food' and k_ != '여수 이순신 광장 맛집']
stay_pl = [pcard(p_, k_) for p_, k_, g_ in SHOTS if g_ == 'stay']
sport_pl = [pcard(p_, k_) for p_, k_, g_ in SHOTS if g_ == 'sport']
groups_html = (grp('dent', '치과 케이스', '메인 지역 상권 키워드를 잡았습니다.', rc('dent') + dent_pl, 5)
               + grp('law', '변호사 케이스', '소비자들이 우리 업장을 알아야 PR 할 수 있어요.', rc('law') + law_pl, 5)
               + grp('derm', '피부과 케이스', '메인 지역 상권 키워드를 잡았습니다.', rc('derm'), 5)
               + grp('food', '요식업 케이스', '인스타? 유튜브? 비교 불가한 구매 전환율', food_pl, 5)
               + grp('stay', '숙박업 케이스', '시즌기 마케팅 최적화', stay_pl, 5)
               + grp('etc', '기타 케이스', '구매 의사가 명확한 소비자에게 우리 매장을 소개해요', [pcard(p_, k_) for p_, k_, g_ in SHOTS if g_ == 'etc'] + rc('etc'), 5))
d.section('sk-pin', f'''<section class="sk sk-pin km-pf">
  <div class="wrap">
    <div class="reveal km-pfh">
      <span class="eyebrow">Place portfolio</span>
      <h2>업종, 업체 불문한<br><em>플레이스 성공 사례</em></h2>
      <p>검색 화면과 매일 쌓인 순위 기록을 함께 보여드립니다.<br>1년 이상 재계약한 업체 32곳, 2,000건이 넘는 성공 사례.</p>
    </div>
    {groups_html}
    <p class="km-note">실제 네이버 플레이스 검색 화면입니다. 고객사 업체명은 가려 두었습니다.</p>
  </div>
</section>''')

d.t = d.t.replace('<section class="sk sk-ppt', keep_section('#0b1633') + '\n<section class="sk sk-ppt', 1)

# ---------- 역할표 ----------
d.section('sk-ppt', '''<section class="sk sk-ppt">
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">We Run It All</span>
      <p class="pre">대표님은 <b>매장 운영에만</b> 집중해 주세요.</p>
      <h2><em>세팅부터 순위 유지까지</em><br>모든 것을 맡겠습니다.</h2>
    </div>
    <div class="tb reveal">
      <div class="th">단계</div><div class="th">대표님</div><div class="th me">케마팅</div>
      <div class="st">분석</div><div class="you">매장 정보 제공</div><div class="ours">지역·키워드·경쟁 업체 작업 여부 분석</div>
      <div class="st">SEO 세팅</div><div class="you none">없음</div><div class="ours">업장명·업종·대표 키워드·소개글·찾아오는 길 최적화</div>
      <div class="st">순위 작업</div><div class="you none">없음</div><div class="ours">어뷰징 없는 순위 작업, 상위 노출 유지</div>
      <div class="st">블로그 연동</div><div class="you none">없음</div><div class="ours">구매 전환 키워드 추출, 블로그와 플레이스 연동</div>
      <div class="st">리뷰 관리</div><div class="you">고객 응대</div><div class="ours">악성 리뷰 대응과 리뷰 관리 컨설팅</div>
      <div class="st">보고</div><div class="you">성과 확인</div><div class="ours">매일 작업 보고, 매주·매월 성과 보고서</div>
    </div>
  </div>
</section>''')

# ---------- 블루프린트: 손님이 오는 과정 ----------
d.sub('<span class="eyebrow">Built on Data</span>', '<span class="eyebrow">Why Place?</span>')
d.sub('<p class="l1"><s>벤치마킹</s>이 아니라,</p>', '<p class="l1"><s>막연한 노출</s>이 아니라,</p>')
d.sub('<h2><em>수 년간의 데이터<svg', '<h2><em>구매 직전의 소비자<svg')
d.sub('</svg></em>로 움직입니다.</h2>', '</svg></em>를 만납니다.</h2>')
d.sub('<p>릴스 한 편에 들어가는 요소 하나하나를<br>수 년간 쌓아 온 성과 데이터로 결정합니다.</p>',
      '<p>90%의 소비자는 이렇게 우리 매장을 찾아옵니다.<br>그 길목마다 우리 매장이 먼저 보이게 만듭니다.</p>')
d.sub('<h3><b>소비자의 극심한 고민</b>을 주제로</h3><p class="ef">채널의 관심도를 올리고</p>',
      '<h3><b>"지역 + 업종"</b>으로 검색하고</h3><p class="ef">플레이스 1페이지에서 우리 매장을 발견하고</p>')
d.sub('<h3><b>사업체 소구점</b>을 스토리로</h3><p class="ef">채널의 궁금증을 유발시키고</p>',
      '<h3><b>리뷰와 사진</b>으로 비교하고</h3><p class="ef">연동된 블로그 글로 신뢰가 쌓이고</p>')
d.sub('<h3><b>소비자의 고민</b>을 소구점으로 대변하여</h3><p class="ef">머물러야 하는 이유를 만들고</p>',
      '<h3><b>저장·전화·길찾기</b>를 누르고</h3><p class="ef">예약과 방문으로 이어집니다</p>')
d.sub('<h3><b>사람들과의 신뢰 관계</b>를 형성합니다.</h3>', '<h3><b>매출</b>로 돌아옵니다.</h3>')
d.sub('<p class="o1">사람들과의 신뢰를 쌓는 채널 운영,<br><em><span>숏제이밖에 없습니다.</span></em></p><p class="o2">그 <b>전환율의 차이</b>는 여러분들도 아실 겁니다.</p>',
      '<p class="o1">인스타? 유튜브?<br><em><span>비교 불가한 구매 전환율</span></em></p><p class="o2">구매 의사가 명확한 소비자에게 <b>우리 매장을 소개</b>합니다.</p>')

# ---------- 가격 (두 가지 견적 방식, 탭) ----------
plansA = '''<div class="plan reveal"><span class="name">경쟁도 하<em>지역 + 키워드</em></span><span class="desc">평균 7일 노출</span><div class="dc sp" aria-hidden="true">&nbsp;</div><div class="amt">45만<small>원~</small><i>VAT 포함</i></div><span class="note">타 업체 작업 여부에 따라 결정</span><ul><li>검색 엔진 최적화 SEO 세팅</li><li>어뷰징 없는 순위 작업</li><li>일일 보고 체계</li></ul><a class="cta" href="/Inquiry">상담 신청</a></div>
      <div class="plan best reveal"><span class="rib">가장 많이 선택</span><span class="name">경쟁도 중<em>지역 + 키워드</em></span><span class="desc">평균 14일 노출</span><div class="dc sp" aria-hidden="true">&nbsp;</div><div class="amt">65만<small>원~</small><i>VAT 포함</i></div><span class="note">타 업체 작업 여부에 따라 결정</span><ul><li>검색 엔진 최적화 SEO 세팅</li><li>어뷰징 없는 순위 작업</li><li>일일 보고 체계</li></ul><a class="cta" href="/Inquiry">상담 신청 →</a></div>
      <div class="plan reveal"><span class="name">경쟁도 상<em>지역 + 키워드</em></span><span class="desc">평균 30일 노출</span><div class="dc sp" aria-hidden="true">&nbsp;</div><div class="amt">120만<small>원~</small><i>VAT 포함</i></div><span class="note">타 업체 작업 여부에 따라 결정</span><ul><li>검색 엔진 최적화 SEO 세팅</li><li>어뷰징 없는 순위 작업</li><li>일일 보고 체계</li></ul><a class="cta" href="/Inquiry">상담 신청</a></div>'''
plansB = '''<div class="plan reveal"><span class="name">1개월<em>네이버 플레이스 서비스</em></span><span class="desc">처음 시작하는 대표님께</span><div class="dc sp" aria-hidden="true">&nbsp;</div><div class="amt">55만<small>원~</small><i>견적</i></div><span class="note">네이버 SEO 세팅 포함</span><ul><li>네이버 SEO 세팅 (업장명·업종·키워드·소개글·찾아오는 길)</li><li>구매 전환 키워드 추출 · 블로그 연동</li><li>일일 보고 체계</li></ul><a class="cta" href="/Inquiry">상담 신청</a></div>
      <div class="plan best reveal"><span class="rib">고객사 82% 이용</span><span class="name">2개월<em>네이버 플레이스 서비스</em></span><span class="desc">순위가 자리 잡는 기간</span><div class="dc sp" aria-hidden="true">&nbsp;</div><div class="amt">90만<small>원~</small><i>견적</i></div><span class="note">플레이스 로직 컨설팅 포함</span><ul><li>1개월 구성 전체</li><li>플레이스 로직 컨설팅</li><li>최적화 블로그 배포 2건</li><li>악성 리뷰 삭제 3건</li></ul><a class="cta" href="/Inquiry">상담 신청 →</a></div>
      <div class="plan reveal"><span class="name">4개월<em>네이버 플레이스 서비스</em></span><span class="desc">상위 노출을 길게 유지</span><div class="dc sp" aria-hidden="true">&nbsp;</div><div class="amt">190만<small>원~</small><i>견적</i></div><span class="note">플레이스 로직 컨설팅 포함</span><ul><li>1개월 구성 전체</li><li>플레이스 로직 컨설팅</li><li>최적화 블로그 배포 2건</li><li>악성 리뷰 삭제 3건</li></ul><a class="cta" href="/Inquiry">상담 신청</a></div>'''
d.section('sk-ppr', f'''<section class="sk sk-ppr" id="price">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">Pricing</span>
      <p class="l1">케마팅의 <s>진입 장벽</s>은 낮추고,</p>
      <h2>의뢰자가 누려야 할 <em>가치</em>는 높였습니다.</h2>
    </div>
    <div class="ttl reveal"><h3>서비스 가격</h3></div>
    <div class="km-pt" role="tablist" aria-label="견적 방식"><button type="button" class="on" data-t="a" aria-selected="true">경쟁도별 견적</button><button type="button" data-t="b" aria-selected="false">기간별 견적</button></div>
    <div class="grid km-g3" data-p="a">
      <div class="side reveal"><span class="sk-k">Our Promise</span><h4>1~5위 노출 +<br><em>월 25일 유지</em></h4><p>지역과 키워드, 타 업체 작업 여부로<br>경쟁도를 판단해 견적을 드립니다.</p><a class="go" href="/Inquiry">무료 상담 신청 <i>›</i></a></div>
      {plansA}
    </div>
    <div class="grid km-g3" data-p="b" hidden>
      <div class="side reveal"><span class="sk-k">Our Promise</span><h4>필요한 만큼만<br><em>제공합니다.</em></h4><p>제공 서비스는 필요할 때 제공되며,<br>업체마다 견적이 다를 수 있습니다.</p><a class="go" href="/Inquiry">무료 상담 신청 <i>›</i></a></div>
      {plansB}
    </div>
    <p class="fn reveal">* 견적은 키워드별 타 업체 작업 여부로 결정되며, 업체마다 다를 수 있습니다.<br>* 선착순으로 TO가 마감되며, 기존 클라이언트 연장 시에는 신청이 불가할 수 있습니다.</p>
  </div>
</section>
<script>(function(){{var r=document.querySelector('.sk-ppr');if(!r||r.dataset.tab)return;r.dataset.tab=1;var B=r.querySelectorAll('.km-pt button');B.forEach(function(b){{b.addEventListener('click',function(){{B.forEach(function(x){{x.classList.toggle('on',x===b);x.setAttribute('aria-selected',x===b)}});r.querySelectorAll('.km-g3').forEach(function(g){{g.hidden=g.getAttribute('data-p')!==b.getAttribute('data-t')}})}})}})}})();</script>''')

# ---------- 진행 과정 ----------
d.sub('<h2>풀패키지는 <em>이렇게 진행됩니다</em></h2><p>분석부터 채널 운영까지, 숏제이가 모두 맡습니다.</p>',
      '<h2>플레이스 마케팅은 <em>이렇게 진행됩니다</em></h2><p>상담부터 순위 유지까지, 케마팅이 모두 맡습니다.</p>')
steps = [('무료 상담', '매장 상황과 목표를 듣고 경쟁도를 진단합니다.'), ('키워드 분석', '지역·업종 키워드와 타 업체 작업 여부를 분석합니다.'),
         ('견적 · 계약', '경쟁도에 맞춘 견적으로, 무리한 계약은 하지 않습니다.'), ('SEO 세팅', '업장명·키워드·소개글을 최적화합니다.'),
         ('순위 작업', '어뷰징 없이 상위 노출을 만듭니다.'), ('블로그 연동', '전환 키워드로 블로그와 플레이스를 엮습니다.'),
         ('매일 보고 · 유지', '작업과 순위를 매일 보고하고 노출을 유지합니다.')]
s_ = d.t.index('<div class="skf r4">'); e_ = d.t.index('</div></section>', s_)
def sv(i, n):
    h, p_ = steps[i]
    on = ' on2' if i == 6 else ''
    return f'<div class="sv reveal{on}"><span class="no">{i+1:02d}</span><div class="ic"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/></svg></div><h3>{h}</h3><p>{p_}</p></div>'
r4 = '<i class="ar">→</i>'.join(sv(i, 0) for i in range(4)); r3 = '<i class="ar">→</i>'.join(sv(i, 0) for i in range(4, 7))
d.t = d.t[:s_] + f'<div class="skf r4">{r4}</div><div class="skf r3">{r3}</div>\n' + d.t[e_:]

# ---------- CTA ----------
d.sub('<a class="sk_btn" href="/consult">', '<a class="sk_btn" href="/Inquiry">', 0)
cta_h2 = re.search(r'<section class="sk sk-cta sec"[^>]*>[\s\S]*?<h2>[\s\S]*?</h2>', d.t).group(0)
d.t = d.t.replace(cta_h2, re.sub(r'<h2>[\s\S]*?</h2>', '<h2>다음 성공 사례의<br><em>주인공</em>은 여러분입니다.</h2>', cta_h2))
m = re.search(r'<div class="btns">[\s\S]*?</div>', d.t[d.t.index('sk-cta'):]); btn = m.group(0)
d.sub(btn, '<div class="btns"><a class="sk_btn" href="/Inquiry">무료 상담 신청 →</a><a class="sk_btn ghost" href="/31">성공 사례 보기</a></div>')
d.between('<div class="vzB" aria-hidden="true">', '</div></div>\n  </div>\n</section>', f'''<div class="vzB" aria-hidden="true"><div class="stg">
  <div class="ph pc km-ph"><div class="scr">{phone('20261111/afbdd93f16595.png')}</div></div>
  <div class="nt n1"><i>1</i><div>플레이스 1페이지 진입<small>구로디지털단지역 치과</small></div></div>
  <div class="nt n2"><i>↗</i><div>월 매출 +5,000만 원<small>플레이스 마케팅 이후</small></div></div>
  <div class="nt n3"><i>✓</i><div>오늘 작업 보고 완료<small>일일 보고</small></div></div>
  <div class="nt n4"><i>↻</i><div>1년 이상 재계약 32곳<small>케마팅</small></div></div>
  <div class="pill"><span class="on">SEO 세팅</span><span>순위 작업</span><span>일일 보고</span></div>
</div></div>''', False)

# ---------- 케마팅 보정 CSS ----------
extra = RC_ZOOM_JS + '<style>\n' + MOBILE_TPL_CSS + PHONE_CSS + RCARD_CSS + LB_CSS + KEEP_CSS + '.sk .km-card .km-rb{position:absolute;z-index:3;left:50%;bottom:5%;transform:translateX(-50%);white-space:nowrap;font-size:11px;font-weight:700;color:#fff;background:linear-gradient(135deg,#1d3a8f,#0b1633);border-radius:999px;padding:4px 11px;box-shadow:0 6px 14px -6px rgba(0,0,0,.5)}.sk .km-card .km-rb s{color:#93a3cc}.sk .km-card .km-rb b{font-size:12.5px}' + CARD_CSS + '''
.sk-hero .km-vz .ph .scr.km-scr{position:relative;overflow:hidden;background:#fff}
.sk-hero .km-vz .km-big{font-size:30px!important;letter-spacing:-.03em}
.sk-pin.km-pf{background:#0b1633;color:#fff}
.sk-pin.km-pf .km-pfh{text-align:center;max-width:720px;margin:0 auto}
.sk-pin.km-pf .km-pfh h2{color:#fff}
.sk-pin.km-pf .km-pfh p{color:#b8c3dd;margin-top:16px}
.sk .km-pt button{height:44px;padding:0 22px;border-radius:999px;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.04);color:#c9d3ec;font:inherit;font-size:15px;font-weight:700;cursor:pointer;transition:background .2s,color .2s}
.sk .km-pt button:focus-visible{outline:3px solid #8eb0ff;outline-offset:2px}
.sk-pin.km-pf .km-grp{margin-top:64px}
.sk-pin.km-pf .gh{display:flex;align-items:baseline;gap:16px;flex-wrap:wrap;padding-bottom:16px;margin-bottom:22px;border-bottom:1px solid rgba(255,255,255,.12)}
.sk-pin.km-pf .gh h3{margin:0;font-size:24px;font-weight:800;color:#fff;letter-spacing:-.02em}
.sk-pin.km-pf .gh p{margin:0;font-size:15.5px;color:#9fb0d8;font-weight:500}
.sk-pin.km-pf .gh .sw{display:none;font-size:12.5px;font-weight:700;color:#8eb0ff}
.sk-pin.km-pf .km-grid{display:flex;flex-wrap:wrap;justify-content:center;gap:18px}
.sk-pin.km-pf .km-grid>.km-card{flex:0 0 calc((100% - 72px)/5);box-sizing:border-box}
.sk-pin.km-pf .km-pair{display:grid;grid-template-columns:3fr 2fr;gap:18px}
.sk-pin.km-pf .km-pair .g-sport .km-grid{grid-template-columns:repeat(2,1fr)}
.sk-pin.km-pf .km-note{text-align:center;font-size:13.5px;color:#8f9cbc;margin-top:26px}
.sk-ppr .km-pt{display:flex;justify-content:center;gap:8px;margin:6px 0 26px}
.sk-ppr .km-pt button{border-color:#d7deee;background:#fff;color:#5d6778}
.sk-ppr .km-pt button.on{background:#0b1633;border-color:#0b1633;color:#fff}
.sk-ppr .grid.km-g3{grid-template-columns:1.05fr 1fr 1fr 1fr!important}
.sk-ppr .grid.km-g3[hidden]{display:none!important}
.sk-cta .vzB .km-ph .scr{position:relative;background:#fff;overflow:hidden}
@media(max-width:1024px){.sk-pin.km-pf .km-grid>.km-card{flex-basis:calc((100% - 36px)/3)}.sk-pin.km-pf .km-pair{grid-template-columns:1fr}.sk-pin.km-pf .km-pair .g-sport .km-grid{grid-template-columns:repeat(3,1fr)}.sk-ppr .grid.km-g3{grid-template-columns:1fr 1fr!important}.sk-ppr .grid.km-g3 .side{grid-column:1/-1}}
@media(max-width:640px){.sk-pin.km-pf .km-grid{gap:12px;flex-wrap:nowrap;justify-content:flex-start;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -20px;padding:2px 20px 10px;scrollbar-width:none}.sk-pin.km-pf .km-grid::-webkit-scrollbar{display:none}.sk-pin.km-pf .km-grid>.km-card{flex:0 0 66%;scroll-snap-align:center}.sk-pin.km-pf .gh .sw{display:inline-block}.sk-pin.km-pf .km-grp{margin-top:44px}.sk-pin.km-pf .gh{gap:6px;flex-direction:column;align-items:flex-start}.sk-pin.km-pf .gh h3{font-size:20px}.sk-pin.km-pf .gh p{font-size:14px}.sk-ppr .grid.km-g3{grid-template-columns:1fr!important}.sk .km-pt button{height:38px;padding:0 14px;font-size:13.5px;white-space:nowrap}}
</style>
'''
d.sub('<!-- [모바일 보정] PC 영향 없음 -->', extra + '<!-- [모바일 보정] PC 영향 없음 -->')
write('km_place_code.html', d.t, 'preview_km_place.html', '케마팅 네이버 플레이스 미리보기')
