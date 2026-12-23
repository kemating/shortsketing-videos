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
