"""폰트 내장용 서브셋 생성기.

원본(OFL, Google Fonts 저장소):
  ofl/blackhansans/BlackHanSans-Regular.ttf
  ofl/notosanskr/NotoSansKR[wght].ttf
사용법: python3 design-src/build_fonts.py <원본폴더>
결과: fonts/*.woff2 + fonts/fonts.css
  - core: index.html에 실제로 쓰인 글자 + ASCII (화면 표시에 바로 필요)
  - ext : 상용 한글 2,350자 중 나머지 (별명 등 입력 글자가 있을 때만 브라우저가 내려받음)
"""
import sys, os, io
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools import subset

SRC = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'fonts')
os.makedirs(OUT, exist_ok=True)

html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
ascii_ = {chr(c) for c in range(0x20, 0x7F)}
extra = set('·…~→←↑↓○●◎◇◆□■△▲▽▼※〃「」『』【】《》〈〉“”‘’°℃％％：；！？，．')
core = {ch for ch in html if ord(ch) >= 0x20 and not (0x1F000 <= ord(ch) <= 0x1FAFF)} | ascii_ | extra
ks2350 = set()
for hi in range(0xB0, 0xC9):
    for lo in range(0xA1, 0xFF):
        try:
            ks2350.add(bytes([hi, lo]).decode('euc-kr'))
        except UnicodeDecodeError:
            pass
jamo = {chr(c) for c in range(0x3131, 0x3164)}  # ㄱ~ㅣ
ext = (ks2350 | jamo) - core


def urange(chars):
    cps = sorted(ord(c) for c in chars)
    out, s, p = [], cps[0], cps[0]
    for c in cps[1:]:
        if c == p + 1:
            p = c
            continue
        out.append((s, p)); s = p = c
    out.append((s, p))
    return ','.join(f'U+{a:X}' if a == b else f'U+{a:X}-{b:X}' for a, b in out)


def make(font_path, wght, name, chars):
    f = TTFont(font_path)
    if wght is not None and 'fvar' in f:
        f = instantiateVariableFont(f, {'wght': wght})
    opts = subset.Options()
    opts.flavor = 'woff2'
    opts.layout_features = ['*']
    opts.name_IDs = ['*']
    opts.notdef_outline = True
    sub = subset.Subsetter(opts)
    sub.populate(unicodes=[ord(c) for c in chars])
    sub.subset(f)
    cmap = set(chr(c) for c in f.getBestCmap())
    path = os.path.join(OUT, name)
    f.flavor = 'woff2'
    f.save(path)
    return cmap & chars, os.path.getsize(path)


css = ['/* 자동 생성: design-src/build_fonts.py — 폰트 라이선스: SIL OFL 1.1 (fonts/OFL.txt) */']
specs = [('Black Han Sans', os.path.join(SRC, 'BlackHanSans-Regular.ttf'), [(400, None, 'bhs')])] + \
        [('Noto Sans KR', os.path.join(SRC, 'NotoSansKR[wght].ttf'), [(w, w, f'nsk{w}') for w in (400, 500, 700, 900)])]
total = 0
for fam, path, weights in specs:
    for w, inst, base in weights:
        for part, chars in (('core', core), ('ext', ext)):
            got, size = make(path, inst, f'{base}-{part}.woff2', chars)
            total += size
            print(f'{fam} {w} {part}: {len(got)}자 {size/1024:.0f}KB')
            css.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;"
                       f"src:url({base}-{part}.woff2) format('woff2');unicode-range:{urange(got)}}}")
open(os.path.join(OUT, 'fonts.css'), 'w', encoding='utf-8').write('\n'.join(css) + '\n')
print(f'합계 {total/1024:.0f}KB')
