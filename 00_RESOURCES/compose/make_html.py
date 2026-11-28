# Gera o index.html do e-mail "Falta 1 dia / Plantão" (Vale in Black, disparo 29/11/2026).
# Condições copiadas literalmente do briefing.docx.
import pathlib, re, zipfile, unicodedata
J = pathlib.Path(__file__).resolve().parents[2]
doc = zipfile.ZipFile(J/'00_RESOURCES'/'briefing.docx').read('word/document.xml').decode('utf-8')
txt = unicodedata.normalize('NFC', re.sub(r'<[^>]+>', '', doc.replace('</w:p>', '\n')))
cond = re.search(r'(1\) Promoção válida.*?custo a parte\.)', txt, re.S).group(1).strip()

UT = "utm_source=rdstation&amp;utm_medium=email&amp;utm_campaign=vale_in_black_falta_1_dia&amp;utm_content="
LP = "https://valesuico.com.br/vale-in-black/?" + UT
WA = "https://wa.me/551150313000?text=Ol%C3%A1%2C+tenho+interesse+nas+ofertas+Vale+in+Black"
F = "'Red Hat Display', Arial, Helvetica, sans-serif"
MAPS = "https://www.google.com/maps/place/Vale+Su%C3%AD%C3%A7o+Resort/@-22.787407,-46.230469,10z/data=!4m9!3m8!1s0x94ceaab61620879f:0x2fb2966b04ac4655!5m2!4m1!1i2!8m2!3d-22.7874073!4d-46.2304687!16s%2Fg%2F12qh15gf2?hl=pt-BR"

def p(text, top=14):
    return (f'<p class="mobile-body" style="margin: {top}px auto 0 auto; max-width: 480px; font-family: {F}; '
            f'font-size: 16px; line-height: 1.65; font-weight: 500; color: #E4DDD0; text-align: center;">{text}</p>')

def btn(href, label, gold):
    bg, fg, bd = ('#F2C65C', '#090909', '#F2C65C') if gold else ('#090909', '#FCF8F0', '#78694B')
    return (f'<table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%" style="background-color: {bg};">'
            f'<tr><td align="center"><a href="{href}" target="_blank" style="display: block; padding: 16px 10px; font-family: {F}; '
            f'font-size: 13px; line-height: 1.2; font-weight: 900; color: {fg}; text-decoration: none; text-align: center; '
            f'white-space: nowrap; border: 1px solid {bd};">{label}</a></td></tr></table>')

def card(cls, href, img, alt):
    return (f'<td class="{cls}" width="300" valign="top" style="padding: 0; line-height: 0; font-size: 0;">'
            f'<a href="{href}" target="_blank" style="display: block;"><img src="https://petroniocesarr.github.io/email-vale-suico-vale-in-black-ultimo-dia/assets/{img}" width="300" class="card-img" alt="{alt}" '
            f'style="display: block; width: 300px; max-width: 300px; height: auto;" border="0" /></a></td>')

def link(href, label):
    return (f'<td style="padding: 0 8px;"><a href="{href}" target="_blank" style="font-family: {F}; font-size: 11px; '
            f'font-weight: 700; color: #090909; text-decoration: underline;">{label}</a></td>')

dot = '<td style="color: #CBD5E1;">&bull;</td>'

html = f'''<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" lang="pt-BR">
<head>
  <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="color-scheme" content="light dark" />
  <meta name="supported-color-schemes" content="light dark" />
  <title>Plantão Vale in Black: falta 1 dia</title>
  <!-- E-mail aviso "Falta 1 dia" (Plantão Vale in Black) — disparo domingo 29/11/2026. Pele da LP Vale in Black (preto #090909, dourado #F2C65C, Red Hat Display).
       Fotos baixadas dos links do Drive no briefing (00_RESOURCES/briefing.docx). Gerado por 00_RESOURCES/compose/make_html.py. -->
  <style type="text/css">
    @import url('https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@400;500;700;800;900&display=swap');
    body, table, td, a {{ -webkit-text-size-adjust: 100%; -ms-text-size-adjust: 100%; }}
    table, td {{ mso-table-lspace: 0pt; mso-table-rspace: 0pt; }}
    img {{ -ms-interpolation-mode: bicubic; border: 0; outline: none; text-decoration: none; display: block; }}
    body {{ margin: 0; padding: 0; width: 100% !important; background-color: #1A1917; -webkit-font-smoothing: antialiased; }}
    a[x-apple-data-detectors] {{ color: inherit !important; text-decoration: none !important; }}
    @media only screen and (max-width: 620px) {{
      .email-wrapper {{ width: 100% !important; }}
      .mobile-padding {{ padding-left: 22px !important; padding-right: 22px !important; }}
      .mobile-body {{ font-size: 15px !important; line-height: 1.6 !important; }}
      .btn-column, .btn-column-last {{ display: block !important; width: 100% !important; padding-left: 0 !important; padding-right: 0 !important; }}
      .btn-column {{ padding-bottom: 10px !important; }}
      .card-col, .card-col-last {{ display: block !important; width: 100% !important; max-width: 100% !important; }}
      .card-img {{ width: 100% !important; max-width: 100% !important; height: auto !important; }}
    }}
  </style>
  <!--[if mso]><style type="text/css">body, table, td, a, span, p, h1, h2 {{ font-family: Arial, Helvetica, sans-serif !important; }}</style><![endif]-->
</head>
<body style="margin: 0; padding: 0; background-color: #1A1917;">

  <!-- Pre-header (proposta) -->
  <div style="display: none; font-size: 1px; color: #1A1917; line-height: 1px; max-height: 0px; max-width: 0px; opacity: 0; overflow: hidden; mso-hide: all;">
    Último dia amanhã: 70 ofertas até 30% OFF para viajar em 2027.
    {'&zwnj;&nbsp;' * 30}
  </div>

  <center style="width: 100%; background-color: #1A1917; padding: 24px 0;">

    <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="600" style="max-width: 600px; width: 100%; margin: 0 auto 10px auto;">
      <tr><td align="center" style="padding: 8px 12px; font-family: Arial, Helvetica, sans-serif; font-size: 11px; line-height: 15px; color: #C3BDB2;">
        Visualizar este e-mail como <a href="https://app.rdstation.email/mail/*UUID*" target="_blank" style="color: #F2C65C; text-decoration: underline;">página web</a>
      </td></tr>
    </table>

    <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="600" class="email-wrapper" style="max-width: 600px; width: 100%; margin: 0 auto; background-color: #090909;">

      <!-- CABEÇALHO (fundo branco) -->
      <tr>
        <td align="center" style="padding: 24px 20px 18px 20px; background-color: #FFFFFF;">
          <a href="https://valesuico.com.br/?{UT}logo_topo" target="_blank" style="text-decoration: none; display: inline-block;">
            <img src="https://petroniocesarr.github.io/email-vale-suico-vale-in-black-ultimo-dia/assets/logo-vale-suico.png" alt="Vale Suíço Resort" width="140" style="width: 140px; max-width: 140px; height: auto; display: block; margin: 0 auto;" border="0" />
          </a>
          <p style="margin: 12px 0 0 0; font-family: {F}; font-size: 10px; line-height: 1.55; font-weight: 800; letter-spacing: 2.5px; color: #22242A; text-transform: uppercase; text-align: center;">
            Experiências Únicas!<br />A 1 hora de São Paulo
          </p>
        </td>
      </tr>

      <!-- HERO: KV Plantão Vale in Black -->
      <tr>
        <td style="padding: 0; line-height: 0; font-size: 0; background-color: #090909;">
          <a href="{LP}hero" target="_blank" style="display: block;">
            <img src="https://petroniocesarr.github.io/email-vale-suico-vale-in-black-ultimo-dia/assets/01-hero-plantao.jpg" width="600" alt="Plantão Vale in Black: hoje o zap vai pegar fogo e muitas ofertas irão derreter nas reservas online 24 horas" style="display: block; width: 100%; max-width: 600px; height: auto;" border="0" />
          </a>
        </td>
      </tr>

      <!-- TEXTO + CTAs (fundo preto) -->
      <tr>
        <td align="center" style="padding: 12px 44px 42px 44px; background-color: #090909;" class="mobile-padding">
          <h1 style="margin: 0 auto; max-width: 480px; font-family: {F}; font-size: 24px; line-height: 1.3; font-weight: 900; color: #FCF8F0; text-align: center;">A Vale in Black termina amanhã,<br /><span style="color: #F2C65C;">mas é melhor não esperar.</span></h1>
          {p("Aproveite que está curtindo o domingo com a família e os amigos para planejarem viagens <strong style=\"color: #F2C65C; font-weight: 900;\">até 30% OFF</strong> para o Vale Suíço Resort.", 18)}
          {p("São 70 ofertas de Janeiro a Outubro de 2027: as Férias de Janeiro que estão chegando, as datas mais especiais do ano, os feriados com atrativos exclusivos.")}
          <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%" style="max-width: 520px; margin-top: 28px;">
            <tr>
              <td class="btn-column" width="50%" valign="middle" style="padding-right: 5px;">{btn(LP + "cta_reserve_online", "Reserve online 24 horas", True)}</td>
              <td class="btn-column-last" width="50%" valign="middle" style="padding-left: 5px;">{btn(WA, "Plantão time do Vale", False)}</td>
            </tr>
          </table>
        </td>
      </tr>

      <!-- CARDS (largura total, fundo preto) -->
      <tr>
        <td style="padding: 0; background-color: #090909; border-top: 2px solid #F2C65C;">
          <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%">
            <tr>
              {card("card-col", LP + "card_verao_2027", "02-card-verao-2027.jpg", "Verão 2027 com 17 piscinas quentes")}
              {card("card-col-last", LP + "card_outono_inverno_2027", "03-card-outono-inverno-2027.jpg", "Outono e Inverno 2027 com experiências únicas")}
            </tr>
          </table>
        </td>
      </tr>

      <!-- RODAPÉ (fundo preto): CONDIÇÕES EM ACORDEÃO -->
      <tr>
        <td style="padding: 26px 40px 32px 40px; background-color: #090909;" class="mobile-padding">
          <!-- Abre/fecha no Apple Mail, iOS, Samsung e webmails modernos; no Gmail/Outlook aparece aberto. -->
          <details style="border: 1px solid #38332B;">
            <summary style="cursor: pointer; padding: 14px 16px; font-family: {F}; font-size: 13px; line-height: 1.4; font-weight: 800; color: #F2C65C; list-style-position: inside;">Condições desta promoção:</summary>
            <p style="margin: 0; padding: 0 16px 16px 16px; font-family: Arial, Helvetica, sans-serif; font-size: 10.5px; line-height: 1.6; color: #A39D92; text-align: justify;">{cond}</p>
          </details>
        </td>
      </tr>

      <!-- RODAPÉ INSTITUCIONAL (igual ao e-mail de lançamento) -->
      <tr>
        <td style="background-color: #FFFFFF; padding: 32px 32px 30px 32px;" class="mobile-padding">
          <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%">
            <tr><td align="center" style="padding-bottom: 12px;">
              <a href="https://valesuico.com.br/?{UT}logo_rodape" target="_blank" style="text-decoration: none; display: inline-block;">
                <img src="https://petroniocesarr.github.io/email-vale-suico-vale-in-black-ultimo-dia/assets/logo-vale-suico.png" alt="Vale Suíço Resort" width="115" style="width: 115px; max-width: 115px; height: auto; display: block; margin: 0 auto;" border="0" />
              </a>
            </td></tr>
            <tr><td align="center" style="padding-bottom: 16px;">
              <p style="margin: 0; font-family: {F}; font-size: 12px; line-height: 1.5; font-weight: 700; color: #545D73;">Vale Suíço Resort, a 1 hora de São Paulo</p>
              <p style="margin: 3px 0 0 0; font-family: {F}; font-size: 11px; line-height: 1.5; color: #6B7389;">Rodovia Fernão Dias, KM 931 &middot; Itapeva - MG</p>
            </td></tr>
            <tr><td align="center" style="padding-bottom: 18px;">
              <p style="margin: 0; font-family: {F}; font-size: 11px; line-height: 1.55; color: #6B7389; text-align: center;">As reservas online pelo site estão disponíveis 24h. O atendimento com o time do Vale ocorre em horário comercial.</p>
            </td></tr>
            <tr><td align="center">
              <table role="presentation" border="0" cellpadding="0" cellspacing="0" align="center"><tr>
                {link("https://valesuico.com.br/?" + UT + "rodape_site", "Site Oficial")}{dot}{link("https://www.instagram.com/valesuico/", "Instagram @valesuico")}{dot}{link(MAPS, "Como Chegar")}
              </tr></table>
            </td></tr>
          </table>
        </td>
      </tr>

    </table>

    <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="600" class="email-wrapper" style="max-width: 600px; width: 100%; margin: 0 auto 24px auto; background-color: #FFFFFF;">
      <tr><td align="center" style="padding: 4px 20px 26px 20px; background-color: #FFFFFF; border-top: 1px solid #E4DDD0; font-family: Arial, Helvetica, sans-serif; font-size: 11px; line-height: 1.6; color: #6B7389; text-align: center;">
        Enviado por Vale Suíço Resort<br />
        Estrada do Monjolinho, S/N – Bairro do Monjolinho – Itapeva - MG (a 60 minutos de São Paulo)<br />
        Caso não queira mais receber estes e-mails, <a href="https://app.rdstation.email/descadastrar/*UUID*" target="_blank" style="color: #090909; text-decoration: underline;">cancele sua inscrição</a>.
      </td></tr>
    </table>

  </center>
</body>
</html>
'''
(J/'index.html').write_text(html, encoding='utf-8')
(J/'VALE-SUICO_EMAIL_VALE-IN-BLACK-ULTIMO-DIA.html').write_text(html, encoding='utf-8')
print('ok', len(cond))
