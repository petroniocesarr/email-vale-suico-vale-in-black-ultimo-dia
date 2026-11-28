# Imagens do e-mail "Falta 1 dia / Plantão" Vale in Black (disparo 29/11). Fotos baixadas do Drive (links do briefing.docx).
# Pele da LP Vale in Black: preto #090909, dourado #F2C65C; Red Hat Display branca + Retro Signature dourada em palavra especial.
import subprocess, pathlib
from PIL import Image
J = pathlib.Path(__file__).resolve().parents[2]
SRC = J/'00_RESOURCES'/'src'; OUT = J/'assets'; TMP = J/'00_RESOURCES'/'compose'
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
u = lambda p: (SRC/p).as_uri()
BASE = f"""<style>
@font-face{{font-family:Retro;src:url('{u('RetroSignature.otf')}')}}
@font-face{{font-family:RHD;src:url('{u('RedHatDisplay-Medium.ttf')}');font-weight:500}}
@font-face{{font-family:RHD;src:url('{u('RedHatDisplay-Bold.ttf')}');font-weight:700}}
@font-face{{font-family:RHD;src:url('{u('RedHatDisplay-ExtraBold.ttf')}');font-weight:800}}
@font-face{{font-family:RHD;src:url('{u('RedHatDisplay-Black.ttf')}');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{background:#090909;overflow:hidden}}
body{{position:relative;color:#fff;font-family:RHD,Arial,sans-serif}}
.retro{{font-family:Retro,cursive;font-weight:400;line-height:1;color:#F2C65C}}
.gold{{background:linear-gradient(180deg,#ffe8a6 0%,#f2c65c 45%,#ab8439 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.sh{{text-shadow:0 3px 18px rgba(0,0,0,.6)}}</style>"""

def render(name, w, h, body, q=82):
    html = TMP/f'{name}.html'
    html.write_text(f'<!doctype html><meta charset="utf-8">{BASE}<body style="width:{w}px;height:{h}px">{body}</body>', encoding='utf-8')
    png = TMP/f'{name}.png'
    subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',
        '--allow-file-access-from-files',f'--window-size={w},{h}','--virtual-time-budget=4000',f'--screenshot={png}',html.as_uri()],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    Image.open(png).convert('RGB').save(OUT/f'{name}.jpg', quality=q, optimize=True, progressive=True)
    print(name, (OUT/f'{name}.jpg').stat().st_size//1024, 'KB')

# Cursiva Retro Signature centralizada na linha: caixa inline-block com line-height fixo e ajuste óptico (dy).
def cur(word, size, dy=0, mx=14):
    return (f'<span class="retro" style="display:inline-block;font-size:{size}px;line-height:.6;'
            f'vertical-align:middle;position:relative;top:{dy}px;margin:0 {mx}px">{word}</span>')

# 1) HERO 1200x1500 — KV "Plantão Vale in Black" + texto abaixo do KV, dentro da imagem
render('01-hero-plantao', 1200, 1240, f"""
<div style="position:absolute;inset:0;background:#000"></div>
<div style="position:absolute;left:0;right:0;top:-30px;height:1000px;background:url('{u('plantao-vale-in-black-4x5.png')}') center 0/1200px auto no-repeat"></div>
<div class="sh" style="position:absolute;left:0;right:0;top:960px;text-align:center">
  <div style="font-size:62px;font-weight:900;line-height:1.15;white-space:nowrap">Hoje o zap vai pegar <span class="gold">fogo</span></div>
  <div style="font-size:52px;font-weight:800;line-height:1.15;margin-top:10px;white-space:nowrap;color:#e4ddd0">e muitas ofertas irão <span class="gold" style="font-weight:900">derreter</span></div>
  <div style="font-size:46px;font-weight:700;line-height:1.2;margin-top:6px;color:#e4ddd0">nas <span class="gold" style="font-weight:900">reservas online 24 horas.</span></div>
</div>""")

# 2) CARDS 600x900 — ocupam metade do e-mail, sem margens. Texto em caixas de posição fixa (as duas linhas ficam
#    na mesma altura nos dois cards) e divisor dourado vertical entre eles (desenhado na borda direita do 1º card).
def card(name, img, pos, l1, l2, divider=False):
    div = ('<div style="position:absolute;right:0;top:640px;width:2px;height:200px;'
           'background:linear-gradient(180deg,rgba(242,198,92,0),rgba(242,198,92,.8) 30%,rgba(242,198,92,.8) 70%,rgba(242,198,92,0))"></div>') if divider else ''
    render(name, 600, 900, f"""
<div style="position:absolute;inset:0;background:url('{u(img)}') {pos if '/' in pos else pos+'/cover'} no-repeat"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,9,9,0) 46%,rgba(9,9,9,.85) 70%,#090909 84%)"></div>
<div class="sh" style="position:absolute;left:10px;right:10px;top:666px;height:70px;display:flex;align-items:center;justify-content:center;white-space:nowrap">{l1}</div>
<div class="sh" style="position:absolute;left:10px;right:10px;top:728px;height:80px;display:flex;align-items:center;justify-content:center;white-space:nowrap">{l2}</div>
{div}""")

card('02-card-verao-2027', 'vista-aerea-entardecer-4x5.png', 'center 35%',
     '<span style="font-size:46px;font-weight:900"><span class="gold">Verão 2027</span></span>',
     f'<span style="font-size:34px;font-weight:700;color:#e4ddd0">com 17 piscinas</span>{cur("quentes", 130, -20, 22)}', divider=True)
card('03-card-outono-inverno-2027', 'junho-casal-banheira-thermas-4x5.png', 'center 55%',
     '<span style="font-size:46px;font-weight:900"><span class="gold">Outono &amp; Inverno 2027</span></span>',
     f'<span style="font-size:34px;font-weight:700;color:#e4ddd0">com experiências</span>{cur("únicas", 130, -20, 22)}')
