"""숏제이 메인(home_code.html)의 구성 요소를 그대로 가져와 남색으로 바꾸고 케마팅 내용으로 교체한다."""
import re, colorsys

SRC = '/home/claude/shortsketing-videos/home_code.html'
OUT = '/home/claude/shortsketing-videos/kemating/km2_home_code.html'
t = open(SRC, encoding='utf-8').read()
lines = t.split('\n')
I = 'https://cdn.imweb.me/thumbnail/'

# 플레이스 캡처의 실제 화면 영역(흰/투명 여백과 그림자 제외) — 픽셀 분석값
CROP = {"20240828/41175095e20c7":[1280,1963,120,1160,26,1962],"20250120/b9dd3f53bcec7":[1200,1500,230,968,48,1452],"20240828/8cb8b8bcab0b0":[1280,1963,108,1170,20,1962],"20240828/537193b608bf3":[1280,1963,106,1174,42,1962],"20240828/be659f36763a0":[1280,1963,102,1176,40,1952],"20240828/85716fc31157b":[1280,1963,120,1160,40,1952],"20240828/e54746d3c9307":[1280,1963,108,1170,30,1932],"20240828/72d4a2a00ea4f":[1280,1963,106,1174,32,1930],"20240828/2e624d2b98fbb":[1280,1963,72,1206,42,1920],"20240829/831463407904c":[1200,1500,84,1114,54,1476],"20240828/5b907ea62fa77":[1200,1400,52,1148,72,1358],"20240828/a7d99d38f2ae6":[1200,1400,4,1194,70,1354],"20261111/0ad2e6133f823":[1200,1500,120,1080,68,1432],"20261111/131a93663c7c9":[1200,1500,116,1082,70,1428],"20261111/1a7b02bd0db78":[1200,1500,116,1082,60,1438],"20261111/393ecae86795c":[1200,1500,116,1082,86,1414],"20261111/7f65da8894b99":[1200,1500,102,1098,76,1424],"20261111/afbdd93f16595":[1200,1500,120,1080,64,1434],"20261111/c01c9741f097b":[1200,1500,108,1092,76,1424],"20261111/dae59fccf26ea":[1200,1500,116,1082,56,1444]}
def crop(path, alt=''):
    key = path.rsplit('.', 1)[0]
    W, H, x0, x1, y0, y1 = CROP[key]
    W0 = W; ins = 30 if (W == 1280 or key.startswith('20240828/5') or key.startswith('20240828/a')) else 8
    x0 += ins; x1 -= ins; y0 += ins; y1 -= ins
    w = (x1 - x0 + 1) / W; h = (y1 - y0 + 1) / H
    return (f'<img class="km-cr" src="{I}{path}" alt="{alt}" loading="lazy" decoding="async" '
            f'style="width:{100/w:.3f}%;left:{-100*x0/W/w:.3f}%;top:0;transform:translateY({-100*y0/H:.3f}%)">')

def cut(a, b):
    """1부터 세는 줄 번호 a..b(포함)를 지운다 — 원본 줄 기준으로 미리 표시만 해 둔다."""
    for i in range(a - 1, b):
        lines[i] = None

# 쓰지 않는 섹션: 인사이트(css+html 567~629), 세로 영상 포트폴리오(630~682)
cut(567, 682)
t = '\n'.join(l for l in lines if l is not None)

# 영상 미리보기 스크립트(케마팅은 영상이 없음)
s = t.index('<script>(function(){if(window.__skVidInit)')
e = t.index('</script>', s) + len('</script>')
t = t[:s] + t[e:]

# ---------- 색 바꾸기: 청록 → 남색 ----------
def shift(r, g, b):
    h, l, s_ = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    hd = h * 360
    if 150 <= hd <= 205 and s_ > 0.08:
        h = 224 / 360
        s_ = min(1, s_ * 1.15)
        r2, g2, b2 = colorsys.hls_to_rgb(h, l, s_)
        return round(r2 * 255), round(g2 * 255), round(b2 * 255)
    return r, g, b

def hexrep(m):
    v = m.group(1)
    if len(v) == 3:
        v = ''.join(c * 2 for c in v)
    r, g, b = int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16)
    r2, g2, b2 = shift(r, g, b)
    return '#%02x%02x%02x' % (r2, g2, b2)

t = re.sub(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-zA-Z])', hexrep, t)

def rgbrep(m):
    r, g, b = int(m.group(2)), int(m.group(3)), int(m.group(4))
    r2, g2, b2 = shift(r, g, b)
    return '%s(%d,%d,%d%s' % (m.group(1), r2, g2, b2, m.group(5))
t = re.sub(r'(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(,[^)]*\)|\))', rgbrep, t)
t = t.replace('--glow:42,133,128', '--glow:%d,%d,%d' % shift(42, 133, 128))

def sub(old, new, count=1):
    global t
    n = t.count(old)
    assert n >= 1, ('없음', old[:80])
    t = t.replace(old, new, count if count else n)

def between(start, end, new, include_end=True):
    global t
    s = t.index(start)
    e = t.index(end, s) + (len(end) if include_end else 0)
    t = t[:s] + new + t[e:]

sub('<!-- 숏제이 홈페이지 (자동 생성) -->', '<!-- 케마팅 메인 (숏제이 구성 요소 기반, 남색) -->')

# ---------- 1. 히어로 ----------
shots = [
    ('20261111/131a93663c7c9.png', '강남 부동산 전문 변호사', 'pro'),
    ('20240828/537193b608bf3.png', '노원역 맛집', 'food'),
    ('20261111/c01c9741f097b.png', '신논현역 한의원', 'pro'),
    ('20250120/b9dd3f53bcec7.png', '이태원 맛집', 'food'),
    ('20261111/afbdd93f16595.png', '구로디지털단지역 치과', 'pro'),
    ('20240828/8cb8b8bcab0b0.png', '성수 술집', 'food'),
    ('20261111/dae59fccf26ea.png', '부산 도산 변호사', 'pro'),
    ('20240828/72d4a2a00ea4f.png', '경주 펜션', 'stay'),
    ('20240828/5b907ea62fa77.png', '연산역 한의원', 'pro'),
    ('20240828/41175095e20c7.png', '순천 정식 맛집', 'food'),
    ('20261111/0ad2e6133f823.png', '구로동 치과', 'pro'),
    ('20240828/85716fc31157b.png', '여수 이순신 광장 맛집', 'food'),
    ('20261111/393ecae86795c.png', '부산 변호사', 'pro'),
    ('20240828/e54746d3c9307.png', '감포 풀빌라', 'stay'),
    ('20261111/1a7b02bd0db78.png', '강남 변호사', 'pro'),
    ('20240828/be659f36763a0.png', '여수 카페', 'food'),
    ('20261111/7f65da8894b99.png', '신논현 한의원', 'pro'),
    ('20240828/2e624d2b98fbb.png', '감포 펜션', 'stay'),
    ('20240828/a7d99d38f2ae6.png', '연제구 한의원', 'pro'),
    ('20240829/831463407904c.png', '분당 필라테스', 'sport'),
]
import sys as _s0; _s0.path.insert(0, '/home/claude/shortsketing-videos/kemating')
import km_lib as _k0
for _p, _k, _g, _c in _k0._NEW:
    CROP[_p.rsplit('.', 1)[0]] = _c
    shots.append((_p, _k, 'sport' if '필라테스' in _k else ('pro' if '한의원' in _k else _g)))
pf = ''.join(
    f'<div class="pf" data-km="1">{crop(p, k + " 네이버 플레이스 노출 화면")}<span class="vw">{k}</span></div>'
    for p, k, g in shots[:12])
between('<section class="sk sk-hero hvE">', '</section>', f'''<section class="sk sk-hero hvE">
  <div class="bgx" aria-hidden="true"><span class="dt"></span><span class="gl"></span></div>
  <div class="wrap grid">
    <div class="copy">
      <h1>담당 업체 108곳, <br class="mbr">작업 건수 5,000+<br><em>네이버 플레이스 마케팅 전문 업체</em></h1>
      <p>비교 불가한 압도적 성공 사례부터 확인하세요</p>
      <div class="chips"><span>네이버 플레이스</span><span>브랜드 블로그</span></div>
    </div>
  </div>
  <div class="cf">{pf}</div>
</section>''')

# ---------- 2. 문제(피드 스테이지) ----------
sub('data-text="숏폼 마케팅?"', 'data-text="네이버 마케팅?"')
sub('<p class="sk_lead">복사 붙여 넣기 형식의 영상,<br>눈으로 보고, 직접 겪어본 분들이 태반입니다.</p>',
    '<p class="sk_lead">노출은 되는데 매출은 그대로인 광고,<br>직접 겪어본 분들이 태반입니다.</p>')
sub('<span class="copy">COPY</span><div class="sub">요즘 <i>이거</i> 모르면<br>손해입니다</div>',
    '<span class="copy">광고</span><div class="sub">지금 <i>이 가격</i>에<br>만나보세요</div>', 0)
sub('<span class="views">▶ <span class="sk-pc-views">1,284,392</span></span>',
    '<span class="views">노출 <span class="sk-pc-views">1,284,392</span></span>')
between('<div class="bub b1">', '</div></div>\n      <div class="bub b2">',
        '<div class="bub b1"><div class="in"><span class="x">✕</span><div class="ic">AD</div><small>PROBLEM 01</small><h3>광고성, 상업성으로 인식됩니다</h3><p>99%가 하는 뻔한 광고가 아니라, 말로써 설득할 수 있어야 합니다.</p></div></div>\n      <div class="bub b2">', True)
between('<div class="bub b2">', '</div></div>\n      <div class="bub b3">',
        '<div class="bub b2"><div class="in"><span class="x">✕</span><div class="ic">?</div><small>PROBLEM 02</small><h3>구매 전환이 일어나는 구간을 모릅니다</h3><p>타깃 분석, 매체 이해도, 콘텐츠 기획. 세 가지를 갖춰야 전환이 오릅니다.</p></div></div>\n      <div class="bub b3">', True)
between('<div class="bub b3">', '</div></div>\n    </div>',
        '<div class="bub b3"><div class="in"><span class="x">✕</span><div class="ic">◎</div><small>PROBLEM 03</small><h3>노출에만 집착합니다</h3><p>1,000명 중 1명이 사는 걸 100만 명에게 보여주려는 셈입니다.</p></div></div>\n    </div>', True)
sub('<h3 class="main">여러분들과 같은 상황에서<br><span class="sk_mark"><span class="acc">매출이 오른</span> 실제 사례</span>를 봐주세요.</h3>',
    '<h3 class="main">노출이 아니라<br><span class="sk_mark"><span class="acc">구매 전환</span>을 설계해야</span> 합니다.</h3>')
sub('<p class="pre">사라진 <span class="vanish">브랜드의 정체성</span></p>',
    '<p class="pre">사라진 <span class="vanish">구매 전환</span></p>')

# ---------- 3. 매출 증빙(블루프린트) ----------
sub('<span class="eyebrow">Why Short-J?</span>', '<span class="eyebrow">Why Kemating?</span>')
sub('<p class="l1">숏제이는 <s>영상을 찍어내는 외주사</s>가 아니라,</p>',
    '<p class="l1">케마팅은 <s>노출만 잡는 대행사</s>가 아니라,</p>')
sub('<h2 class="fly"><span class="acc">매출 구조<svg', '<h2 class="fly"><span class="acc">매출을 올려주는<svg')
sub('</svg></span>를 설계하는 팀입니다.</h2>', '</svg></span> 회사입니다.</h2>')
# L 브랜드·S 업체 사례는 케마팅 자료가 아니므로 탭·패널에서 뺀다
cx_s = t.index('<div class="cx reveal">')
cx_e = t.index('<div class="cx-lb"', cx_s)
cx = t[cx_s:cx_e]
tabs = re.findall(r'<button type="button" class="cx-tab[^>]*>.*?</button>', cx)
panes = re.findall(r'<div class="cx-pane.*?(?=<div class="cx-pane|<p class="cx-note">)', cx)
assert len(tabs) == 6 and len(panes) == 6, (len(tabs), len(panes))
keep = [i for i, tb in enumerate(tabs) if not re.search(r'<b>(L 브랜드|S 업체)</b>', tb)]
nt = ''.join(tabs[i] for i in keep)
np_ = ''.join(panes[i] for i in keep)
nt = nt.replace('class="cx-tab"', 'class="cx-tab"', 1)
nt = re.sub(r'class="cx-tab( on)?"( role="tab" aria-selected="(true|false)")', 'class="cx-tab"\\2', nt)
nt = nt.replace('class="cx-tab" role="tab" aria-selected="false"', 'class="cx-tab on" role="tab" aria-selected="true"', 1)
nt = nt.replace('class="cx-tab" role="tab" aria-selected="true"', 'class="cx-tab on" role="tab" aria-selected="true"', 1)
np_ = re.sub(r'<div class="cx-pane( on)?"', '<div class="cx-pane"', np_)
np_ = np_.replace('<div class="cx-pane"', '<div class="cx-pane on"', 1)
tabs_s = cx.index(tabs[0]); tabs_e = cx.index(tabs[-1]) + len(tabs[-1])
cx2 = cx[:tabs_s] + nt + cx[tabs_e:]
p_s = cx2.index(panes[0]); p_e = cx2.index('<p class="cx-note">')
cx2 = cx2[:p_s] + np_ + cx2[p_e:]
t = t[:cx_s] + cx2 + t[cx_e:]
sub('<span class="pill">조회수</span><span class="op">+</span><span class="pill b">매출 전환 구조 설계</span>',
    '<span class="pill">노출</span><span class="op">+</span><span class="pill b">구매 전환 설계</span>')
sub('<span class="wd" style="--d:.65s">숏폼을</span>', '<span class="wd" style="--d:.65s">마케팅을</span>')

# ---------- 4. 플레이스 포트폴리오(커버플로우 + 업종 필터) ----------
import sys as _sys; _sys.path.insert(0, '/home/claude/shortsketing-videos/kemating')
import km_lib as _kl
def _grp(k, g):
    if '한의원' in k or '필라테스' in k:
        return 'etc'
    if g == 'pro':
        return 'dent' if '치과' in k else 'law'
    return g
_place = []
for p, k, g in shots:
    r = _kl.RANK_OF.get(k)
    cap = f'네이버 플레이스 1페이지 · {r[0]} → {r[1]}' if r else '네이버 플레이스 1페이지 노출 키워드'
    _place.append((_grp(k, g), k, cap, f'{crop(p, k + " 네이버 플레이스 노출 화면")}<span class="v">{k}</span>', 'pl'))
_rank = [(g, k, c, h, 'rk') for g, k, c, h in _kl.rank_cards()]
_items = []
for _g in ('dent', 'law', 'derm', 'food', 'stay', 'etc'):   # 업종마다 순위표 먼저, 그다음 검색 화면
    _items += [x for x in _rank if x[0] == _g] + [x for x in _place if x[0] == _g]
reels = ''.join(f'<div class="reel {kind}" data-km="1" data-g="{g}" data-k="{k}" data-r="{c}">{h}</div>' for g, k, c, h, kind in _items)
s_ = t.index('<section class="sk sk-ra sec">')
e_ = t.index('</script>', t.index('</section>', s_)) + len('</script>')
t = t[:s_] + f'''<section class="sk sk-ra sec" id="place">
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Place portfolio</span>
      <h2 class="sk_h2">누적 작업 건수 3,000+<br><span class="hl">비교 불가한 레퍼런스부터 확인하세요</span></h2>
      <p class="sk_lead">검색하는 그 순간, 우리 매장이 먼저 보입니다.</p>
    </div>
    <div class="km-flt" role="tablist" aria-label="업종별로 보기"><button type="button" class="on" data-f="dent" data-t="“메인 지역 상권 키워드를 잡았습니다.”" aria-selected="true">치과</button><button type="button" data-f="law" data-t="“소비자들이 우리 업장을 알아야 PR 할 수 있어요.”" aria-selected="false">변호사</button><button type="button" data-f="derm" data-t="“메인 지역 상권 키워드를 잡았습니다.”" aria-selected="false">피부과</button><button type="button" data-f="food" data-t="“인스타? 유튜브? 비교 불가한 구매 전환율”" aria-selected="false">요식업</button><button type="button" data-f="stay" data-t="“시즌기 마케팅 최적화”" aria-selected="false">숙박업</button><button type="button" data-f="etc" data-t="“구매 의사가 명확한 소비자에게 우리 매장을 소개해요”" aria-selected="false">기타</button></div>
    <p class="km-tg" aria-live="polite">“메인 지역 상권 키워드를 잡았습니다.”</p>
    <div class="stage">
      {reels}
      <button class="nav p" aria-label="이전">←</button><button class="nav n" aria-label="다음">→</button>
    </div>
    <div class="big"><span class="cnt km-kw">강남 부동산 전문 변호사</span></div>
    <p class="cap km-cap">네이버 플레이스 1페이지 노출 키워드</p>
    <div class="dots"></div>
  </div>
</section>
<script>(function(){{var root=document.querySelector('.sk-ra');if(!root||root.dataset.init)return;root.dataset.init=1;
var ALL=[].slice.call(root.querySelectorAll('.reel')),R=ALL.slice(),cur=0,dots=root.querySelector('.dots'),cnt=root.querySelector('.cnt'),timer,run=false;
function build(){{dots.innerHTML='';R.forEach(function(r,i){{var d=document.createElement('i');d.onclick=function(){{go(i)}};dots.appendChild(d)}})}}
ALL.forEach(function(r){{r.onclick=function(){{var i=R.indexOf(r);if(i>-1)go(i)}}}});
function lay(){{var N=R.length,w=window.innerWidth<768?168:230;ALL.forEach(function(r){{if(R.indexOf(r)<0){{r.style.opacity=0;r.style.visibility='hidden';r.style.transform='translate3d(0,40px,0) scale(.6)'}}}});
R.forEach(function(r,i){{var o=((i-cur)%N+N+Math.floor(N/2))%N-Math.floor(N/2),a=Math.abs(o);
r.style.transform='translate3d('+(o*w)+'px,'+(a*14)+'px,0) scale('+(1-a*.12)+')';r.style.opacity=a>2?0:1-a*.2;r.style.visibility=a>2?'hidden':'visible';r.style.zIndex=10-a;r.classList.toggle('cur',i===cur)}});
[].forEach.call(dots.children,function(d,i){{d.classList.toggle('on',i===cur)}});cnt.textContent=R[cur]?R[cur].getAttribute('data-k'):'';var cp=root.querySelector('.km-cap');if(cp&&R[cur])cp.textContent=R[cur].getAttribute('data-r')}}
function go(i){{cur=(i+R.length)%R.length;lay();restart()}}
function restart(){{clearInterval(timer);if(run)timer=setInterval(function(){{cur=(cur+1)%R.length;lay()}},2800)}}
root.querySelector('.nav.p').onclick=function(){{go(cur-1)}};root.querySelector('.nav.n').onclick=function(){{go(cur+1)}};
root.querySelectorAll('.km-flt button').forEach(function(b){{b.onclick=function(){{root.querySelectorAll('.km-flt button').forEach(function(x){{x.classList.toggle('on',x===b);x.setAttribute('aria-selected',x===b)}});root.querySelector('.km-tg').textContent=b.getAttribute('data-t');var f=b.getAttribute('data-f');R=ALL.filter(function(r){{return f==='all'||r.getAttribute('data-g')===f}});cur=0;build();lay();restart()}}}});
var f0=root.querySelector('.km-flt .on');if(f0){{R=ALL.filter(function(r){{return r.getAttribute('data-g')===f0.getAttribute('data-f')}})}}build();lay();window.addEventListener('resize',lay);
if('IntersectionObserver' in window){{new IntersectionObserver(function(es){{es.forEach(function(e){{run=e.isIntersecting;restart()}})}},{{threshold:.3}}).observe(root)}}else{{run=true;restart()}}
}})();</script>''' + t[e_:]

# ---------- 5. 일하는 방식 + 비교표 ----------
sub('<div class="qel qc"><p><span class="mk">“</span>숏제이는 뭐가 다르냐고요<span class="q">?</span><span class="mk">”</span></p></div>',
    '<div class="qel qc"><p><span class="mk">“</span>케마팅은 뭐가 다르냐고요<span class="q">?</span><span class="mk">”</span></p></div>')
sub('<h2 class="sk_h2 main">사람들이 머물러야 하는 이유를<br><b>즉각 답할 수 있는 채널</b>을 운영합니다.</h2>',
    '<h2 class="sk_h2 main">노출이 아니라<br><b>구매 전환</b>에 집착합니다.</h2>')
between('<div class="phone"><div class="bub">STEP 01 · UNDERSTAND</div>', '</div></div>',
        '<div class="phone"><div class="bub">STEP 01 · ANALYZE</div><div class="cap"><span class="on">지금 마케팅의<br><em>승패 원인</em>부터<br>분석합니다.</span><span>소비자가<br><em>사야 하는 이유</em>를<br>찾아냅니다.</span><span>네이버 로직으로<br><em>구매 의사가 분명한</em><br>사람에게 보입니다.</span><span>매일, 매주, 매월<br><em>모든 것을</em><br>보고드립니다.</span></div></div>')
between('<div class="step s1 reveal">', '</div>\n        </div>\n      </div>',
        '''<div class="step s1 reveal"><small>STEP 01 · ANALYZE</small><h3>시장과 타깃층, 경쟁사를 분석합니다.</h3><p>계약 전, 현재 마케팅 전략의 승패 원인을 분석해 해결 방안부터 제시합니다.</p></div>
          <div class="step s2 reveal"><small>STEP 02 · CONTENT</small><h3>셀링 포인트를 뽑아 콘텐츠를 기획합니다.</h3><p>업체의 철학과 소비자의 고민을 엮어, 구매로 이어지는 내부 콘텐츠를 만듭니다.</p></div>
          <div class="step s3 reveal"><small>STEP 03 · EXPOSURE</small><h3>네이버 로직을 기반으로 노출을 잡습니다.</h3><ul><li>검색 엔진 최적화 SEO 세팅</li><li>어뷰징 없는 순위 작업</li><li>플레이스와 블로그를 잇는 키워드 설계</li></ul></div>
          <div class="step s4 reveal"><small>STEP 04 · REPORT</small><h3>귀찮을 정도로 보고드립니다.</h3><p>매일 작업과 성과를, 매주와 매월 보고서를 드립니다.<br>비즈니스 매너는 서비스업의 기본입니다.</p></div>''', False)
sub("var NAMES=['STEP 01 · UNDERSTAND','STEP 02 · STORY','STEP 03 · CONTENT','STEP 04 · HUMAN']",
    "var NAMES=['STEP 01 · ANALYZE','STEP 02 · CONTENT','STEP 03 · EXPOSURE','STEP 04 · REPORT']")
ck = '<svg class="ck" viewBox="0 0 28 28"><circle cx="14" cy="14" r="14"/><path d="M8 14.5l4 4 8-8.5"/></svg>'
between('<div class="tbl reveal">', '\n    </div>\n    \n    <div class="sk_close">', f'''<div class="tbl reveal">
      <div class="col lab"><div class="cell h">비교 항목</div><div class="cell">마케팅 방식</div><div class="cell">서비스 구성</div><div class="cell">성과 증명</div><div class="cell">보고 체계</div></div>
      <div class="col oth"><div class="cell h">일반 광고 대행사</div><div class="cell"><i>✕</i>노출만 잡는 단순 대행</div><div class="cell"><i>✕</i>여러 서비스를 묶어 객단가 올리기</div><div class="cell"><i>✕</i>그럴싸한 카톡 내역, 블로그 노출 캡처</div><div class="cell"><i>✕</i>진행 상황을 알 수 없는 깜깜이 운영</div></div>
      <div class="col me"><span class="sk_badge">Kemating</span><div class="cell h"><p>케마팅</p></div>
        <div class="cell">{ck}<div class="tx"><b>대행이 아니라<br>마케팅을 잘합니다.</b><em>타깃 분석 → 콘텐츠 기획 → 네이버 로직 기반 노출, 세 단계로 전환을 끌어올립니다.</em></div></div>
        <div class="cell">{ck}<div class="tx"><b>가장 잘하는 두 가지만 합니다.</b><em>실제 성공 사례가 있는 네이버 플레이스와 브랜드 블로그로만 함께합니다.</em></div></div>
        <div class="cell">{ck}<div class="tx"><b>실제 매출 자료로 얘기합니다.</b><em>병원·학원·요식업부터 변호사·세무사까지, 고객사의 매출 증대 자료로 증명합니다.</em></div></div>
        <div class="cell">{ck}<div class="tx"><b>매일·매주·매월 보고드립니다.</b><em>회사의 파트너사로서, 작업과 성과의 모든 것을 투명하게 공유합니다.</em></div></div>
      </div>
    </div>
    \n    <div class="sk_close">''')
sub('<h3><span class="fly">영상 한 편을 <br class="mbr"><span class="acc">브랜드의 스토리</span>로.</span><br><span class="ln2">사람들이 <b>먼저 찾는 채널</b>로 성장시킵니다.</span></h3>',
    '<h3><span class="fly">노출 한 번을 <br class="mbr"><span class="acc">매출</span>로.</span><br><span class="ln2">경쟁사와 <b>걷잡을 수 없는 벽</b>을 세웁니다.</span></h3>')

# ---------- 6. 고객사 로고 ----------
L = ['20241007/f152a5d287c58.png', '20241008/c8dd5604db3da.png', '20241121/161b6dd1e6230.png', '20241121/e6be47ec849d6.png', '20241007/462a1edffee0f.png', '20241007/0b7f3722a186b.png', '20241007/75be9e35a94b9.png', '20241007/7dac49fae7f02.png', '20241007/85913da4efb08.png', '20241121/13aa4ecf4c3a0.png', '20241007/803fb7f7b9325.png', '20241007/c0084253f45af.png', '20241007/56120c36911de.png', '20241007/97987150fd7f0.png', '20241007/f54436ebf7419.png', '20241121/ad1789c490fc5.png', '20241007/b6f5483f0d217.png', '20241008/78d11c896836f.png', '20241007/dd56ad9aa01f0.png', '20241007/c357569079a22.png', '20241007/cd305ede49209.png', '20241007/373adc11c83d9.png', '20241007/77a08033cbe89.png', '20241007/33133be3d716b.png', '20241007/4ca6216006424.png']
def row(items):
    one = ''.join(f'<div class="logo lx"><img src="{I}{s}" alt="" decoding="async"></div>' for s in items)
    return one + '\n      ' + one
rows = [L[0:9], L[9:17], L[17:25]]
s = t.index('<div class="rows">'); e = t.index('<div class="results">', s)
t = t[:s] + f'''<div class="rows">
    <div class="r1"><div class="track" style="animation-duration:70s">
      {row(rows[0])}
    </div></div>
    <div class="r2"><div class="track" style="animation-duration:64s">
      {row(rows[1])}
    </div></div>
    <div class="r3"><div class="track" style="animation-duration:72s">
      {row(rows[2])}
    </div></div>
  </div>
  ''' + t[e:]
# 숏제이 고객 후기 문구 대신 카톡 대화 캡처
s = t.index('<div class="results">'); e = t.index('</section>', s)
kakao = [('20240226/44df1582ee66d.jpg', '블로그 문의 건수 보고'), ('20240226/13d510d234532.jpg', '문의가 늘었다는 소식'),
         ('20240829/71dd45399b518.jpg', '플레이스 순위 보고'), ('20240226/4331bbb03ce67.jpg', '성과 공유'),
         ('20240829/a9ec5e67f6400.png', '순위 변화 공유')]
fig = ''.join(f'<figure class="km-kt"><img src="{I}{p}" alt="고객사와 나눈 카카오톡 대화 - {c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for p, c in kakao)
t = t[:s] + t[e:]
sub('<span class="eyebrow">Clients</span>\n    <p class="pre">저희와 함께한 소중한 인연들의 공통된 목소리</p>\n    <h2 class="sk_h2">숏제이는 <span class="acc">결과</span>를 만드는 곳.</h2>',
    '<span class="eyebrow">Clients</span>\n    <p class="pre">병원·학원·요식업부터 변호사·세무사까지</p>\n    <h2 class="sk_h2">케마팅은 <span class="acc">매출</span>을 만드는 곳.</h2>')

# ---------- 7. 대표 편지 ----------
sub('<h2 class="sk_h2">하지만,<br>아직 <span class="acc">망설여지시나요?</span></h2>',
    '<h2 class="sk_h2">여기는 뭐 하는 곳이야?<br><span class="acc">믿을 만한 업체인가?</span></h2>')
sub('<span class="t">정말 매출이 오를까?</span>', '<span class="t">여기는 뭐 하는 곳이야?</span>')
sub('<span class="t">우리 사업체에 대한 이해도가 있을까?</span>', '<span class="t">믿을 만한 업체인가?</span>')
sub('<span class="t">기본적인 비즈니스 매너는 지킬까?</span>', '<span class="t">정말 매출이 오를까?</span>')
between('<h3>저희 어머니께서도 사업을 하셨고,', '<div class="sign">숏제이 대표 김준상</div>',
        '''<h3>대한민국에 깔린 수많은 광고 대행사 중,<br>저희는 다르다는 확신이 있습니다.</h3>
      <p class="qt">"고객사의 매출 증대 자료가 그 무엇보다 확실한 가치 입증일 텐데,<br>왜 이를 제시하지 못할까?"<span class="qg"></span>저는 의문이 들 수밖에 없었습니다.</p>
      <p class="dv" aria-hidden="true"></p>
      <p>블로그 마케팅, 파워링크 광고, 유튜브 영상 기획까지<br>다양한 매체에서 마케팅을 해왔습니다.</p><p>그 덕에 어떤 방법이 고객사의 매출에<br>가장 확실하게 기여하는지 알 수 있었습니다.</p><p>서비스를 묶어 객단가를 높였다면 더 큰 이익을 봤겠지만,<br>여러분이 원하는 건 단순한 노출이 아니라는 걸 압니다.</p><p>그래서 가장 잘하는 방법으로, 지불한 비용 이상을 돌려드리는<br>네이버 플레이스와 브랜드 블로그로만 함께하기로 했습니다.</p><p class="last">마케팅의 시작과 끝에 의뢰인을 대변하며, 회사의 파트너로 함께하겠습니다.</p>
      <div class="sign">케마팅 대표 김준상</div>''')
sub('<p>여러분들의 <b>소중한 인연</b>이 되어드릴 것을<br>약속드리겠습니다.</p>',
    '<p>매출 증대로 직결되는 <b>가장 확실한 방법</b>으로<br>회사의 파트너가 되겠습니다.</p>')

# ---------- 8. 서비스 카드 ----------
s = t.index('<div class="grid">', t.index('<section class="sk sk-svc sec"'))
e = t.index('</section>', s)
mk = lambda img, alt: f'<div class="mock km-mock"><img src="{img}" alt="{alt}" loading="lazy"></div>'
t = t[:s] + f'''<div class="grid">
      <div class="card reveal"><span class="ck2">✓</span>
        <div class="mock km-v km-v1" aria-hidden="true">
          <div class="win"><div class="bar"><i></i><i></i><i></i><span>blog.naver.com</span></div>
            <div class="ban"><small>BRAND BLOG</small><b>믿고 찾는 브랜드</b></div>
            <div class="tabs"><span class="on">브랜드 이야기</span><span>고객 후기</span><span>상담 안내</span></div>
            <div class="post"><i></i><div><b></b><b class="s"></b></div></div>
            <div class="post"><i></i><div><b></b><b class="s"></b></div></div></div>
          <div class="fnl"><span>인지</span><span>흥미</span><span>고려</span><span class="on">구매</span></div>
          <div class="chip"><small>평균 매출</small><b>+214%</b></div>
        </div><div class="body"><span class="sk_num">SERVICE 02</span><h3>퍼널형 브랜드 블로그</h3><p>고객사 평균 <b class="em">매출 214%</b> 상승</p><ul><li>상세·가치 입증·정보성 글로 짜는 퍼널 설계</li><li>블로그 디자인 세팅과 키워드 분석</li><li>블로그 지수 관리 · 누락 판별</li></ul><a class="sk_btn" href="/brandblog">브랜드 블로그 안내 →</a></div>
      </div>
      <div class="card main reveal"><span class="ck2">✓</span>
        <span class="sk_badge">BEST · 가장 많이 선택</span>
        <div class="mock km-v km-v2"><div class="glow" aria-hidden="true"></div>
          <img class="p3d" src="https://kemating.github.io/shortsketing-videos/img/km_place_phone3d.webp" alt="네이버 플레이스 모바일 검색 화면에서 1위에 노출된 치과" width="965" height="1119" loading="lazy" decoding="async">
          <div class="chip l" aria-hidden="true"><b>1</b><span>플레이스<br>1페이지</span></div>
          <div class="chip r" aria-hidden="true"><small>월 매출</small><b>+5,000만</b></div>
        </div><div class="body"><span class="sk_num">SERVICE 01</span><h3>네이버 플레이스 마케팅</h3><div class="chips"><span>SEO 세팅</span><span>순위 작업</span><span>일일 보고</span></div><p>플레이스 하나로 <b class="em">월 매출 5,000만 원</b> 상승</p><ul><li>검색 엔진 최적화 SEO 세팅</li><li>어뷰징 없는 순위 작업</li><li>구매 전환 키워드 추출 · 블로그 연동</li></ul><a class="sk_btn" href="/Nsmartplace">플레이스 안내 →</a></div>
      </div>
      <div class="card reveal"><span class="ck2">✓</span>
        <div class="mock km-v km-v3" aria-hidden="true">
          <div class="sh s3"></div><div class="sh s2"></div>
          <div class="sh s1"><span class="st">극비</span><small>KEMATING COLUMN · No.07</small><b>월 광고비 300만 원을<br>아끼는 방법</b><i></i><i></i><i class="s"></i><div class="hl"></div></div>
          <div class="chip"><small>월 광고비</small><b>−300만</b></div>
        </div><div class="body"><span class="sk_num">FREE</span><h3>고급 칼럼</h3><p>월 평균 광고비 <b class="em">약 300만 원</b>을 아끼는 정보</p><ul><li>대표님이 직접 판단할 수 있는 마케팅 기준</li><li>광고 대행사를 고르는 법</li><li>업종별 네이버 마케팅 노하우</li></ul><a class="sk_btn" href="/article">칼럼 보러 가기 →</a></div>
      </div>
    </div>
  </div>
''' + t[e:]

# ---------- 9. FAQ ----------
s = t.index('<details open>', t.index('<section class="sk sk-faq sec">'))
e = t.index('\n    </div>', s)
t = t[:s] + ('<details open><summary>효과를 보려면 얼마나 걸릴까요?</summary><div class="a">모든 업체에 효과를 보장하는 건 불가능합니다. 하지만 퍼널 설계와 키워드 분석으로 그 시간을 줄일 수 있습니다. 플레이스는 경쟁도에 따라 평균 7일에서 30일 정도 걸립니다.</div></details>'
             '<details><summary>보통 몇 달씩 계약하나요?</summary><div class="a">한 번에 3개월 단위로 계약하는 업체도 있고, 한 달 진행 후 연장하는 업체도 많습니다. 자세히 상담한 뒤 결정하시길 추천드립니다.</div></details>'
             '<details><summary>소통은 잘 되는 편인가요?</summary><div class="a">소통에는 자신 있습니다. 작업 전후, 매일·매주·매월 귀찮을 정도로 보고드립니다.</div></details>'
             '<details><summary>블로그 글을 수정하면 추가 비용이 있나요?</summary><div class="a">아니요. 수정 비용은 받지 않으며 무제한으로 수정해 드립니다. 발행 전에 보고서를 먼저 전달해, 실제로 수정을 요청하시는 경우는 드뭅니다.</div></details>'
             '<details><summary>어떤 업종까지 가능한가요?</summary><div class="a">병·의원, 학원, 요식업, 숙박업 같은 지역 상권부터 변호사·세무사 등 전문 직종까지 함께하고 있습니다.</div></details>') + t[e:]

# ---------- 10. 마지막 CTA ----------
sub('<h2>여러분의 <em>소중한 인연</em>이<br>되어 드리겠습니다.</h2>',
    '<h2>다음 성공 사례의<br><em>주인공</em>은 여러분입니다.</h2>')
sub('<a class="sk_btn" href="/consult">무료 상담 신청 →</a><a class="sk_btn ghost" href="#">포트폴리오 보기</a>',
    '<a class="sk_btn" href="/Inquiry">무료 상담 신청 →</a><a class="sk_btn ghost" href="/31">성공 사례 보기</a>')
s = t.index('<div class="vzB" aria-hidden="true">'); e = t.index('</div></div>\n  </div>\n</section>', s) + len('</div></div>')
t = t[:s] + f'''<div class="vzB" aria-hidden="true"><div class="stg">
  <div class="ph pc km-ph"><div class="scr">{crop('20261111/131a93663c7c9.png')}</div></div>
  <div class="nt n1"><i>1</i><div>플레이스 1페이지 진입<small>강남 부동산 전문 변호사</small></div></div>
  <div class="nt n2"><i>↗</i><div>월 매출 +5,000만 원<small>고객사 매출 화면</small></div></div>
  <div class="nt n3"><i>✓</i><div>이번 주 블로그 문의 14건<small>주간 보고</small></div></div>
  <div class="nt n4"><i>↻</i><div>1년 이상 재계약 32곳<small>케마팅</small></div></div>
  <div class="pill"><span class="on">네이버 플레이스</span><span>브랜드 블로그</span><span>일일 보고</span></div>
</div></div>''' + t[e:]


# ---------- 섹션 순서 바꾸기: 히어로 → 플레이스 → 매출 → 고민 ----------
m_pc = t.index('<!-- [문제 섹션 시안 C]')
m_fa = t.index('<!-- [포트폴리오 시안 A] 블루프린트')
m_ra = t.index('<!-- [릴스 포트폴리오 시안 A] 커버플로우')
m_next = t.index('<!-- [차별점 시안 A]')
pc_b, fa_b, ra_b = t[m_pc:m_fa], t[m_fa:m_ra], t[m_ra:m_next]
t = t[:m_pc] + ra_b + fa_b + pc_b + t[m_next:]

# ---------- 케마팅 전용 보정 CSS ----------
extra = '''<style>
/* 케마팅: 플레이스 화면 캡처를 실제 화면 영역만 잘라 카드에 꽉 채움 */
.sk img.km-cr{position:absolute;max-width:none;display:block}
.sk-hero .pf[data-km],.sk-ra .reel[data-km]{aspect-ratio:966/1360!important;background:#fff!important;border-radius:16px!important;overflow:hidden!important}
.sk-hero .pf[data-km]::after,.sk-ra .reel[data-km]::after{display:block!important;content:""!important;position:absolute;inset:0;background:none!important;z-index:2!important;pointer-events:none}
.sk-hero .pf[data-km] .vw,.sk-ra .reel[data-km] .v{position:absolute;z-index:4!important;left:50%;right:auto;top:13.5%;bottom:auto;transform:translateX(-50%);display:block;max-width:84%;background:rgba(10,20,48,.82);color:#fff;border-radius:999px;padding:3px 9px;font-size:10px!important;line-height:1.5;font-weight:700;letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;box-shadow:0 4px 10px -4px rgba(0,0,0,.4)}
.sk-hero .pf[data-km] .vw::before{display:none!important}
.sk-hero.hvE .cf .pf[data-km].c0::after{display:none!important}
@media(min-width:768px){.sk-hero.hvE .cf .pf[data-km]{width:240px!important;margin-left:-120px!important}}
.sk-ra .km-flt{display:flex;justify-content:center;gap:8px;margin-top:36px;flex-wrap:wrap}
.sk-ra .km-flt button{height:44px;padding:0 22px;border-radius:999px;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.04);color:#c9d3ec;font:inherit;font-size:15px;font-weight:700;cursor:pointer;transition:background .2s,color .2s,border-color .2s}
.sk-ra .km-flt button:hover{border-color:rgba(255,255,255,.5);color:#fff}
.sk-ra .km-flt button.on{background:#fff;color:#0b1633;border-color:#fff}
.sk-ra .km-flt button:focus-visible{outline:3px solid #8eb0ff;outline-offset:2px}
@media(max-width:640px){.sk-ra .km-flt{gap:6px;flex-wrap:nowrap;margin:26px -20px 0;padding:0 16px 4px;overflow-x:auto;justify-content:safe center;scrollbar-width:none}.sk-ra .km-flt::-webkit-scrollbar{display:none}.sk-ra .km-flt button{flex:0 0 auto;height:36px;padding:0 11px;font-size:13px;white-space:nowrap}.sk-ra .km-tg{font-size:13.5px;padding:0 10px}}
.sk-ra .stage{margin-top:28px!important}
.sk-ra .stage{height:480px!important}
@media(max-width:768px){.sk-ra .stage{height:360px!important}}
.sk-svc .card .mock.km-crm{position:relative;overflow:hidden;background:#fff}
.sk-cta .vzB .km-ph .scr{position:relative;background:#fff;overflow:hidden}
.sk-svc .card .mock.km-fun{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:7px;background:linear-gradient(160deg,#eef2fd,#dfe7fb);position:relative}
.sk-svc .km-fun span{display:flex;align-items:center;justify-content:space-between;height:34px;border-radius:10px;padding:0 14px;font-size:13px;font-weight:800;color:#fff;background:#2a4fb8}
.sk-svc .km-fun span i{font-style:normal;font-weight:600;font-size:11px;opacity:.8;margin-left:10px}
.sk-svc .km-fun .f1{width:84%;background:#8ea9ee}.sk-svc .km-fun .f2{width:70%;background:#6b8ce4}.sk-svc .km-fun .f3{width:56%;background:#4a6fd6}.sk-svc .km-fun .f4{width:40%;justify-content:center;background:#1d3a8f}
.sk-svc .km-fun .up{position:absolute;right:14px;top:14px;font-size:12px;font-weight:800;color:#1d3a8f;background:#fff;border-radius:999px;padding:5px 10px;box-shadow:0 6px 14px -6px rgba(29,58,143,.4)}
.sk-svc .card .mock.km-doc{display:flex;align-items:center;justify-content:center;background:linear-gradient(160deg,#eef2fd,#dfe7fb)}
.sk-svc .km-doc .pp{position:relative;width:62%;height:78%;background:#fff;border-radius:10px;box-shadow:0 14px 30px -14px rgba(10,20,48,.45);padding:18px 18px;transform:rotate(-3deg);display:flex;flex-direction:column;gap:8px}
.sk-svc .km-doc .pp small{font-size:9.5px;font-weight:800;letter-spacing:.08em;color:#8a96b4}
.sk-svc .km-doc .pp b{font-size:15px;line-height:1.35;color:#0e1a3c}
.sk-svc .km-doc .pp i{display:block;height:7px;border-radius:4px;background:#e4e9f4}.sk-svc .km-doc .pp i.s{width:60%}
.sk-svc .km-doc .st{position:absolute;right:12px;top:12px;font-size:13px;font-weight:900;color:#d23a3a;border:2px solid #d23a3a;border-radius:6px;padding:1px 7px;transform:rotate(8deg)}
.sk-cli .km-kt img{height:280px!important;object-fit:cover!important}
.sk-ra .big .km-kw{font-size:clamp(20px,2.2vw,28px)!important;letter-spacing:-.02em;font-weight:800}
.sk-ra .km-tg{margin:16px auto 0;font-size:15px;color:#aebbdb;font-weight:600;min-height:1.6em}
.sk-svc .card .mock.km-mock{display:flex;align-items:center;justify-content:center;background:#eef2fb;overflow:hidden}
.sk-svc .card .mock.km-mock img{width:100%;height:100%;object-fit:cover;object-position:top}
/* 서비스 안내 비주얼 (리디자인) */
.sk-svc .card .mock.km-v{position:relative;overflow:hidden;height:250px;background:radial-gradient(260px 180px at 70% 0%,rgba(92,132,235,.45),transparent 70%),linear-gradient(160deg,#16296a 0%,#0b1633 70%);isolation:isolate}
.sk-svc .card .mock.km-v::after{content:"";position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='120' height='120' filter='url(%23n)' opacity='.06'/%3E%3C/svg%3E");pointer-events:none;mix-blend-mode:overlay}
.sk-svc .km-v .chip{position:absolute;z-index:5;display:flex;flex-direction:column;gap:1px;padding:9px 13px;border-radius:14px;background:rgba(9,18,44,.86);border:1px solid rgba(160,185,255,.28);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);color:#fff;box-shadow:0 14px 30px -14px rgba(0,0,0,.6)}
.sk-svc .km-v .chip small{font-size:10px;font-weight:600;opacity:.75}
.sk-svc .km-v .chip b{font-size:19px;font-weight:900;letter-spacing:-.03em;line-height:1.1}
/* 블로그 */
.sk-svc .km-v1 .win{position:absolute;left:7%;top:34px;width:70%;height:240px;background:#f5f7fc;border-radius:12px;box-shadow:0 24px 50px -20px rgba(0,0,0,.7);overflow:hidden;transform:rotate(-3deg)}
.sk-svc .km-v1 .bar{display:flex;align-items:center;gap:4px;height:22px;padding:0 9px;background:#e7ebf4}
.sk-svc .km-v1 .bar i{width:6px;height:6px;border-radius:50%;background:#c3cbdc}
.sk-svc .km-v1 .bar span{margin-left:8px;font-size:8.5px;color:#8b94ab;background:#fff;border-radius:5px;padding:1px 8px}
.sk-svc .km-v1 .ban{height:62px;background:linear-gradient(120deg,#2b50bf,#0f1f4f);color:#fff;padding:12px 14px;display:flex;flex-direction:column;gap:2px}
.sk-svc .km-v1 .ban small{font-size:8px;letter-spacing:.14em;opacity:.7}
.sk-svc .km-v1 .ban b{font-size:14px;font-weight:800}
.sk-svc .km-v1 .tabs{display:flex;gap:4px;padding:8px 12px 2px}
.sk-svc .km-v1 .tabs span{font-size:8.5px;font-weight:700;color:#5b6684;background:#e3e8f4;border-radius:999px;padding:3px 7px}
.sk-svc .km-v1 .tabs span.on{background:#0b1633;color:#fff}
.sk-svc .km-v1 .post{display:flex;gap:8px;align-items:center;margin:7px 12px 0;padding:7px;background:#fff;border-radius:8px}
.sk-svc .km-v1 .post i{flex:0 0 26px;height:26px;border-radius:6px;background:linear-gradient(135deg,#c9d6f5,#7f9be4)}
.sk-svc .km-v1 .post div{flex:1;display:flex;flex-direction:column;gap:4px}
.sk-svc .km-v1 .post b{display:block;height:6px;border-radius:3px;background:#dfe4ef}.sk-svc .km-v1 .post b.s{width:55%}
.sk-svc .km-v1 .fnl{position:absolute;z-index:5;left:14px;bottom:14px;display:flex;gap:3px;padding:4px;border-radius:999px;background:rgba(11,22,51,.75);border:1px solid rgba(255,255,255,.15);backdrop-filter:blur(8px)}
.sk-svc .km-v1 .fnl span{font-size:10.5px;font-weight:700;color:#aebbdb;padding:4px 9px;border-radius:999px}
.sk-svc .km-v1 .fnl span.on{background:#fff;color:#0b1633}
.sk-svc .km-v1 .chip{right:12px;top:22px}
/* 플레이스 */
.sk-svc .card.main .mock.km-v2{height:290px}
.sk-svc .km-v2 .p3d{position:absolute;z-index:2;left:50%;top:22px;width:320px;height:auto;transform:translateX(-46%);filter:drop-shadow(0 28px 34px rgba(0,0,0,.55))}
.sk-svc .km-v2 .glow{position:absolute;left:50%;bottom:-60px;width:320px;height:200px;transform:translateX(-50%);background:radial-gradient(closest-side,rgba(98,140,255,.55),transparent);z-index:0}
.sk-svc .km-v2 .ph{position:absolute;z-index:2;left:50%;top:44px;width:168px;height:330px;transform:translateX(-50%);border-radius:26px;background:#0a0f1e;padding:7px;box-shadow:0 30px 60px -20px rgba(0,0,0,.8),inset 0 0 0 1px rgba(255,255,255,.12)}
.sk-svc .km-v2 .ph .scr{position:absolute;inset:7px;border-radius:20px;overflow:hidden;background:#fff}
.sk-svc .km-v2 .ph .km-fill{position:absolute;top:0;bottom:0;left:50%;transform:translateX(-50%);aspect-ratio:966/1360;height:100%;overflow:hidden}
.sk-svc .km-v2 .kw{position:absolute;z-index:3;left:50%;top:72px;transform:translateX(-50%);font-size:9.5px;font-weight:700;color:#fff;background:rgba(10,20,48,.82);border-radius:999px;padding:3px 9px;white-space:nowrap}
.sk-svc .km-v2 .chip.l{left:14px;top:78px;flex-direction:row;align-items:center;gap:8px}
.sk-svc .km-v2 .chip.l b{width:30px;height:30px;border-radius:10px;background:#fff;color:#0b1633;display:grid;place-items:center;font-size:17px}
.sk-svc .km-v2 .chip.l span{font-size:11px;font-weight:700;line-height:1.3}
.sk-svc .km-v2 .chip.r{right:14px;top:150px}
/* 칼럼 */
.sk-svc .km-v3 .sh{position:absolute;left:46%;top:34px;width:56%;height:230px;border-radius:10px;background:#fff;box-shadow:0 20px 40px -18px rgba(0,0,0,.7)}
.sk-svc .km-v3 .s3{transform:translateX(-38%) rotate(9deg);background:#c9d3ec}
.sk-svc .km-v3 .s2{transform:translateX(-46%) rotate(4deg);background:#e4e9f6}
.sk-svc .km-v3 .s1{transform:translateX(-58%) rotate(-4deg);padding:20px 18px;display:flex;flex-direction:column;gap:8px;background:#fffdf8}
.sk-svc .km-v3 .s1 small{font-size:8.5px;font-weight:800;letter-spacing:.08em;color:#8a96b4}
.sk-svc .km-v3 .s1 b{font-size:15px;line-height:1.35;color:#0e1a3c;font-weight:800}
.sk-svc .km-v3 .s1 i{display:block;height:6px;border-radius:3px;background:#e6eaf3}.sk-svc .km-v3 .s1 i.s{width:62%}
.sk-svc .km-v3 .s1 .hl{position:absolute;left:18px;top:78px;width:104px;height:9px;background:rgba(255,214,70,.55);z-index:-1;border-radius:2px}
.sk-svc .km-v3 .st{position:absolute;right:12px;top:14px;font-size:12px;font-weight:900;color:#d23a3a;border:2px solid #d23a3a;border-radius:6px;padding:1px 7px;transform:rotate(10deg);opacity:.9}
.sk-svc .km-v3 .chip{right:12px;bottom:16px}
@media(max-width:640px){.sk-svc .card .mock.km-v{height:230px}.sk-svc .card.main .mock.km-v2{height:260px}.sk-svc .km-v2 .ph{width:150px}}
.sk-cli .km-kts{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin-top:64px}
.sk-cli .km-kt{border-radius:20px;background:#b2c3d9;padding:10px;box-shadow:0 20px 40px -28px rgba(10,20,48,.5)}
.sk-cli .km-kt img{width:100%;height:360px;object-fit:contain;object-position:top;border-radius:12px;background:#b2c3d9}
.sk-cli .km-kt figcaption{font-size:13.5px;font-weight:700;color:#24324d;padding:10px 4px 2px}
@media(max-width:1024px){.sk-cli .km-kts{grid-template-columns:repeat(5,240px);overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px}.sk-cli .km-kt{scroll-snap-align:start}}
</style>
'''
t = t.replace('<!-- [모바일 보정] PC 영향 없음 -->', extra + '<!-- [모바일 보정] PC 영향 없음 -->')

# 남은 숏제이 흔적 점검
for w in ['숏제이', 'Short-J', '/consult', '/service-', '/quote', '릴스', 'shortsketing-videos/q/', '.mp4']:
    n = t.count(w)
    if n:
        print('남은 단어', w, n)

# ---------- 순위 추적 케이스 (피부과·치과·변호사) : 플레이스 포트폴리오 바로 아래 ----------
import sys; sys.path.insert(0, '/home/claude/shortsketing-videos/kemating')
import km_lib

t = t.replace('<!-- [모바일 보정] PC 영향 없음 -->', '<style>' + km_lib.RCARD_CSS + km_lib.LB_CSS + km_lib.KEEP_CSS + '.sk-ra .reel.rk{background:#fff;cursor:pointer}.sk-ra .km-cap{max-width:640px;margin-left:auto;margin-right:auto;padding:0 16px;line-height:1.6}@media(max-width:768px){.sk-ra .reel{width:264px!important;margin-left:-132px!important}.sk-ra .stage{height:420px!important}.sk-ra .nav{display:none}}</style>' + km_lib.RC_ZOOM_JS + '\n<!-- [모바일 보정] PC 영향 없음 -->', 1)
_s = t.index('<section class="sk sk-fa')
t = t[:_s] + km_lib.keep_section() + '\n' + t[_s:]
open(OUT, 'w', encoding='utf-8').write(t)
print('size', len(t))
