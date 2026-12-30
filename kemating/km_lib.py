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

def rank_section(sec_cls='km-rk-sec', head=True, joined=False, with_keep=False):
    """순위 확인 화면 (위 플레이스 화면과 같은 남색 톤, 같은 크기 카드가 옆으로 넘어감)"""
    tabs, panels = '', ''
    _order = [k for k in ('dent', 'law', 'derm', 'etc') if k in RANK]
    for n, key in enumerate(_order):
        label, items, keep = RANK[key]
        on = n == 0
        tabs += f'<button type="button" role="tab" data-p="{key}" aria-selected="{"true" if on else "false"}"{" class=on" if on else ""}>{label} <small>{len(items)}</small></button>'
        cards = ''
        for kw, vol, a, b, more, imgs in items:
            img = imgs[0]
            pl = img in PLACE_SHOT
            extra = ''.join(f'<li><span>{m}</span><s>{x}</s><i>→</i><b>{y}</b></li>' for m, x, y in more)
            cards += (f'<article class="rc">'
                      f'<div class="win"><div class="bar"><i></i><i></i><i></i><span>{kw}</span></div>'
                      f'<button type="button" class="zm{" pl" if pl else ""}" aria-label="{kw} 화면 크게 보기"><img src="{I}{img}" alt="{kw} {"네이버 플레이스 검색 화면" if pl else "네이버 플레이스 순위 추적 화면"}" loading="lazy" decoding="async"></button>'
                      f'<span class="zi" aria-hidden="true">크게 보기</span></div>'
                      f'<div class="meta"><div><h3>{kw}</h3><small>월 검색량 {vol}</small></div><div class="rk"><s>{a}</s><i>→</i><b>{b}</b></div></div>'
                      f'{f"<ul>{extra}</ul>" if extra else ""}</article>')
        keep_html = ''
        if keep and with_keep:
            keep_html = ('<div class="keep"><div class="kh"><b>순위 유지까지 잘합니다</b><span>한 번 올리고 끝나는 게 아니라, 매일 지켜봅니다.</span></div><div class="kg">'
                         + ''.join(f'<div class="win"><div class="bar"><i></i><i></i><i></i><span>순위 유지 · {label}</span></div><button type="button" class="zm" aria-label="순위 유지 화면 크게 보기"><img src="{I}{k}" alt="{label} 키워드 순위 유지 추적 화면" loading="lazy" decoding="async"></button><span class="zi" aria-hidden="true">크게 보기</span></div>' for k in keep)
                         + '</div></div>')
        panels += (f'<div class="pn" role="tabpanel" data-p="{key}"{"" if on else " hidden"}>'
                   f'<div class="cw"><button type="button" class="nv p" aria-label="이전">←</button><div class="rg">{cards}</div><button type="button" class="nv n" aria-label="다음">→</button></div>{keep_html}</div>')
    if head:
        hd = ('<div class="hd reveal"><span class="eyebrow">Ranking proof</span><h2>메인 지역 키워드,<br><em>순위로 증명합니다</em></h2>'
              '<p>실제 순위 추적 화면입니다. 지역 상권 키워드를 잡고, 순위 유지까지 책임집니다.</p></div>')
    else:
        hd = ('<div class="hd sm reveal"><h3>검색 화면 뒤에는, <em>매일 쌓인 순위 기록</em>이 있습니다</h3>'
              '<p>실제 순위 추적 화면입니다. 메인 지역 키워드를 잡고, 순위 유지까지 책임집니다.</p></div>')
    return f'''<section class="sk {sec_cls}{" jn" if joined else ""}">
  <div class="wrap">{hd}
    <div class="tb" role="tablist" aria-label="업종별 순위 사례">{tabs}</div>
    {panels}
  </div>
</section>
<script>(function(){{var r=document.querySelector('.{sec_cls}');if(!r||r.dataset.init)return;r.dataset.init=1;
var B=r.querySelectorAll('.tb button');B.forEach(function(b){{b.addEventListener('click',function(){{B.forEach(function(x){{x.classList.toggle('on',x===b);x.setAttribute('aria-selected',x===b)}});r.querySelectorAll('.pn').forEach(function(p){{p.hidden=p.getAttribute('data-p')!==b.getAttribute('data-p')}})}})}});
r.querySelectorAll('.cw').forEach(function(w){{var g=w.querySelector('.rg');function st(d){{var c=g.querySelector('.rc');g.scrollBy({{left:d*(c?c.offsetWidth+20:300),behavior:'smooth'}})}}w.querySelector('.nv.p').onclick=function(){{st(-1)}};w.querySelector('.nv.n').onclick=function(){{st(1)}}}});
r.querySelectorAll('.zm').forEach(function(z){{z.addEventListener('click',function(){{var im=z.querySelector('img'),o=document.createElement('div');o.className='km-lb';o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.innerHTML='<button type="button" aria-label="닫기">×</button><img alt="">';o.querySelector('img').src=im.src;o.querySelector('img').alt=im.alt;function c(){{o.remove();document.removeEventListener('keydown',k);z.focus()}}function k(e){{if(e.key==='Escape')c()}}o.addEventListener('click',c);document.addEventListener('keydown',k);document.body.appendChild(o);o.querySelector('button').focus()}})}})}})();</script>'''

RANK_CSS = '''
.sk.km-rk-sec{padding:110px 0 120px;background:#091023;color:#fff;text-align:center}
.sk.km-rk-sec.jn{padding-top:20px;border-top:0}
.sk.km-rk-sec .hd{max-width:720px;margin:0 auto}
.sk.km-rk-sec .hd h2{color:#fff}.sk.km-rk-sec .hd p{color:#aebbdb;margin-top:16px}
.sk.km-rk-sec .hd.sm h3{margin:0;font-size:26px;font-weight:800;letter-spacing:-.02em;color:#fff}
.sk.km-rk-sec .hd.sm h3 em{font-style:normal;color:#8eb0ff}
.sk.km-rk-sec .hd.sm p{font-size:15px;margin-top:10px}
.sk.km-rk-sec.jn .hd.sm{padding-top:56px;border-top:1px solid rgba(255,255,255,.08)}
.sk.km-rk-sec .tb{display:flex;justify-content:center;gap:8px;margin:28px 0 30px;flex-wrap:wrap}
.sk.km-rk-sec .tb button{height:44px;padding:0 20px;border-radius:999px;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.04);color:#c9d3ec;font:inherit;font-size:15px;font-weight:700;cursor:pointer}
.sk.km-rk-sec .tb button small{font-size:12px;font-weight:800;color:#8eb0ff;margin-left:4px}
.sk.km-rk-sec .tb button.on{background:#fff;border-color:#fff;color:#0b1633}.sk.km-rk-sec .tb button.on small{color:#3767E0}
.sk.km-rk-sec button:focus-visible{outline:3px solid #8eb0ff;outline-offset:2px}
.sk.km-rk-sec .pn[hidden]{display:none}
.sk.km-rk-sec .cw{position:relative}
.sk.km-rk-sec .rg{display:flex;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 14px;scrollbar-width:none}
.sk.km-rk-sec .rg::-webkit-scrollbar{display:none}
.sk.km-rk-sec .rc{flex:0 0 calc((100% - 40px)/3);scroll-snap-align:start;box-sizing:border-box;background:linear-gradient(180deg,rgba(255,255,255,.07),rgba(255,255,255,.03));border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:14px;display:flex;flex-direction:column;gap:14px;text-align:left}
.sk.km-rk-sec .win{position:relative;border-radius:14px;overflow:hidden;background:#fff;box-shadow:0 18px 36px -18px rgba(0,0,0,.7)}
.sk.km-rk-sec .bar{display:flex;align-items:center;gap:5px;height:28px;padding:0 12px;background:#eef1f7;border-bottom:1px solid #e2e6ef}
.sk.km-rk-sec .bar i{width:7px;height:7px;border-radius:50%;background:#c6cede}
.sk.km-rk-sec .bar span{margin-left:8px;font-size:11px;font-weight:700;color:#6b7590;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sk.km-rk-sec .zm{all:unset;display:block;width:100%;aspect-ratio:16/9;cursor:zoom-in;background:#fff;box-sizing:border-box;padding:10px}
.sk.km-rk-sec .zm img{display:block;width:100%;height:100%;object-fit:contain}
.sk.km-rk-sec .zm.pl{padding:0}
.sk.km-rk-sec .zm.pl img{object-fit:cover;object-position:50% 4%}
.sk.km-rk-sec .zm:focus-visible{outline:3px solid #8eb0ff;outline-offset:-3px}
.sk.km-rk-sec .zi{position:absolute;right:8px;bottom:8px;font-size:11px;font-weight:700;color:#fff;background:rgba(11,22,51,.78);border-radius:999px;padding:3px 9px;pointer-events:none}
.sk.km-rk-sec .meta{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:0 4px}
.sk.km-rk-sec .meta h3{margin:0;font-size:18px;font-weight:800;color:#fff;letter-spacing:-.02em}
.sk.km-rk-sec .meta small{display:block;margin-top:3px;font-size:12.5px;color:#9fb0d8;font-weight:600}
.sk.km-rk-sec .rk{display:flex;align-items:baseline;gap:6px;white-space:nowrap;background:rgba(142,176,255,.14);border:1px solid rgba(142,176,255,.25);border-radius:12px;padding:6px 12px}
.sk.km-rk-sec .rk s,.sk.km-rk-sec .rc li s{color:#8a97b8;font-weight:700;font-size:14px}
.sk.km-rk-sec .rk i,.sk.km-rk-sec .rc li i{font-style:normal;color:#8a97b8;font-size:13px}
.sk.km-rk-sec .rk b{color:#fff;font-size:21px;font-weight:900}
.sk.km-rk-sec .rc ul{margin:-4px 4px 0;padding:10px 0 0;list-style:none;display:flex;flex-direction:column;gap:4px;border-top:1px solid rgba(255,255,255,.08)}
.sk.km-rk-sec .rc li{display:flex;align-items:baseline;gap:6px;font-size:13px;color:#c9d3ec}
.sk.km-rk-sec .rc li span{margin-right:auto;font-weight:600}
.sk.km-rk-sec .rc li b{color:#8eb0ff;font-weight:800}
.sk.km-rk-sec .nv{position:absolute;top:calc(50% - 40px);z-index:3;width:46px;height:46px;border-radius:50%;border:1px solid rgba(255,255,255,.25);background:rgba(9,16,35,.8);color:#fff;font-size:18px;cursor:pointer;backdrop-filter:blur(6px)}
.sk.km-rk-sec .nv.p{left:-23px}.sk.km-rk-sec .nv.n{right:-23px}
.sk.km-rk-sec .keep{margin-top:26px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);border-radius:24px;padding:26px;text-align:left}
.sk.km-rk-sec .keep .kh{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin-bottom:16px}
.sk.km-rk-sec .keep .kh b{font-size:20px;font-weight:800}.sk.km-rk-sec .keep .kh span{color:#aebbdb;font-size:15px}
.sk.km-rk-sec .keep .kg{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.sk.km-rk-sec .keep .zm{aspect-ratio:16/10}
.km-lb{position:fixed;inset:0;z-index:99999;background:rgba(5,10,25,.88);display:flex;align-items:center;justify-content:center;padding:24px;cursor:zoom-out}
.km-lb img{max-width:min(1400px,100%);max-height:92vh;border-radius:10px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.km-lb button{position:absolute;top:16px;right:20px;font:700 28px/1 sans-serif;color:#fff;background:none;border:0;cursor:pointer}
@media(max-width:1024px){.sk.km-rk-sec .rc{flex-basis:calc((100% - 20px)/2)}.sk.km-rk-sec .nv.p{left:-8px}.sk.km-rk-sec .nv.n{right:-8px}}
@media(max-width:640px){.sk.km-rk-sec{padding:72px 0}.sk.km-rk-sec.jn{padding-top:8px}.sk.km-rk-sec.jn .hd.sm{padding-top:40px}.sk.km-rk-sec .hd.sm h3{font-size:20px}
.sk.km-rk-sec .tb{gap:6px;flex-wrap:nowrap;justify-content:safe center;overflow-x:auto;margin:22px -20px 22px;padding:0 16px 4px;scrollbar-width:none}.sk.km-rk-sec .tb::-webkit-scrollbar{display:none}.sk.km-rk-sec .tb button{flex:0 0 auto;height:38px;padding:0 13px;font-size:13.5px}
.sk.km-rk-sec .rg{margin:0 -20px;padding:4px 20px 14px;gap:12px;scroll-padding:0 20px}.sk.km-rk-sec .rc{flex-basis:84%;padding:12px}.sk.km-rk-sec .nv{display:none}
.sk.km-rk-sec .meta h3{font-size:16.5px}.sk.km-rk-sec .rk b{font-size:18px}
.sk.km-rk-sec .keep{padding:16px;border-radius:18px}.sk.km-rk-sec .keep .kg{grid-template-columns:1fr}.sk.km-rk-sec .keep .kh b{font-size:17px}}
'''

# ---------- 플레이스 화면과 같은 크기의 '순위 확인' 카드 ----------
RANK_OF = {}   # 키워드 → (시작, 결과)
for _k, (_l, _items, _keep) in RANK.items():
    for kw, vol, a, b, more, imgs in _items:
        RANK_OF[kw] = (a, b)
        for m, x, y in more: RANK_OF[m] = (x, y)
RANK_OF.update({'노원역 맛집': ('263위', '1위'), '성수 술집': ('24위', '1위'), '여수 카페': ('300위', '2위'),
                '경주 펜션': ('28위', '1위'), '분당 필라테스': ('23위', '1위')})

def rank_card_inner(kw, vol, a, b, more, img, keep=False):
    ex = ''.join(f'<li><span>{m}</span><b>{x} → {y}</b></li>' for m, x, y in more[:2])
    top = (f'<div class="bg"><b>순위 유지</b><small>매일 확인한 순위 기록</small></div>' if keep else
           f'<div class="bg"><span class="r"><s>{a}</s><i>→</i><b>{b}</b></span><small>월 검색량 {vol}</small></div>')
    return (f'<div class="km-rc">'
            f'<div class="kw">{kw}</div>{top}'
            f'<div class="tbl"><img src="{I}{img}" alt="{kw} 네이버 플레이스 순위 추적 화면" loading="lazy" decoding="async"></div>'
            f'{f"<ul>{ex}</ul>" if ex else ""}</div>')

def rank_cards(keep_cards=False):
    """(그룹, 키워드, 캡션, 안쪽 HTML) — 플레이스 화면이 아닌 순위표 케이스와 유지 화면"""
    out = []
    for key, (label, items, keep) in RANK.items():
        for kw, vol, a, b, more, imgs in items:
            if imgs[0] in PLACE_SHOT:
                continue
            cap = f'월 검색량 {vol} · {a} → {b}' + ''.join(f' · {m} {x} → {y}' for m, x, y in more)
            out.append((key, kw, cap, rank_card_inner(kw, vol, a, b, more, imgs[0])))
        for k in (keep if keep_cards else []):
            out.append((key, f'{label} 순위 유지', '한 번 올리고 끝나지 않고, 매일 순위를 지켜봅니다', rank_card_inner(f'{label} 키워드', '', '', '', [], k, keep=True)))
    return out

RCARD_CSS = '''
.km-rc{position:absolute;inset:0;container-type:inline-size;background:#fff;color:#0b1633;display:flex;flex-direction:column;text-align:left;font-family:inherit}
.km-rc .hb{display:flex;align-items:center;gap:1.6cqw;height:9cqw;padding:0 4.5cqw;background:#eef1f7;border-bottom:1px solid #e2e6ef;flex:none}
.km-rc .hb i{width:2.4cqw;height:2.4cqw;border-radius:50%;background:#c6cede}
.km-rc .hb span{margin-left:2cqw;font-size:4cqw;font-weight:700;color:#6b7590}
.km-rc .kw{margin:6cqw 5cqw 0;font-size:7.6cqw;font-weight:800;letter-spacing:-.03em;line-height:1.2;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.km-rc .bg{margin:3cqw 5cqw 0;padding:3.4cqw 4cqw;border-radius:3.5cqw;background:linear-gradient(135deg,#1d3a8f,#0b1633);color:#fff;display:flex;flex-direction:column;gap:.6cqw}
.km-rc .bg .r{display:flex;align-items:baseline;gap:2cqw}
.km-rc .bg s{font-size:5.4cqw;font-weight:700;color:#93a3cc}
.km-rc .bg i{font-style:normal;font-size:5cqw;color:#93a3cc}
.km-rc .bg .r b{font-size:11cqw;font-weight:900;letter-spacing:-.03em;line-height:1}
.km-rc .bg>b{font-size:7.4cqw;font-weight:900}
.km-rc .bg small{font-size:3.6cqw;color:#b9c6e6;font-weight:600}
.km-rc .tbl{flex:1;min-height:0;margin:3.5cqw 4cqw 0;border:1px solid #edf0f6;border-radius:3cqw;overflow:hidden;position:relative;background:#fff}
.km-rc .tbl img{position:absolute;inset:2.5cqw 2.5cqw 9cqw;width:calc(100% - 5cqw);height:calc(100% - 11.5cqw);object-fit:contain;object-position:50% 50%}
.km-rc .tbl::after{content:"전체 보기";position:absolute;right:2.5cqw;bottom:2.5cqw;font-size:3.4cqw;font-weight:700;color:#fff;background:rgba(11,22,51,.78);border-radius:99px;padding:.8cqw 2.6cqw}
.km-rc ul{list-style:none;margin:2.5cqw 5cqw 0;padding:0;display:flex;flex-direction:column;gap:1cqw}
.km-rc li{display:flex;justify-content:space-between;gap:2cqw;font-size:3.5cqw;color:#4d5872}
.km-rc li span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.km-rc li b{color:#3767E0;white-space:nowrap}
.km-rc::after{content:"";display:block;height:4.5cqw;flex:none}
'''

# 가운데 순위 카드를 누르면 전체 순위표를 크게 보여주는 스크립트
RC_ZOOM_JS = """<script>(function(){if(window.__kmRcZoom)return;window.__kmRcZoom=1;
document.addEventListener('click',function(e){var c=e.target.closest('.km-rc,.km-kz');if(!c)return;var host=c.closest('.reel');if(host&&!host.classList.contains('cur'))return;
var im=c.querySelector('img');if(!im)return;e.stopPropagation();var o=document.createElement('div');o.className='km-lb';o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');
o.innerHTML='<button type="button" aria-label="닫기">×</button><img alt="">';o.querySelector('img').src=im.src;o.querySelector('img').alt=im.alt;
function x(){o.remove();document.removeEventListener('keydown',k)}function k(ev){if(ev.key==='Escape')x()}o.addEventListener('click',x);document.addEventListener('keydown',k);document.body.appendChild(o);o.querySelector('button').focus()},true)})();</script>"""
LB_CSS = """.km-lb{position:fixed;inset:0;z-index:99999;background:rgba(5,10,25,.88);display:flex;align-items:center;justify-content:center;padding:24px;cursor:zoom-out}
.km-lb img{max-width:min(1400px,100%);max-height:92vh;border-radius:10px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.km-lb button{position:absolute;top:16px;right:20px;font:700 28px/1 sans-serif;color:#fff;background:none;border:0;cursor:pointer}
.km-rc{cursor:zoom-in}"""

# 한의원·스포츠 사례는 '기타'로 묶음 (요청)
_etc = lambda k: ('한의원' in k) or ('필라테스' in k)
SHOTS = [(p_, k_, 'etc' if _etc(k_) else g_) for p_, k_, g_ in SHOTS]
_l, _items, _keep = RANK['law']
RANK['law'] = ('변호사', [i for i in _items if not _etc(i[0])], _keep)
RANK['etc'] = ('기타', [i for i in _items if _etc(i[0])], [])
GROUPS = [g for g in GROUPS if g[0] != 'sport'] + [('etc', '기타 케이스', '구매 의사가 명확한 소비자에게 우리 매장을 소개해요')]

# ---------- 순위 유지 섹션 ----------
def keep_section(bg='#091023'):
    items = []
    for key in ('derm', 'dent'):
        label, _i, keep = RANK[key]
        for n, k in enumerate(keep):
            items.append(f'<figure class="kf"><div class="kb"><span>{label} 키워드</span><b>순위 유지 기록 {n+1}</b></div>'
                         f'<button type="button" class="km-kz" aria-label="{label} 순위 유지 화면 크게 보기"><img src="{I}{k}" alt="{label} 키워드 순위 유지 추적 화면" loading="lazy" decoding="async"><span class="zi" aria-hidden="true">크게 보기</span></button></figure>')
    return f'''<section class="sk km-keep" style="--kbg:{bg}">
  <div class="wrap">
    <div class="hd reveal"><span class="eyebrow">Ranking retention</span>
      <h2>노출만 한다고 끝이 아닙니다<br><em>유지까지 잘해야 합니다</em></h2>
      <p>한 번 올리고 끝나는 게 아니라, 매일 순위를 기록하고 지킵니다.</p></div>
    <div class="kgrid">{"".join(items)}</div>
  </div>
</section>'''
KEEP_CSS = """
.sk.km-keep{padding:110px 0 120px;background:var(--kbg);color:#fff;text-align:center;border-top:1px solid rgba(255,255,255,.07)}
.sk.km-keep .hd{max-width:760px;margin:0 auto}
.sk.km-keep .hd h2{color:#fff}.sk.km-keep .hd h2 em{font-style:normal;color:#8eb0ff}
.sk.km-keep .hd p{color:#aebbdb;margin-top:16px}
.sk.km-keep .kgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:48px;text-align:left}
.sk.km-keep .kf{margin:0;background:linear-gradient(180deg,rgba(255,255,255,.07),rgba(255,255,255,.03));border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:12px;display:flex;flex-direction:column;gap:10px}
.sk.km-keep .kb{display:flex;flex-direction:column;gap:2px;padding:4px 6px 0}
.sk.km-keep .kb span{font-size:12px;color:#9fb0d8;font-weight:600}.sk.km-keep .kb b{font-size:16px;font-weight:800}
.sk.km-keep .km-kz{all:unset;position:relative;display:block;aspect-ratio:1/1;background:#fff;border-radius:12px;overflow:hidden;cursor:zoom-in;box-sizing:border-box}
.sk.km-keep .km-kz img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:0 0}
.sk.km-keep .km-kz:focus-visible{outline:3px solid #8eb0ff;outline-offset:2px}
.sk.km-keep .zi{position:absolute;right:8px;bottom:8px;font-size:11px;font-weight:700;color:#fff;background:rgba(11,22,51,.78);border-radius:999px;padding:3px 9px}
@media(max-width:1024px){.sk.km-keep .kgrid{grid-template-columns:1fr 1fr}}
@media(max-width:640px){.sk.km-keep{padding:72px 0}.sk.km-keep .kgrid{gap:10px;margin-top:32px}.sk.km-keep .kf{padding:8px;border-radius:14px}.sk.km-keep .kb b{font-size:13.5px}.sk.km-keep .kb span{font-size:11px}}
"""

# ---------- 모바일 전용 보정 ----------
# 순위 카드: 모바일에서는 표를 칸 높이에 맞춰 키우고(최근 날짜가 읽히게) 오른쪽은 흐리게
RCARD_CSS += """
@media(max-width:640px){
.km-rc .tbl img{inset:0 auto 0 0!important;width:auto!important;height:100%!important;max-width:none!important;object-fit:fill!important}
.km-rc .tbl::before{content:"";position:absolute;top:0;right:0;bottom:0;width:22%;background:linear-gradient(90deg,rgba(255,255,255,0),#fff 85%);z-index:1;pointer-events:none}
.km-rc .tbl::after{z-index:2}
}"""
# 서비스 템플릿 페이지 공통: 카드 압축
MOBILE_TPL_CSS = """
@media(max-width:640px){
.sk-pab:not(.km-cases) .c:not(.km-sl){display:grid;grid-template-columns:44px 1fr;column-gap:14px;row-gap:0;padding:20px 18px;align-items:center}
.sk-pab:not(.km-cases) .c:not(.km-sl) .n{display:none}
.sk-pab:not(.km-cases) .c:not(.km-sl) .ic{grid-column:1;grid-row:1;width:44px;height:44px;margin:0}
.sk-pab:not(.km-cases) .c:not(.km-sl) h3{grid-column:2;grid-row:1;margin:0;font-size:18px}
.sk-pab:not(.km-cases) .c:not(.km-sl) p,.sk-pab:not(.km-cases) .c:not(.km-sl) ul{grid-column:1/-1}
.sk-pab:not(.km-cases) .c:not(.km-sl) p{margin-top:12px}
.sk-pab .cards{gap:12px!important;margin-top:36px!important}
.sk-pab .facts{gap:10px!important}
.sk-hero .chips{flex-direction:row!important;flex-wrap:wrap!important;gap:6px!important;margin-top:20px!important}
.sk-hero .chips span{font-size:13px!important;padding:7px 12px!important}
.sk-hero .chips span::before{margin-right:5px!important}
}"""

# ---------- 원래 /Nsmartplace 에 있던 나머지 플레이스 화면 (요식업·기타) ----------
_NEW = [
 ('20240828/6353b756451ef.png', '순천 맛집', 'food', [1280,1963,102,1178,6,1962]),
 ('20240828/d8b3be7d981ce.png', '순천 ○○ 맛집', 'food', [1280,1963,102,1178,6,1962]),
 ('20240828/78d000f28a2f4.png', '성수 이자카야', 'food', [1280,1963,108,1170,14,1962]),
 ('20240828/855f64a0bdb8f.png', '성수동 술집', 'food', [1280,1963,108,1170,4,1962]),
 ('20240828/8654428709ddf.png', '노원역 맛집', 'food', [1280,1963,104,1176,22,1962]),
 ('20240828/e07d20b3c9cf0.png', '노원 ○○ 맛집', 'food', [1280,1963,124,1154,10,1962]),
 ('20240828/7ef0fdd051243.png', '이순신 광장 맛집', 'food', [1280,1963,104,1176,20,1962]),
 ('20240829/209cd7c7dd0e7.png', '남해 맛집', 'food', [1280,1963,102,1178,20,1962]),
 ('20240829/2a3df40240985.png', '남해 독일마을 맛집', 'food', [1280,1963,102,1178,20,1962]),
 ('20240829/12553afd7136f.png', '수내 필라테스', 'etc', [1200,1500,158,1042,26,1496]),
 ('20240829/fb76d6c07b657.png', '수내역 필라테스', 'etc', [1200,1500,110,1090,34,1494]),
 ('20240828/9cb1fd1be4b46.png', '부산 한의원', 'etc', [1200,1400,40,1160,38,1396]),
]
for _p, _k, _g, _c in _NEW:
    CROP[_p.rsplit('.', 1)[0]] = _c
_food_old = [s for s in SHOTS if s[2] == 'food']
SHOTS = [s for s in SHOTS if s[2] != 'food'] + _food_old + [(p, k, g) for p, k, g, c in _NEW if g == 'food'] + [(p, k, g) for p, k, g, c in _NEW if g == 'etc']
RANK_OF.update({'순천 맛집': ('18위', '1위'), '노원 ○○ 맛집': ('285위', '1위'), '남해 맛집': ('25위', '5위'),
                '수내역 필라테스': ('14위', '1위'), '수내 필라테스': ('15위', '1위'), '부산 한의원': ('27위', '4위')})
