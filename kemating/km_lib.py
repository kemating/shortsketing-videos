"""케마팅 페이지 공통 도구: 숏제이 코드 남색 변환, 플레이스 캡처 자르기, 미리보기 파일 만들기."""
import re, colorsys, os

ROOT = '/home/claude/shortsketing-videos'
KM = ROOT + '/kemating'
I = 'https://cdn.imweb.me/thumbnail/'

def load(name):
    return open(f'{ROOT}/{name}', encoding='utf-8').read()

# ---------- 청록 → 남색 ----------
def _shift(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    if 150 <= h * 360 <= 205 and s > 0.08:
        r2, g2, b2 = colorsys.hls_to_rgb(224 / 360, l, min(1, s * 1.15))
        return round(r2 * 255), round(g2 * 255), round(b2 * 255)
    return r, g, b

def recolor(t):
    def hexrep(m):
        v = m.group(1)
        if len(v) == 3:
            v = ''.join(c * 2 for c in v)
        return '#%02x%02x%02x' % _shift(int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16))
    t = re.sub(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-zA-Z])', hexrep, t)
    def rgbrep(m):
        r, g, b = _shift(int(m.group(2)), int(m.group(3)), int(m.group(4)))
        return '%s(%d,%d,%d%s' % (m.group(1), r, g, b, m.group(5))
    t = re.sub(r'(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(,[^)]*\)|\))', rgbrep, t)
    t = t.replace('--glow:42,133,128', '--glow:%d,%d,%d' % _shift(42, 133, 128))
    return t

class Doc:
    """문자열 치환 도우미 — 대상이 없으면 바로 알려 준다."""
    def __init__(self, t):
        self.t = t
    def sub(self, old, new, count=1):
        assert old in self.t, ('없음', old[:90])
        self.t = self.t.replace(old, new, count if count else self.t.count(old))
    def between(self, start, end, new, include_end=True):
        s = self.t.index(start)
        e = self.t.index(end, s) + (len(end) if include_end else 0)
        self.t = self.t[:s] + new + self.t[e:]
    def section(self, cls, new):
        """<section class="sk {cls}"...>…</section> 를 통째로 바꾼다."""
        s = self.t.index(f'<section class="sk {cls}')
        e = self.t.index('</section>', s) + len('</section>')
        self.t = self.t[:s] + new + self.t[e:]
    def drop_block(self, start_marker, end_marker):
        s = self.t.index(start_marker); e = self.t.index(end_marker, s)
        self.t = self.t[:s] + self.t[e:]
    def kill_script_after(self, anchor):
        """anchor 뒤에 처음 나오는 <script>…</script> 하나를 지운다."""
        a = self.t.index(anchor)
        s = self.t.index('<script', a); e = self.t.index('</script>', s) + len('</script>')
        self.t = self.t[:s] + self.t[e:]

# ---------- 플레이스 캡처: 실제 화면 영역만 ----------
CROP = {
 "20261111/0ad2e6133f823":[1200,1500,120,1080,68,1432],"20261111/131a93663c7c9":[1200,1500,116,1082,70,1428],
 "20261111/1a7b02bd0db78":[1200,1500,116,1082,60,1438],"20261111/393ecae86795c":[1200,1500,116,1082,86,1414],
 "20261111/7f65da8894b99":[1200,1500,102,1098,76,1424],"20261111/afbdd93f16595":[1200,1500,120,1080,64,1434],
 "20261111/c01c9741f097b":[1200,1500,108,1092,76,1424],"20261111/dae59fccf26ea":[1200,1500,116,1082,56,1444],
 "20240828/5b907ea62fa77":[1200,1400,52,1148,72,1358],"20240828/a7d99d38f2ae6":[1200,1400,4,1194,70,1354],
 "20240828/41175095e20c7":[1280,1963,120,1160,26,1962],"20250120/b9dd3f53bcec7":[1200,1500,230,968,48,1452],
 "20240828/8cb8b8bcab0b0":[1280,1963,108,1170,20,1962],"20240828/537193b608bf3":[1280,1963,106,1174,42,1962],
 "20240828/be659f36763a0":[1280,1963,102,1176,40,1952],"20240828/85716fc31157b":[1280,1963,120,1160,40,1952],
 "20240828/e54746d3c9307":[1280,1963,108,1170,30,1932],"20240828/72d4a2a00ea4f":[1280,1963,106,1174,32,1930],
 "20240828/2e624d2b98fbb":[1280,1963,72,1206,42,1920],"20240829/831463407904c":[1200,1500,84,1114,54,1476],
}
def crop(path, alt=''):
    key = path.rsplit('.', 1)[0]
    W, H, x0, x1, y0, y1 = CROP[key]
    ins = 30 if (W == 1280 or key.startswith('20240828/5') or key.startswith('20240828/a')) else 8
    x0 += ins; x1 -= ins; y0 += ins
    w = (x1 - x0 + 1) / W
    return (f'<img class="km-cr" src="{I}{path}" alt="{alt}" loading="lazy" decoding="async" '
            f'style="width:{100/w:.3f}%;left:{-100*x0/W/w:.3f}%;top:0;transform:translateY({-100*y0/H:.3f}%)">')

SHOTS = [
    ('20261111/131a93663c7c9.png', '강남 부동산 전문 변호사', 'pro'), ('20240828/537193b608bf3.png', '노원역 맛집', 'food'),
    ('20261111/c01c9741f097b.png', '신논현역 한의원', 'pro'), ('20250120/b9dd3f53bcec7.png', '이태원 맛집', 'food'),
    ('20261111/afbdd93f16595.png', '구로디지털단지역 치과', 'pro'), ('20240828/8cb8b8bcab0b0.png', '성수 술집', 'food'),
    ('20261111/dae59fccf26ea.png', '부산 도산 변호사', 'pro'), ('20240828/72d4a2a00ea4f.png', '경주 펜션', 'stay'),
    ('20240828/5b907ea62fa77.png', '연산역 한의원', 'pro'), ('20240828/41175095e20c7.png', '순천 정식 맛집', 'food'),
    ('20261111/0ad2e6133f823.png', '구로동 치과', 'pro'), ('20240828/85716fc31157b.png', '여수 이순신 광장 맛집', 'food'),
    ('20261111/393ecae86795c.png', '부산 변호사', 'pro'), ('20240828/e54746d3c9307.png', '감포 풀빌라', 'stay'),
    ('20261111/1a7b02bd0db78.png', '강남 변호사', 'pro'), ('20240828/be659f36763a0.png', '여수 카페', 'food'),
    ('20261111/7f65da8894b99.png', '신논현 한의원', 'pro'), ('20240828/2e624d2b98fbb.png', '감포 펜션', 'stay'),
    ('20240828/a7d99d38f2ae6.png', '연제구 한의원', 'pro'), ('20240829/831463407904c.png', '분당 필라테스', 'sport'),
]
KAKAO = [('20240226/44df1582ee66d.jpg', '블로그 문의 건수 보고'), ('20240226/13d510d234532.jpg', '문의가 늘었다는 소식'),
         ('20240829/71dd45399b518.jpg', '플레이스 순위 보고'), ('20240226/4331bbb03ce67.jpg', '성과 공유'),
         ('20240829/a9ec5e67f6400.png', '순위 변화 공유')]

# 플레이스 캡처 카드 공통 CSS (어느 페이지든 넣어 쓴다)
CARD_CSS = '''.sk img.km-cr{position:absolute;max-width:none;display:block}
.sk .km-card{position:relative;aspect-ratio:966/1360;border-radius:16px;overflow:hidden;background:#fff;box-shadow:0 18px 40px -18px rgba(8,14,34,.55)}
.sk .km-card .km-kw{position:absolute;z-index:3;left:50%;top:13.5%;transform:translateX(-50%);max-width:84%;background:rgba(10,20,48,.82);color:#fff;border-radius:999px;padding:3px 9px;font-size:10px;line-height:1.5;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;box-shadow:0 4px 10px -4px rgba(0,0,0,.4)}
'''

def phone(path):
    """휴대폰 화면처럼 세로로 긴 칸을 캡처로 꽉 채운다 (양옆을 조금 잘라 가운데 맞춤)."""
    return f'<div class="km-fill">{crop(path)}</div>'
PHONE_CSS = ('.sk .km-fill{position:absolute;top:0;bottom:0;left:50%;transform:translateX(-50%);aspect-ratio:966/1360;height:100%;overflow:hidden;background:#fff}'
             '.sk .km-fill img.km-cr{position:absolute;max-width:none}')

def card(path, kw, extra_cls=''):
    return f'<div class="km-card {extra_cls}">{crop(path, kw + " 네이버 플레이스 노출 화면")}<span class="km-kw">{kw}</span></div>'

# ---------- 미리보기 ----------
FOOT = '''<footer style="background:#070E22;color:#8A94AA;font:14px/1.8 'Pretendard Variable',sans-serif;padding:56px 28px">
<div style="max-width:1200px;margin:0 auto"><b style="color:#fff;font-size:17px">케마팅</b><br>대표 김준상 · 사업자등록번호 264-27-01600 · kim337755@naver.com<br>
<span style="font-size:13px">* 미리보기용 하단입니다. 실제 하단은 아임웹 설정 정보가 그대로 나옵니다.</span></div></footer>'''

def write(code_name, code, preview_name, title, below=''):
    open(f'{KM}/{code_name}', 'w', encoding='utf-8').write(code)
    gnb = open(f'{KM}/km_gnb.html', encoding='utf-8').read()
    html = (f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><style>body{{margin:0;background:#fff}}</style></head><body>\n{gnb}\n{code}\n{below}\n{FOOT}\n</body></html>')
    open(f'{KM}/{preview_name}', 'w', encoding='utf-8').write(html)
    left = [w for w in ['숏제이', 'Short-J', '/consult', '/service-', '/quote', 'shortsketing-videos/q/', '.mp4', '릴스']
            if w in re.sub(r'<!--.*?-->', '', code, flags=re.S)]
    print(code_name, len(code), '남은 단어:', left)

# 원래 케마팅 플레이스 페이지의 업종 분류와 문구
GROUPS = [('pro', '전문직 케이스', '소비자들이 우리 업장을 알아야 PR 할 수 있어요.'),
          ('food', '요식업 케이스', '인스타? 유튜브? 비교 불가한 구매 전환율'),
          ('stay', '숙박업 케이스', '시즌기 마케팅 최적화'),
          ('sport', '스포츠업 케이스', '구매 의사가 명확한 소비자에게 우리 매장을 소개해요')]

# ---------- 원래 /Nsmartplace 의 순위 케이스 (순위 추적 화면) ----------
# (키워드, 월 검색량, 시작, 결과, [추가 키워드 (이름, 시작, 결과)], 이미지들)
RANK = {
 'derm': ('피부과', [
   ('부산 피부과', '15,100', '21위', '2위', [], ['20261111/10605efd17a3d.png']),
   ('천안 피부과', '15,500', '40위', '3위', [], ['20261111/91e2b7500b5ee.png']),
   ('수원 피부과', '19,400', '22위', '3위', [('수원역 피부과', '103위', '1위')], ['20261111/1eb4658426172.png']),
   ('분당 피부과', '14,100', '28위', '3위', [], ['20261111/921617f2998ac.png']),
   ('일산 피부과', '15,500', '12위', '1위', [], ['20261111/0e73aaf022db3.png']),
   ('안산 피부과', '16,400', '62위', '3위', [], ['20261111/41ffa21cdd7ab.png']),
   ('청주 피부과', '13,700', '8위', '3위', [], ['20261111/e782e2d90e65c.png']),
   ('인천 피부과', '9,000', '218위', '2위', [('송도 피부과', '196위', '3위')], ['20261111/b5bc5377c653d.png']),
  ], ['20261111/e3a960b41fd37.png', '20261111/432afff2edd70.png']),
 'dent': ('치과', [
   ('수원 치과', '15,500', '32위', '2위', [], ['20261111/60c9104c396b5.png']),
   ('송도 치과', '11,600', '28위', '3위', [], ['20261111/598a15c1f2908.png']),
   ('구리 치과', '11,500', '14위', '1위', [], ['20261111/8848697c63014.png']),
   ('의정부 치과', '21,000', '9위', '1위', [], ['20261111/8873a6e00fdd7.png']),
   ('강남 치과', '11,800', '186위', '1위', [], ['20261111/7ae01cf16bd4e.png']),
   ('안산 치과', '21,500', '11위', '1위', [], ['20261111/15a070d6d5a6f.png']),
   ('평택 치과', '8,440', '24위', '2위', [], ['20261111/00354a61be17d.png']),
   ('춘천 치과', '7,160', '34위', '4위', [], ['20261111/1d705220ba000.png']),
   ('구로동 치과', '2,160', '7위', '3위', [('구로디지털단지역 치과', '6위', '3위')], ['20261111/afbdd93f16595.png']),
  ], ['20261111/fccc39eb52af9.png', '20261111/0778cea33b3c2.png']),
 'law': ('변호사 · 한의원', [
   ('인천 변호사', '8,220', '10위', '1위', [], ['20261111/271dfbd7f9069.png']),
   ('대구 변호사', '6,720', '40위', '3위', [], ['20261111/0cf4dc21bfbb9.png']),
   ('남양주 변호사', '8,920', '29위', '1위', [], ['20261111/3affe891fb778.png']),
   ('김해 변호사', '2,130', '12위', '2위', [], ['20261111/12bf18c1c37e1.png']),
   ('부산 변호사', '10,300', '300위', '2위', [('부산 도산 변호사', '300위', '1위')], ['20261111/393ecae86795c.png']),
   ('강남 변호사', '2,860', '108위', '3위', [('강남 부동산 전문 변호사', '78위', '2위')], ['20261111/1a7b02bd0db78.png']),
   ('부산 한의원', '6,000', '27위', '4위', [('연산역 한의원', '9위', '2위'), ('연제구 한의원', '23위', '3위')], ['20240828/5b907ea62fa77.png']),
   ('신논현 한의원', '2,020', '28위', '1위', [('신논현역 한의원', '19위', '1위')], ['20261111/7f65da8894b99.png']),
  ], []),
}
PLACE_SHOT = {'20261111/afbdd93f16595.png', '20261111/393ecae86795c.png', '20261111/1a7b02bd0db78.png', '20240828/5b907ea62fa77.png', '20261111/7f65da8894b99.png'}

def rank_section(theme='light', sec_cls='km-rk-sec', head=True):
    """순위 추적 화면 케이스 섹션 (탭: 피부과 / 치과 / 변호사·한의원)"""
    tabs, panels = '', ''
    for n, (key, (label, items, keep)) in enumerate(RANK.items()):
        tabs += f'<button type="button" role="tab" data-p="{key}" aria-selected="{"true" if n == 0 else "false"}"{" class=on" if n == 0 else ""}>{label} <small>{len(items)}</small></button>'
        cards = ''
        for kw, vol, a, b, more, imgs in items:
            img = imgs[0]
            if img in PLACE_SHOT:
                vis = f'<div class="fr pl">{card(img, kw)}</div>'
            else:
                vis = f'<div class="fr"><button type="button" class="zm" aria-label="{kw} 순위 화면 크게 보기"><img src="{I}{img}" alt="{kw} 네이버 플레이스 순위 추적 화면" loading="lazy" decoding="async"></button><span class="zi">크게 보기</span></div>'
            extra = ''.join(f'<li><span>{m}</span><s>{x}</s><i>→</i><b>{y}</b></li>' for m, x, y in more)
            cards += (f'<article class="rc"><div class="top"><div><h3>{kw}</h3><small>월 검색량 {vol}</small></div>'
                      f'<div class="rk"><s>{a}</s><i>→</i><b>{b}</b></div></div>'
                      f'{f"<ul>{extra}</ul>" if extra else ""}{vis}</article>')
        keep_html = ''
        if keep:
            keep_html = ('<div class="keep"><div class="kh"><b>순위 유지까지 잘합니다</b><span>한 번 올리고 끝나는 게 아니라, 매일 지켜봅니다.</span></div><div class="kg">'
                         + ''.join(f'<div class="fr"><button type="button" class="zm" aria-label="순위 유지 화면 크게 보기"><img src="{I}{k}" alt="{label} 키워드 순위 유지 추적 화면" loading="lazy" decoding="async"></button><span class="zi">크게 보기</span></div>' for k in keep) + '</div></div>')
        panels += f'<div class="pn" role="tabpanel" data-p="{key}"{"" if n == 0 else " hidden"}><div class="rg">{cards}</div>{keep_html}</div>'
    hd = ('<div class="hd reveal"><span class="eyebrow">Ranking proof</span><h2>메인 지역 키워드,<br><em>순위로 증명합니다</em></h2>'
          '<p>실제 순위 추적 화면입니다. 지역 상권 키워드를 잡고, 순위 유지까지 책임집니다.</p></div>') if head else ''
    return f'''<section class="sk {sec_cls} t-{theme}">
  <div class="wrap">{hd}
    <div class="tb" role="tablist" aria-label="업종별 순위 사례">{tabs}</div>
    {panels}
  </div>
</section>
<script>(function(){{var r=document.querySelector('.{sec_cls}');if(!r||r.dataset.init)return;r.dataset.init=1;var B=r.querySelectorAll('.tb button');B.forEach(function(b){{b.addEventListener('click',function(){{B.forEach(function(x){{x.classList.toggle('on',x===b);x.setAttribute('aria-selected',x===b)}});r.querySelectorAll('.pn').forEach(function(p){{p.hidden=p.getAttribute('data-p')!==b.getAttribute('data-p')}})}})}});r.querySelectorAll('.zm').forEach(function(z){{z.addEventListener('click',function(){{var im=z.querySelector('img'),o=document.createElement('div');o.className='km-lb';o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.innerHTML='<button type="button" aria-label="닫기">×</button><img alt="">';o.querySelector('img').src=im.src;o.querySelector('img').alt=im.alt;function c(){{o.remove();document.removeEventListener('keydown',k);z.focus()}}function k(e){{if(e.key==='Escape')c()}}o.addEventListener('click',c);document.addEventListener('keydown',k);document.body.appendChild(o);o.querySelector('button').focus()}})}})}})();</script>'''

RANK_CSS = '''
.sk.km-rk-sec{padding:120px 0;background:#f4f6fb;color:#0b1633}
.sk.km-rk-sec .hd{text-align:center;max-width:720px;margin:0 auto}
.sk.km-rk-sec .hd h2{color:#0b1633}.sk.km-rk-sec .hd p{color:#5d6778;margin-top:16px}
.sk.km-rk-sec .tb{display:flex;justify-content:center;gap:8px;margin:36px 0 34px;flex-wrap:wrap}
.sk.km-rk-sec .tb button{height:46px;padding:0 22px;border-radius:999px;border:1px solid #d7deee;background:#fff;color:#4d5872;font:inherit;font-size:15.5px;font-weight:700;cursor:pointer}
.sk.km-rk-sec .tb button small{font-size:12px;font-weight:800;color:#3767E0;margin-left:4px}
.sk.km-rk-sec .tb button.on{background:#0b1633;border-color:#0b1633;color:#fff}.sk.km-rk-sec .tb button.on small{color:#8eb0ff}
.sk.km-rk-sec .tb button:focus-visible{outline:3px solid #8eb0ff;outline-offset:2px}
.sk.km-rk-sec .pn[hidden]{display:none}
.sk.km-rk-sec .rg{columns:2;column-gap:20px}
.sk.km-rk-sec .rg .rc{break-inside:avoid;margin:0 0 20px;width:100%;box-sizing:border-box}
.sk.km-rk-sec .rc{background:#fff;border:1px solid #e2e7f2;border-radius:20px;padding:20px;display:flex;flex-direction:column;gap:12px;text-align:left}
.sk.km-rk-sec .rc .top{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}
.sk.km-rk-sec .rc h3{margin:0;font-size:19px;font-weight:800;color:#0b1633;letter-spacing:-.02em}
.sk.km-rk-sec .rc .top small{display:block;margin-top:4px;font-size:12.5px;color:#7d879e;font-weight:600}
.sk.km-rk-sec .rk{display:flex;align-items:baseline;gap:6px;white-space:nowrap;background:#eef2fd;border-radius:12px;padding:7px 12px}
.sk.km-rk-sec .rk s,.sk.km-rk-sec .rc li s{color:#9aa3b8;font-weight:700;font-size:14px}
.sk.km-rk-sec .rk i,.sk.km-rk-sec .rc li i{font-style:normal;color:#9aa3b8;font-size:13px}
.sk.km-rk-sec .rk b{color:#3767E0;font-size:22px;font-weight:900;letter-spacing:-.02em}
.sk.km-rk-sec .rc ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:4px}
.sk.km-rk-sec .rc li{display:flex;align-items:baseline;gap:6px;font-size:13.5px;color:#4d5872}
.sk.km-rk-sec .rc li span{margin-right:auto;font-weight:600}
.sk.km-rk-sec .rc li b{color:#3767E0;font-weight:800}
.sk.km-rk-sec .fr{border-radius:12px;overflow:hidden;border:1px solid #edf0f6;background:#fff;position:relative}
.sk.km-rk-sec .fr button.zm{all:unset;display:block;width:100%;cursor:zoom-in}
.sk.km-rk-sec .fr button.zm:focus-visible{outline:3px solid #8eb0ff;outline-offset:-3px}
.sk.km-rk-sec .fr .zi{position:absolute;right:8px;bottom:8px;font-size:11px;font-weight:700;color:#fff;background:rgba(11,22,51,.75);border-radius:999px;padding:3px 9px;pointer-events:none}
.km-lb{position:fixed;inset:0;z-index:99999;background:rgba(5,10,25,.88);display:flex;align-items:center;justify-content:center;padding:24px;cursor:zoom-out}
.km-lb img{max-width:min(1400px,100%);max-height:92vh;border-radius:10px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.km-lb button{position:absolute;top:16px;right:20px;font:700 28px/1 sans-serif;color:#fff;background:none;border:0;cursor:pointer}
.sk.km-rk-sec .fr img{display:block;width:100%;height:auto}
.sk.km-rk-sec .fr.pl{border:0;background:none;max-width:200px;align-self:center;width:100%}
.sk.km-rk-sec .keep{margin-top:6px;background:#0b1633;border-radius:24px;padding:30px;color:#fff}
.sk.km-rk-sec .keep .kh{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin-bottom:18px}
.sk.km-rk-sec .keep .kh b{font-size:21px;font-weight:800}.sk.km-rk-sec .keep .kh span{color:#aebbdb;font-size:15px}
.sk.km-rk-sec .keep .kg{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.sk.km-rk-sec .keep .fr{border:0}
@media(max-width:1024px){.sk.km-rk-sec .rg{columns:1}}
@media(max-width:640px){.sk.km-rk-sec{padding:72px 0}.sk.km-rk-sec .tb{gap:6px;flex-wrap:nowrap;justify-content:safe center;overflow-x:auto;margin:28px -20px 24px;padding:0 16px 4px;scrollbar-width:none}.sk.km-rk-sec .tb::-webkit-scrollbar{display:none}.sk.km-rk-sec .tb button{flex:0 0 auto;height:38px;padding:0 13px;font-size:13.5px}
.sk.km-rk-sec .rg{columns:1}.sk.km-rk-sec .rg .rc{margin-bottom:12px}.sk.km-rk-sec .rc{padding:16px}.sk.km-rk-sec .rc h3{font-size:17px}.sk.km-rk-sec .rk b{font-size:19px}
.sk.km-rk-sec .keep{padding:20px;border-radius:18px}.sk.km-rk-sec .keep .kg{grid-template-columns:1fr}.sk.km-rk-sec .keep .kh b{font-size:18px}}
'''
