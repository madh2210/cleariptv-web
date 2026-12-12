#!/usr/bin/env python3
"""Genera las páginas de la web de ClearIPTV en español (raíz) e inglés (en/).

Uso: python3 _fuente/generar.py   (desde la carpeta Web)
Edita los textos aquí y vuelve a generar. GitHub Pages no publica las carpetas que empiezan por "_".
No toca demo/, trailer.html ni c.apk: las apps y las tiendas enlazan a esas URLs.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent

APP_STORE = "https://apps.apple.com/{cc}/app/id6829900472"
# TODO: poner el enlace directo de la ficha de Amazon (ASIN) cuando lo tengamos.
AMAZON = {"es": "https://www.amazon.es/s?k=ClearIPTV&i=mobile-apps",
          "en": "https://www.amazon.com/s?k=ClearIPTV&i=mobile-apps"}
GOOGLE_PLAY = None  # "https://play.google.com/store/apps/details?id=com.madh2210.cleariptv" cuando esté publicada
EMAIL = "info@innure.es"
EMPRESA = "Grupo Empresarial Innure S.L."

# Páginas equivalentes en cada idioma: (es, en)
PARES = {"inicio": ("index.html", "index.html"), "soporte": ("soporte.html", "support.html"),
         "privacidad": ("privacidad.html", "privacy.html"), "terminos": ("terminos.html", "terms.html")}

ICONOS = {
 "apple": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.37 12.6c.02 2.5 2.2 3.33 2.22 3.34-.02.06-.35 1.19-1.15 2.36-.69 1.01-1.41 2.02-2.54 2.04-1.11.02-1.47-.66-2.74-.66-1.27 0-1.67.64-2.72.68-1.09.04-1.92-1.09-2.62-2.1-1.42-2.06-2.51-5.83-1.05-8.37.73-1.26 2.02-2.06 3.42-2.08 1.07-.02 2.08.72 2.74.72.65 0 1.88-.89 3.17-.76.54.02 2.05.22 3.02 1.64-.08.05-1.8 1.05-1.78 3.14M14.29 4.69c.58-.7.97-1.68.86-2.65-.83.03-1.84.55-2.44 1.25-.53.62-1 1.62-.88 2.57.93.07 1.88-.47 2.46-1.17"/></svg>',
 "amazon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="3" y="5" width="18" height="12" rx="2"/><path d="M8 20h8M5.5 14.5c4 2 9 2 13 0"/></svg>',
 "play": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M5 3.5v17l14-8.5z"/></svg>',
}

FEAT_SVG = {
 "lista": '<path d="M4 6h16M4 12h10M4 18h7"/><path d="M17 15l3 3-3 3"/>',
 "guia": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 9v11M15 9v11"/>',
 "cine": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 4v16M17 4v16M3 9h4M3 15h4M17 9h4M17 15h4"/>',
 "qr": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/>',
 "airplay": '<path d="M5 17H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-1"/><path d="M12 15l5 6H7z"/>',
 "privado": '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
}

T = {
"es": {
 "lang": "es", "cc": "es", "otro": "English", "otro_lang": "en",
 "desc": "ClearIPTV es un reproductor de listas IPTV (M3U y Xtream Codes) para Apple TV, iPhone, iPad, Mac, Fire TV y Android TV, con guía de programación, películas y series. Sin cuentas ni seguimiento.",
 "nav": [("#funciones", "Funciones"), ("#premium", "Premium"), ("soporte.html", "Soporte")],
 "descargar": "Descargar",
 "app_store": ("Descárgalo en el", "App Store"), "amazon": ("Disponible en", "Amazon Appstore"),
 "play": ("Muy pronto en", "Google Play"),
 "eyebrow": "Reproductor IPTV",
 "h1": "Tu televisión, <em>clara</em>.",
 "lead": "Añade tu lista M3U o Xtream Codes y disfruta del directo, la guía, las películas y las series con una interfaz limpia, rápida y pensada para la tele.",
 "nota": "Gratis para empezar. ClearIPTV no incluye canales ni contenido.",
 "alt_hero": "Pantalla de inicio de ClearIPTV en Apple TV",
 "f_h": "Todo lo que esperas. Nada que estorbe.",
 "f_p": "Una app sencilla de verdad: abre, elige y a ver la tele.",
 "feats": [
  ("lista", "M3U y Xtream Codes", "Pega el enlace de tu lista o los datos de tu servidor. ClearIPTV ordena canales, películas y series por ti."),
  ("guia", "Guía de programación", "Mira qué echan ahora y después en todos tus canales, con la guía EPG de tu proveedor."),
  ("cine", "Películas y series", "Carátulas, sinopsis y puntuaciones para que elegir qué ver sea parte del plan."),
  ("qr", "Añade listas desde el móvil", "Escanea el código QR y escribe la lista en el móvil. Nada de teclear con el mando."),
  ("airplay", "AirPlay e imagen en imagen", "En iPhone y iPad, sigue viendo en una ventana flotante o mándalo a la tele."),
  ("privado", "Privado de serie", "Sin cuentas, sin anuncios y sin seguimiento. Tus listas se quedan en tu dispositivo."),
 ],
 "g_h": "En la tele, en el Mac y en tu bolsillo",
 "g_p": "La misma experiencia en cada pantalla, adaptada a cada una.",
 "caps": [("appletv-guia.jpg", "La guía en Apple TV"), ("mac-peliculas.jpg", "Películas en el Mac"),
          ("ipad-ficha.jpg", "Ficha de una película en iPad"), ("iphone-reproductor.jpg", "Reproductor en iPhone"), ("iphone-peliculas.jpg", "Películas en iPhone")],
 "devices": ["Apple TV", "iPhone y iPad", "Mac", "Fire TV", "Android TV", "Windows"],
 "p_h": "Empieza gratis. Pásate a Premium cuando quieras.",
 "p_p": "Un pago sencillo, sin sorpresas. Se gestiona desde la tienda de tu dispositivo.",
 "planes": [
  ("Gratis", "0 €", "", "Para probar sin prisa", ["1 lista", "Canales en directo y guía", "Películas y series", "10 favoritos", "30 minutos al día"], False),
  ("Premium anual", "14,99 €", "/año", "Con 1 semana de prueba gratis", ["Listas ilimitadas", "Sin límite de tiempo", "Favoritos ilimitados", "Todas las funciones", "Cancela cuando quieras"], True),
  ("Premium para siempre", "49,99 €", "", "Un solo pago", ["Todo lo de Premium", "Sin renovaciones", "Para siempre en tu cuenta de la tienda"], False),
 ],
 "fine": "Precios en España con IVA. Pueden variar según el país y la tienda. La suscripción se renueva sola salvo que la canceles al menos 24 horas antes desde los ajustes de tu cuenta de la tienda.",
 "faq_h": "Preguntas frecuentes",
 "faq": [
  ("¿ClearIPTV incluye canales?", "No. ClearIPTV es un reproductor: tú añades la lista que te da tu proveedor. No vendemos ni ofrecemos canales, y solo debes usar listas de contenido que tengas derecho a ver."),
  ("¿Qué formatos admite?", "Listas M3U y M3U8 por enlace, cuentas Xtream Codes (servidor, usuario y contraseña) y guías EPG en formato XMLTV."),
  ("¿Puedo usar mi compra en varios dispositivos?", "Sí, en los dispositivos que usen la misma cuenta de la tienda. Por ejemplo, Premium comprado en el App Store vale en tu iPhone, iPad, Apple TV y Mac. Usa «Restaurar compras» en Ajustes."),
  ("¿Recogéis algún dato?", "No. No pedimos cuenta ni usamos analíticas. Tus listas, favoritos y ajustes se guardan solo en tu dispositivo."),
 ],
 "faq_mas": "Más ayuda en la página de soporte",
 "contacto_h": "¿Necesitas ayuda?",
 "contacto_p": "Escríbenos y te respondemos lo antes posible.",
 "pie_desc": "Un reproductor de listas IPTV de " + EMPRESA + ". ClearIPTV no incluye canales ni contenido.",
 "pie_tmdb": "Este producto usa la API de TMDB, pero TMDB no lo respalda ni lo certifica.",
 "pie_links": [("soporte.html", "Soporte"), ("privacidad.html", "Privacidad"), ("terminos.html", "Términos de uso"), ("mailto:" + EMAIL, "Contacto")],
},
"en": {
 "lang": "en", "cc": "us", "otro": "Español", "otro_lang": "es",
 "desc": "ClearIPTV is an IPTV playlist player (M3U and Xtream Codes) for Apple TV, iPhone, iPad, Mac, Fire TV and Android TV, with a TV guide, movies and series. No accounts, no tracking.",
 "nav": [("#features", "Features"), ("#premium", "Premium"), ("support.html", "Support")],
 "descargar": "Download",
 "app_store": ("Download on the", "App Store"), "amazon": ("Available at", "Amazon Appstore"),
 "play": ("Coming soon to", "Google Play"),
 "eyebrow": "IPTV player",
 "h1": "Your TV, <em>crystal clear</em>.",
 "lead": "Add your M3U or Xtream Codes playlist and enjoy live TV, the guide, movies and series in a clean, fast interface built for the big screen.",
 "nota": "Free to start. ClearIPTV does not include any channels or content.",
 "alt_hero": "ClearIPTV home screen on Apple TV",
 "f_h": "Everything you expect. Nothing in the way.",
 "f_p": "A genuinely simple app: open it, pick something, watch.",
 "feats": [
  ("lista", "M3U and Xtream Codes", "Paste your playlist link or your server details. ClearIPTV sorts channels, movies and series for you."),
  ("guia", "TV guide", "See what's on now and next across all your channels, with your provider's EPG."),
  ("cine", "Movies and series", "Posters, plots and ratings, so choosing what to watch is part of the fun."),
  ("qr", "Add playlists from your phone", "Scan the QR code and type the playlist on your phone. No more typing with the remote."),
  ("airplay", "AirPlay and Picture in Picture", "On iPhone and iPad, keep watching in a floating window or send it to your TV."),
  ("privado", "Private by design", "No accounts, no ads, no tracking. Your playlists stay on your device."),
 ],
 "g_h": "On your TV, your Mac and in your pocket",
 "g_p": "The same experience on every screen, tailored to each one.",
 "caps": [("appletv-guia.jpg", "The guide on Apple TV"), ("mac-peliculas.jpg", "Movies on Mac"),
          ("ipad-ficha.jpg", "Movie details on iPad"), ("iphone-reproductor.jpg", "Player on iPhone"), ("iphone-peliculas.jpg", "Movies on iPhone")],
 "devices": ["Apple TV", "iPhone & iPad", "Mac", "Fire TV", "Android TV", "Windows"],
 "p_h": "Start free. Go Premium whenever you like.",
 "p_p": "Simple pricing, no surprises. Managed by your device's app store.",
 "planes": [
  ("Free", "€0", "", "Take your time", ["1 playlist", "Live channels and guide", "Movies and series", "10 favorites", "30 minutes a day"], False),
  ("Premium yearly", "€14.99", "/year", "Includes a 1-week free trial", ["Unlimited playlists", "No time limit", "Unlimited favorites", "Every feature", "Cancel anytime"], True),
  ("Premium lifetime", "€49.99", "", "One-time purchase", ["Everything in Premium", "No renewals", "Yours forever on your store account"], False),
 ],
 "fine": "Prices shown for Spain including VAT. They may vary by country and store. The subscription renews automatically unless cancelled at least 24 hours before the end of the period in your store account settings.",
 "faq_h": "Frequently asked questions",
 "faq": [
  ("Does ClearIPTV include channels?", "No. ClearIPTV is a player: you add the playlist your provider gives you. We don't sell or offer any channels, and you should only use playlists for content you have the right to watch."),
  ("Which formats are supported?", "M3U and M3U8 playlists by link, Xtream Codes accounts (server, username and password) and XMLTV EPG guides."),
  ("Can I use my purchase on several devices?", "Yes, on devices signed in to the same store account. For example, Premium bought on the App Store works on your iPhone, iPad, Apple TV and Mac. Use “Restore purchases” in Settings."),
  ("Do you collect any data?", "No. There's no account and no analytics. Your playlists, favorites and settings are stored only on your device."),
 ],
 "faq_mas": "More help on the support page",
 "contacto_h": "Need help?",
 "contacto_p": "Write to us and we'll get back to you as soon as we can.",
 "pie_desc": "An IPTV playlist player by " + EMPRESA + ". ClearIPTV does not include any channels or content.",
 "pie_tmdb": "This product uses the TMDB API but is not endorsed or certified by TMDB.",
 "pie_links": [("support.html", "Support"), ("privacy.html", "Privacy"), ("terms.html", "Terms of use"), ("mailto:" + EMAIL, "Contact")],
},
}


def otra_url(lang, clave):
    es, en = PARES[clave]
    return ("en/" + en) if lang == "es" else ("../" + es)


def botones(lang, pre):
    t = T[lang]
    out = [f'<a class="btn primary" href="{APP_STORE.format(cc=t["cc"])}">{ICONOS["apple"]}<span class="t"><small>{t["app_store"][0]}</small>{t["app_store"][1]}</span></a>',
           f'<a class="btn" href="{AMAZON[lang]}">{ICONOS["amazon"]}<span class="t"><small>{t["amazon"][0]}</small>{t["amazon"][1]}</span></a>']
    if GOOGLE_PLAY:
        out.append(f'<a class="btn" href="{GOOGLE_PLAY}">{ICONOS["play"]}<span class="t"><small>{"Disponible en" if lang == "es" else "Get it on"}</small>Google Play</span></a>')
    else:
        out.append(f'<span class="btn soon">{ICONOS["play"]}<span class="t"><small>{t["play"][0]}</small>{t["play"][1]}</span></span>')
    return '<div class="stores">' + "".join(out) + "</div>"


def pagina(lang, clave, titulo, cuerpo, extra_head="", inicio=False):
    t = T[lang]
    pre = "" if lang == "es" else "../"
    home = "index.html"
    nav = "".join(f'<a href="{(home if inicio is False and h.startswith("#") else "") + h}">{n}</a>' for h, n in t["nav"])
    pie = "".join(f'<a href="{h}">{n}</a>' for h, n in t["pie_links"])
    canon_es, canon_en = PARES[clave]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{titulo}</title>
<meta name="description" content="{t['desc']}">
<meta name="theme-color" content="#070A17">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:type" content="website">
<meta property="og:image" content="{pre}img/capturas/appletv-inicio.jpg">
<link rel="alternate" hreflang="es" href="{pre}{canon_es}">
<link rel="alternate" hreflang="en" href="{pre}en/{canon_en}">
<link rel="icon" type="image/png" href="{pre}img/favicon-64.png">
<link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png">
<link rel="stylesheet" href="{pre}css/site.css">
{extra_head}</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5AD8F5"/><stop offset="1" stop-color="#8B6CF6"/></linearGradient></defs></svg>
<header class="top"><div class="wrap">
<a class="brand" href="{home}"><img src="{pre}img/faro-512.png" alt=""><span><b>Clear</b>IPTV</span></a>
<nav class="nav">{nav}<a class="lang" href="{otra_url(lang, clave)}" hreflang="{t['otro_lang']}" lang="{t['otro_lang']}" onclick="try{{localStorage.setItem('lang','{t['otro_lang']}')}}catch(e){{}}">{t['otro']}</a></nav>
</div></header>
<main>
{cuerpo}
</main>
<footer><div class="wrap cols">
<div><a class="brand" href="{home}"><img src="{pre}img/faro-512.png" alt=""><span><b>Clear</b>IPTV</span></a>
<p style="max-width:440px;margin-top:14px">{t['pie_desc']}</p>
<p>{t['pie_tmdb']}</p>
<p>© 2026 {EMPRESA}</p></div>
<nav>{pie}</nav>
</div></footer>
</body>
</html>
"""


def inicio(lang):
    t = T[lang]
    pre = "" if lang == "es" else "../"
    feats = "".join(f'<div class="feat"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{FEAT_SVG[i]}</svg><h3>{h}</h3><p>{p}</p></div>' for i, h, p in t["feats"])
    c = t["caps"]
    fig = lambda f, cap: f'<figure><img src="{pre}img/capturas/{f}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
    planes = ""
    for nombre, precio, per, sub, items, best in t["planes"]:
        li = "".join(f"<li>{x}</li>" for x in items)
        planes += f'<div class="plan{" best" if best else ""}"><h3>{nombre}</h3><div class="price">{precio}<small>{per}</small></div><p class="sub">{sub}</p><ul>{li}</ul></div>'
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    sop = "soporte.html" if lang == "es" else "support.html"
    fid = "funciones" if lang == "es" else "features"
    devs = "".join(f"<span><i></i>{d}</span>" for d in t["devices"])
    cuerpo = f"""<section class="hero"><div class="wrap">
<img class="faro" src="{pre}img/faro-512.png" alt="ClearIPTV" width="148" height="148">
<div class="eyebrow">{t['eyebrow']}</div>
<h1>{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
{botones(lang, pre)}
<p class="note">{t['nota']}</p>
<img class="shot" src="{pre}img/capturas/appletv-inicio.jpg" alt="{t['alt_hero']}" width="1920" height="1080">
</div></section>

<section id="{fid}"><div class="wrap">
<div class="sec-head"><h2>{t['f_h']}</h2><p>{t['f_p']}</p></div>
<div class="features">{feats}</div>
</div></section>

<section class="band"><div class="wrap">
<div class="sec-head"><h2>{t['g_h']}</h2><p>{t['g_p']}</p></div>
<div class="gallery pair">{fig(*c[0])}{fig(*c[1])}</div>
<div class="gallery two">{fig(*c[2])}{fig(*c[4])}</div>
<div class="devices">{devs}</div>
</div></section>

<section id="premium"><div class="wrap">
<div class="sec-head"><h2>{t['p_h']}</h2><p>{t['p_p']}</p></div>
<div class="plans">{planes}</div>
<p class="fine">{t['fine']}</p>
<div class="stores" style="margin-top:32px">{botones(lang, pre)[len('<div class="stores">'):-len('</div>')]}</div>
</div></section>

<section class="band" id="{'soporte' if lang == 'es' else 'support'}"><div class="wrap">
<div class="sec-head"><h2>{t['faq_h']}</h2></div>
<div class="faq">{faq}</div>
<div class="contact"><h2 style="font-size:28px">{t['contacto_h']}</h2><p>{t['contacto_p']}</p>
<div class="stores"><a class="btn primary" href="mailto:{EMAIL}">{EMAIL}</a><a class="btn" href="{sop}">{t['faq_mas']}</a></div></div>
</div></section>"""
    # En la portada en español, quien no tenga el navegador en español va a la versión en inglés (una vez; respeta su elección).
    head = ""
    if lang == "es":
        head = """<script>try{var l=localStorage.getItem('lang');if(!l&&!/^es\\b/i.test((navigator.languages&&navigator.languages[0])||navigator.language||'es')&&!location.hash)location.replace('en/');}catch(e){}</script>
"""
    titulo = "ClearIPTV · Reproductor IPTV para Apple TV, iPhone, Mac y Fire TV" if lang == "es" else "ClearIPTV · IPTV player for Apple TV, iPhone, Mac and Fire TV"
    return pagina(lang, "inicio", titulo, cuerpo, head, inicio=True)


def doc(lang, clave, titulo, html):
    return pagina(lang, clave, titulo + " · ClearIPTV", f'<article class="doc">{html}</article>')


def leer(nombre):
    return (RAIZ / "_fuente" / "textos" / nombre).read_text(encoding="utf-8")


def main():
    (RAIZ / "en").mkdir(exist_ok=True)
    out = {
        "index.html": inicio("es"),
        "en/index.html": inicio("en"),
        "soporte.html": doc("es", "soporte", "Soporte", leer("soporte.es.html")),
        "en/support.html": doc("en", "soporte", "Support", leer("support.en.html")),
        "privacidad.html": doc("es", "privacidad", "Política de privacidad", leer("privacidad.es.html")),
        "en/privacy.html": doc("en", "privacidad", "Privacy policy", leer("privacy.en.html")),
        "terminos.html": doc("es", "terminos", "Términos de uso", leer("terminos.es.html")),
        "en/terms.html": doc("en", "terminos", "Terms of use", leer("terms.en.html")),
    }
    for ruta, html in out.items():
        (RAIZ / ruta).write_text(html, encoding="utf-8")
        print("escrito", ruta)


if __name__ == "__main__":
    main()
