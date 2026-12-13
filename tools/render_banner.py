"""Render the profile banner. Requires Pillow; no network calls."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'profile'
OUT.mkdir(parents=True, exist_ok=True)
W, H = 840, 286
BG, PAPER, INK, BLUE, LIME, MUTED = '#e9e9df', '#f9f8ef', '#19211f', '#263fe0', '#d2f65a', '#555b54'

def font(size, mono=False, bold=False):
    family = ('DejaVuSansMono' if mono else 'DejaVuSans') + ('-Bold' if bold else '') + '.ttf'
    try:
        return ImageFont.truetype(family, size)
    except OSError:
        return ImageFont.load_default(size=size)

def frame(progress=12, cursor=True):
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    def rect(b, fill, outline=None, width=1): d.rectangle(b, fill=fill, outline=outline, width=width)
    def txt(x,y,s,size=14,color=INK,mono=True,bold=False): d.text((x,y),s,font=font(size,mono,bold),fill=color,anchor='lt')
    # Desktop grid and a single retro window
    for y in range(5,H,12):
        for x in range(5,W,12): d.point((x,y),fill='#c5c7be')
    rect((21,21,826,274),'#a6aaa1')
    rect((14,14,819,267),PAPER,INK,2)
    rect((16,16,817,48),BLUE)
    txt(28,24,'C:\\BE LIKE\\BIGJOHN.EXE',16,'#ffffff',bold=True)
    for i, label in enumerate(['_', '□', '×']):
        x=729+i*29
        rect((x,21,x+24,43),PAPER,INK)
        txt(x+6,25,label,15,INK,bold=True)
    # Main wordmark
    txt(36,64,'be like / personal workspace',13,MUTED)
    txt(32,85,'BIGJOHN',70,INK,False,True)
    txt(37,163,'ivan / belikebigjohn',19,BLUE,bold=True)
    # Pixel monitor icon, drawn at native pixel scale then enlarged
    icon=Image.new('RGB',(42,34),PAPER); p=ImageDraw.Draw(icon)
    p.rectangle((2,2,39,26),fill=INK)
    p.rectangle((4,4,37,24),fill='#b9bdb3')
    p.rectangle((6,6,35,22),fill=BLUE)
    p.rectangle((8,8,33,20),fill='#19211f')
    p.line([(11,11),(14,14),(11,17)],fill=LIME,width=1)
    if cursor: p.rectangle((17,17,21,18),fill=LIME)
    p.rectangle((17,27,24,30),fill=INK)
    p.rectangle((11,31,30,32),fill=INK)
    im.paste(icon.resize((168,136),Image.Resampling.NEAREST),(604,57))
    d=ImageDraw.Draw(im)
    d.line((35,199,798,199),fill='#c4c6bc',width=1)
    txt(37,211,'> load workspace',14,INK)
    for i in range(12):
        x=37+i*15
        rect((x,235,x+11,245),BLUE if i<progress else '#dedfd5')
    txt(229,234,'READY' if progress==12 else 'LOADING',12,BLUE,bold=True)
    txt(597,234,'local / user: john',12,MUTED)
    return im

frames=[frame(p,True) for p in (2,5,8,12)]+[frame(12,False),frame(12,True)]
frames[0].save(OUT/'boot.gif',save_all=True,append_images=frames[1:],duration=[160,160,160,700,400,2600],loop=0,optimize=True,disposal=2)
frame(12,True).save(OUT/'boot.png',optimize=True)
