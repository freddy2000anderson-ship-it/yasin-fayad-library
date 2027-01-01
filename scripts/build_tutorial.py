from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import subprocess
import shutil

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'tutorial.mp4'
FRAMES = ROOT / 'tutorial_frames'
FRAMES.mkdir(exist_ok=True)
W, H = 720, 1280
BG = (247, 249, 246)
GREEN = (20, 69, 61)
GREEN2 = (35, 105, 94)
MINT = (224, 241, 233)
BLUE = (229, 239, 249)
GOLD = (193, 155, 91)
INK = (34, 51, 46)
MUTED = (104, 120, 112)
WHITE = (255, 255, 252)

FONT_REG = '/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf'
FONT_BOLD = '/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf'
FONT_NASKH = '/usr/share/fonts/truetype/noto/NotoNaskhArabic-Bold.ttf'

def font(path, size):
    if not Path(path).exists():
        path = FONT_REG
    layout = getattr(ImageFont, 'Layout', None)
    engine = layout.RAQM if layout and hasattr(layout, 'RAQM') else None
    return ImageFont.truetype(path, size, layout_engine=engine)

def draw_rtl(draw, xy, text, fnt, fill, anchor='mm', spacing=10):
    draw.multiline_text(xy, text, font=fnt, fill=fill, anchor=anchor, align='center',
                        direction='rtl', language='ar', spacing=spacing)

def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

slides = [
    {'tag':'دليل المكتبة','title':'أهلًا بك في\nمكتبة أبي عبد الله ياسين',
     'desc':'مساحة مرتبة للخطب والدروس والفوائد\nوالبحوث والمواد الصوتية والمرئية.',
     'panel_title':'العلم النافع يُطلب ويُحفظ ويُبلّغ',
     'panel_lines':['فهرس علمي في مكان واحد','واجهة عربية سهلة على الهاتف'],'accent':MINT},
    {'tag':'الخطوة الأولى','title':'تصفّح الأقسام',
     'desc':'اختر القسم الذي تبحث فيه،\nلتصل إلى مادته دون عناء.',
     'panel_title':'أقسام المكتبة',
     'panel_lines':['الخطب، الدروس والمحاضرات','الفوائد، المقالات والبحوث','الصوتيات، المرئيات'],'accent':BLUE},
    {'tag':'الخطوة الثانية','title':'ابحث بسهولة',
     'desc':'اكتب كلمة من عنوان المادة أو موضوعها،\nثم اختر النتيجة المناسبة.',
     'panel_title':'ابحث في مواد المكتبة',
     'panel_lines':['اكتب: التوحيد، أو خطبة، أو فائدة','استخدم أزرار الأقسام لتصفية النتائج'],'accent':MINT},
    {'tag':'الخطوة الثالثة','title':'افتح المادة وارجع إلى مصدرها',
     'desc':'اقرأ الوصف، وافتح رابط تيليغرام الأصلي،\nأو شغّل الملف حين يكون متاحًا.',
     'panel_title':'تفاصيل المادة',
     'panel_lines':['عرض الوصف والنص إن توفر','فتح المصدر الأصلي في قناة ياسين','تشغيل الصوت أو الفيديو عند توفره'],'accent':BLUE},
    {'tag':'تابع الجديد','title':'ابقَ على صلة بالقناة',
     'desc':'تابع قناة أبي عبد الله ياسين على تيليغرام\nللاطلاع على المواد والمنشورات الجديدة.',
     'panel_title':'قناة أبي عبد الله ياسين بن قاسم فياض',
     'panel_lines':['t.me/yasinfayad','نسأل الله العلم النافع والعمل الصالح'],'accent':MINT},
]

for idx, slide in enumerate(slides, 1):
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    d.ellipse((500, -190, 910, 220), fill=(238, 244, 237))
    d.ellipse((-210, 930, 250, 1400), fill=(236, 243, 249))
    d.rounded_rectangle((42, 44, W-42, H-44), radius=38, outline=(223, 231, 224), width=2)
    rounded(d, (78, 82, 146, 150), 20, GREEN)
    d.line((112, 96, 132, 116, 112, 136, 92, 116, 112, 96), fill=GOLD, width=3, joint='curve')
    draw_rtl(d, (W-176, 115), 'مكتبة ياسين', font(FONT_BOLD, 25), GREEN)
    d.line((80, 176, W-80, 176), fill=(223, 231, 224), width=2)
    rounded(d, (80, 220, W-80, 278), 26, slide['accent'])
    draw_rtl(d, (W//2, 249), slide['tag'], font(FONT_BOLD, 21), GREEN2)
    draw_rtl(d, (W//2, 405), slide['title'], font(FONT_NASKH, 49), GREEN, spacing=20)
    draw_rtl(d, (W//2, 570), slide['desc'], font(FONT_REG, 25), MUTED, spacing=14)
    rounded(d, (78, 720, W-78, 1080), 30, WHITE, outline=(222, 231, 223), width=2)
    rounded(d, (104, 746, W-104, 816), 20, slide['accent'])
    draw_rtl(d, (W//2, 780), slide['panel_title'], font(FONT_BOLD, 25), GREEN)
    y = 870
    for line in slide['panel_lines']:
        rounded(d, (112, y-27, W-112, y+31), 16, (248, 250, 247))
        draw_rtl(d, (W//2, y+1), line, font(FONT_REG, 21), INK)
        y += 68
    arabic_digits = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
    progress = f'المشهد {str(idx).translate(arabic_digits)} من {str(len(slides)).translate(arabic_digits)}'
    draw_rtl(d, (W//2, 1150), progress, font(FONT_BOLD, 20), GOLD)
    draw_rtl(d, (W//2, 1194), 'شرح مرئي مختصر لاستخدام المكتبة', font(FONT_REG, 18), MUTED)
    im.save(FRAMES / f'slide-{idx}.png', optimize=True)

concat = ROOT / 'tutorial_frames.txt'
with concat.open('w', encoding='utf-8') as f:
    for idx in range(1, len(slides)+1):
        f.write(f"file 'tutorial_frames/slide-{idx}.png'\n")
        f.write('duration 4.5\n')
    f.write(f"file 'tutorial_frames/slide-{len(slides)}.png'\n")

ffmpeg = shutil.which('ffmpeg')
if not ffmpeg:
    raise SystemExit('ffmpeg is required to create tutorial.mp4')
subprocess.run([
    ffmpeg, '-y', '-hide_banner', '-loglevel', 'error',
    '-f', 'concat', '-safe', '0', '-i', str(concat),
    '-vf', 'fps=24,scale=720:1280:flags=lanczos,format=yuv420p',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '27',
    '-movflags', '+faststart', '-an', str(OUT)
], check=True)
print(f'Created {OUT} ({OUT.stat().st_size} bytes)')
