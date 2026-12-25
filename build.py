#!/usr/bin/env python3
"""Generate the English and Spanish pages of terrabytesensor.com.

Edit the copy in the EN / ES dictionaries below, then run:

    python3 build.py

It writes index.html, privacy.html, thanks.html (English, the default)
and es/index.html, es/privacidad.html, es/gracias.html (Spanish).
"""
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://terrabytesensor.com"
EMAIL = "terrabytesensor@gmail.com"
FORM_ACTION = f"https://formsubmit.co/{EMAIL}"

SOURCES = {
    "ucanr": "https://ucanr.edu/site/irrigation-and-nutrient-management/soil-moisture-sensors",
    "ucdavis": "https://caes.ucdavis.edu/node/1476",
    "lnm": "https://localnewsmatters.org/2026/06/28/monterey-county-backs-regional-approach-to-combat-salinas-valley-seawater-intrusion/",
    "smallfarms": "https://ucanr.edu/program/uc-small-farms-network/sgma",
    "swb": "https://waterboards.ca.gov/water_issues/programs/sgma/index.html",
}

EN = dict(
    lang="en",
    prefix="",
    home="index.html",
    privacy="privacy.html",
    thanks="thanks.html",
    other_label="Español",
    other_lang="es",
    title="TerraByte | Soil moisture sensors that help growers save water",
    description="TerraByte is developing solar-powered soil moisture sensors for California growers. Data from the ground up.",
    skip="Skip to content",
    nav_water="Why water", nav_how="How it works", nav_about="About", nav_contact="Contact",
    cta="Join the field trial",
    eyebrow="Save water. Protect the crop.",
    h1="Data from the ground up.",
    lede="California&#8217;s groundwater rules keep getting tighter, and they&#8217;re written far from the field. We are building TerraByte to sit at root depth and show which blocks need water, so you stretch every drop on your own terms. Built for crops from strawberries to lettuce, and everything in between.",
    how_btn="How it works",
    panel_label="Example dashboard: Block 4 strawberries good, Block 9 iceberg water soon, Block 11 strawberries water now",
    panel_head="EXAMPLE SCREEN", panel_tag="APP COMING SOON",
    b1="Block 4 · Strawberries", b2="Block 9 · Iceberg", b3="Block 11 · Strawberries",
    good="Good", soon="Water soon", now="Water now",
    water_eyebrow="Why water",
    water_h2="Your water. Your call.",
    water_lede="Sacramento keeps adding rules on groundwater, and growers are the ones left to make them work. Under the state&#8217;s Sustainable Groundwater Management Act (SGMA), pumping limits are being set by plans drawn up a long way from your rows, and the State Water Board can step in and take over when it decides a local plan falls short. The best answer is your own data: proof of what each block actually needs, measured in your own soil, so the decisions stay with the people who know the ground.",
    f1="less water used in strawberry and almond trials when growers irrigated by soil moisture data, with no loss of yield. Savings that come from the field, not from a mandate. Those trials did not use TerraByte.",
    f1src="UC Agriculture and Natural Resources",
    f2="of the Pajaro Valley&#8217;s water use, about 4,600&#8211;5,100 acre-feet a year, could be saved without harming crops, a UC Davis team estimated. Overpumping there has let seawater into the aquifer.",
    f2src="UC Davis College of Agricultural and Environmental Sciences",
    f3="is the state&#8217;s deadline for the Salinas Valley&#8217;s 180/400-foot aquifer. If regulators don&#8217;t like the progress, the State Water Board can intervene, even as growers are already losing wells to seawater intrusion.",
    f3src="Local News Matters, June 2026",
    more=f'More reading: <a href="{SOURCES["smallfarms"]}">SGMA resources for small farms</a> (UC Small Farms Network), including a 2026 UC ANR and Community Alliance with Family Farmers report on how SGMA affects small-scale farmers, and the State Water Board&#8217;s <a href="{SOURCES["swb"]}">SGMA program page</a>.',
    how_eyebrow="How it works",
    how_h2="Every block, on one screen.",
    steps=[
        ("Stake it", "Push the sensor into the bed at root depth. Designed to run on solar power, with no trenching."),
        ("Sync it", "Designed for Bluetooth readings in the field. Remote access is planned."),
        ("Set it", "Choose the dry level for each crop. A full app with a map of your blocks is coming soon."),
        ("Water only what&#8217;s dry", "Planned: a text or phone notification when a block is dry, so the crew waters there and skips the blocks that don&#8217;t need it."),
    ],
    crop1_tag="Berries", crop1="Strawberries", crop1_body="Catch dry beds under plastic before fruit size suffers.",
    crop1_alt="Ripening strawberries on plastic-covered beds",
    crop2_tag="Leafy greens", crop2="Lettuce", crop2_body="Time each set by what the soil says, not the calendar.",
    crop2_alt="Sprinklers watering rows of lettuce",
    specs_eyebrow="The sensor",
    specs_h2="Simple hardware that stays out of your way.",
    specs=[
        ("Designed for solar", "Solar charging is planned."),
        ("Moisture at the roots", "Designed to measure soil moisture where the roots are drinking, not at the surface."),
        ("Sized to your crop", "We plan to test probe lengths for different root depths, from shallow lettuce to deeper-rooted crops."),
        ("Bluetooth first", "Designed for readings next to the block, with remote access planned."),
        ("Alerts planned", "A text or phone notification when a block crosses its dry level."),
        ("App coming soon", "A full app with a map of every block and per-crop settings is on the way."),
    ],
    ver_eyebrow="Field and home",
    ver_h2="One for the field. Two for home.",
    ver_intro="TerraByte started with houseplants and grew into a tool for farms. Every version reads moisture at the roots, and they share little else. Growers come first. The home versions, for house plants and for lawns, follow.",
    ver_labels=["Made for", "Where it goes", "How you read it", "Settings", "Alerts", "Power", "Status"],
    ver_g_tag="For growers", ver_g_title="The field sensor",
    ver_g_sub="Many sensors across a farm, so a crew knows which blocks to water.",
    ver_g=[
        "Commercial beds and blocks, from strawberries to lettuce.",
        "In the bed at root depth, outdoors all season.",
        "Every block on one screen, with a map of your blocks. App coming soon.",
        "A dry level for each crop and block.",
        "Planned: a text or phone notification when a block is dry.",
        "Designed for solar.",
        "Field trial first. Not on sale yet.",
    ],
    ver_g_btn="Join the field trial",
    ver_h_tag="For home &#183; House plants", ver_h_title="The plant sensor",
    ver_h_sub="One small sensor in a pot, so you know when to water.",
    ver_h=[
        "Pots and planters at home.",
        "In the pot, indoors or on the patio.",
        "A light on the sensor shows when to water. A phone app is planned.",
        "Choose the kind of plant.",
        "A glance at the light. No texts and no map.",
        "A small battery.",
        "Planned after the grower version. Not on sale yet.",
    ],
    ver_h_btn="Tell us you&#8217;re interested",
    ver_l_tag="For home &#183; Lawns", ver_l_title="The lawn sensor",
    ver_l_sub="A sensor in the turf, so you water only when the grass needs it.",
    ver_l=[
        "Home lawns and the people who take pride in them.",
        "In the turf, planned to sit low enough for a mower to pass over.",
        "A phone app that shows when the lawn needs water.",
        "Choose your type of grass.",
        "Planned: tell your sprinkler controller to skip a watering when the soil is still wet.",
        "A small battery.",
        "Planned after the grower version. Not on sale yet.",
    ],
    l_who="I am a",
    who_opts=["Grower", "House plant owner", "Lawn owner", "Other"],
    about_eyebrow="About",
    about_h2="Built by someone who saw the problem up close.",
    about=[
        "Tim built the first TerraByte sensor in 2022 for something much smaller than a farm: keeping houseplants alive at home.",
        "When he moved to Monterey in 2025, he saw the real water problems local growers face every season, and how much is riding on every irrigation call. He realized the same idea could do far more good in the field, so he rebuilt TerraByte for commercial growers.",
    ],
    pricing_eyebrow="Pricing",
    pricing_h2="Start with one block. Grow from there.",
    pricing_body="Not on sale yet. Tell us about your fields to be considered for the trial.",
    pricing_btn="Contact us",
    contact_h2="Plant a sensor. Save water.",
    contact_lede="Tell us what&#8217;s giving you trouble out there, and we&#8217;ll be in touch if your farm looks like a good fit for the trial.",
    form_subject="New TerraByte inquiry",
    l_name="Name", l_email="Email", l_phone="Phone (optional)",
    l_crops="What do you grow, and roughly how many acres? (optional)",
    l_message="What&#8217;s giving you trouble?",
    send="Send",
    consent_html='By sending this form you agree to our <a href="{privacy}">privacy notice</a>. We only use your details to reply to you.',
    footer_rights="TerraByte",
    footer_privacy="Privacy notice",
    photos="Photos: USDA, public domain. Reiter Berry Farms, Watsonville; Leafy Greens, Salinas Valley.",
    thanks_title="Thanks, we got your message",
    thanks_body="We&#8217;ll get back to you soon, usually within a day or two.",
    thanks_back="Back to the home page",
    privacy_title="Privacy notice",
)

ES = dict(
    lang="es",
    prefix="../",
    home="index.html",
    privacy="privacidad.html",
    thanks="gracias.html",
    other_label="English",
    other_lang="en",
    title="TerraByte | Sensores de humedad del suelo que ayudan a ahorrar agua",
    description="TerraByte está desarrollando sensores solares de humedad del suelo para los agricultores de California.",
    skip="Saltar al contenido",
    nav_water="Por qué el agua", nav_how="Cómo funciona", nav_about="Nosotros", nav_contact="Contacto",
    cta="Únase a la prueba de campo",
    eyebrow="Ahorre agua. Proteja su cosecha.",
    h1="Datos desde la raíz.",
    lede="Las reglas de agua subterránea en California son cada vez más estrictas, y se escriben lejos del campo. Estamos desarrollando TerraByte para colocarse a la profundidad de la raíz y mostrarle qué bloques necesitan agua, para que aproveche cada gota a su manera. Hecho para cultivos desde la fresa hasta la lechuga, y todo lo que hay en medio.",
    how_btn="Cómo funciona",
    panel_label="Panel de ejemplo: Bloque 4 fresas bien, Bloque 9 lechuga regar pronto, Bloque 11 fresas regar ya",
    panel_head="PANTALLA DE EJEMPLO", panel_tag="APP PRÓXIMAMENTE",
    b1="Bloque 4 · Fresas", b2="Bloque 9 · Lechuga", b3="Bloque 11 · Fresas",
    good="Bien", soon="Regar pronto", now="Regar ya",
    water_eyebrow="Por qué el agua",
    water_h2="Su agua. Su decisión.",
    water_lede="Sacramento sigue sumando reglas sobre el agua subterránea, y son los agricultores quienes tienen que hacerlas funcionar. Bajo la Ley de Gestión Sostenible del Agua Subterránea del estado (SGMA), los límites de bombeo se fijan con planes hechos muy lejos de sus surcos, y la Junta Estatal de Control de Recursos Hídricos puede intervenir y tomar el control cuando decide que un plan local no basta. La mejor respuesta son sus propios datos: prueba de lo que cada bloque realmente necesita, medida en su propio suelo, para que las decisiones queden en manos de quienes conocen la tierra.",
    f1="menos agua en pruebas con fresas y almendros cuando se regó según datos de humedad del suelo, sin pérdida de rendimiento. Ahorros que vienen del campo, no de un mandato. Esas pruebas no usaron TerraByte.",
    f1src="UC Agriculture and Natural Resources",
    f2="del agua que usa el Valle de Pájaro, unos 4,600&#8211;5,100 acres-pie al año, se podría ahorrar sin dañar los cultivos, según un equipo de UC Davis. El sobrebombeo ha dejado entrar agua de mar al acuífero.",
    f2src="UC Davis College of Agricultural and Environmental Sciences",
    f3="es la fecha límite del estado para el acuífero de 180/400 pies del Valle de Salinas. Si a los reguladores no les gusta el avance, la Junta Estatal puede intervenir, mientras los agricultores ya están perdiendo pozos por la intrusión de agua de mar.",
    f3src="Local News Matters, junio de 2026 (en inglés)",
    more=f'Más información (en inglés): <a href="{SOURCES["smallfarms"]}">recursos sobre SGMA para granjas pequeñas</a> (UC Small Farms Network), incluido un informe de 2026 de UC ANR y la Community Alliance with Family Farmers sobre cómo SGMA afecta a los pequeños agricultores, y la <a href="{SOURCES["swb"]}">página de SGMA de la Junta Estatal</a>.',
    how_eyebrow="Cómo funciona",
    how_h2="Todos sus bloques, en una sola pantalla.",
    steps=[
        ("Clávelo", "Entierre el sensor en la cama a la profundidad de la raíz. Diseñado para funcionar con energía solar, sin zanjas."),
        ("Conéctelo", "Diseñado para lecturas por Bluetooth en el campo. El acceso remoto está previsto."),
        ("Ajústelo", "Elija el nivel de sequedad para cada cultivo. Pronto habrá una app completa con un mapa de sus bloques."),
        ("Riegue solo lo seco", "Previsto: un mensaje de texto o una notificación en el teléfono cuando un bloque esté seco, para que la cuadrilla riegue ahí y se salte los que no lo necesitan."),
    ],
    crop1_tag="Bayas", crop1="Fresas", crop1_body="Detecte las camas secas bajo el plástico antes de que sufra el tamaño de la fruta.",
    crop1_alt="Fresas madurando en camas cubiertas de plástico",
    crop2_tag="Hojas verdes", crop2="Lechuga", crop2_body="Programe cada riego según lo que dice el suelo, no el calendario.",
    crop2_alt="Aspersores regando surcos de lechuga",
    specs_eyebrow="El sensor",
    specs_h2="Equipo sencillo que no le estorba.",
    specs=[
        ("Diseñado para energía solar", "La carga solar está prevista."),
        ("Humedad en la raíz", "Diseñado para medir la humedad del suelo donde beben las raíces, no en la superficie."),
        ("A la medida de su cultivo", "Planeamos probar sondas de distintos largos para distintas profundidades de raíz, desde la lechuga hasta cultivos más profundos."),
        ("Primero, Bluetooth", "Diseñado para lecturas junto al bloque, con acceso remoto previsto."),
        ("Alertas previstas", "Un mensaje de texto o una notificación cuando un bloque llegue a su nivel de sequedad."),
        ("App próximamente", "Viene en camino una app completa con un mapa de cada bloque y ajustes por cultivo."),
    ],
    ver_eyebrow="Campo y hogar",
    ver_h2="Una para el campo. Dos para el hogar.",
    ver_intro="TerraByte empezó con plantas de casa y creció hasta ser una herramienta para el campo. Todas las versiones miden la humedad en la raíz, y comparten poco más. Primero van los agricultores. Después vienen las versiones para el hogar: plantas de casa y césped.",
    ver_labels=["Hecho para", "Dónde va", "Cómo se lee", "Ajustes", "Alertas", "Energía", "Estado"],
    ver_g_tag="Para agricultores", ver_g_title="El sensor de campo",
    ver_g_sub="Muchos sensores en todo el rancho, para que la cuadrilla sepa qué bloques regar.",
    ver_g=[
        "Camas y bloques comerciales, desde fresas hasta lechuga.",
        "En la cama, a la profundidad de la raíz, al aire libre toda la temporada.",
        "Todos los bloques en una pantalla, con un mapa de sus bloques. App próximamente.",
        "Un nivel de sequedad para cada cultivo y bloque.",
        "Previsto: un mensaje de texto o una notificación cuando un bloque esté seco.",
        "Diseñado para energía solar.",
        "Primero la prueba de campo. Aún no está a la venta.",
    ],
    ver_g_btn="Únase a la prueba de campo",
    ver_h_tag="Para el hogar &#183; Plantas de casa", ver_h_title="El sensor para plantas",
    ver_h_sub="Un sensor pequeño en la maceta, para saber cuándo regar.",
    ver_h=[
        "Macetas y jardineras en casa.",
        "En la maceta, dentro de casa o en el patio.",
        "Una luz en el sensor indica cuándo regar. Está prevista una app para el teléfono.",
        "Elija el tipo de planta.",
        "Un vistazo a la luz. Sin mensajes de texto ni mapa.",
        "Una batería pequeña.",
        "Previsto después de la versión para agricultores. Aún no está a la venta.",
    ],
    ver_h_btn="Díganos que le interesa",
    ver_l_tag="Para el hogar &#183; Césped", ver_l_title="El sensor para césped",
    ver_l_sub="Un sensor en el césped, para regar solo cuando el pasto lo necesita.",
    ver_l=[
        "El césped de casa y quienes lo cuidan con orgullo.",
        "En el césped, previsto para quedar tan bajo que la podadora pase por encima.",
        "Una app en el teléfono que indica cuándo el césped necesita agua.",
        "Elija su tipo de pasto.",
        "Previsto: avisar a su controlador de riego que se salte un riego cuando el suelo siga húmedo.",
        "Una batería pequeña.",
        "Previsto después de la versión para agricultores. Aún no está a la venta.",
    ],
    l_who="Soy",
    who_opts=["Agricultor", "Dueño de plantas de casa", "Dueño de césped", "Otro"],
    about_eyebrow="Nosotros",
    about_h2="Hecho por alguien que vio el problema de cerca.",
    about=[
        "Tim construyó el primer sensor TerraByte en 2022 para algo mucho más pequeño que una granja: mantener vivas las plantas de su casa.",
        "Cuando se mudó a Monterey en 2025, vio los problemas reales de agua que enfrentan los agricultores locales cada temporada, y todo lo que está en juego en cada decisión de riego. Se dio cuenta de que la misma idea podía hacer mucho más bien en el campo, así que rediseñó TerraByte para agricultores comerciales.",
    ],
    pricing_eyebrow="Precios",
    pricing_h2="Empiece con un bloque. Crezca desde ahí.",
    pricing_body="Aún no está a la venta. Cuéntenos sobre sus campos para que lo consideremos para la prueba.",
    pricing_btn="Contáctenos",
    contact_h2="Plante un sensor. Ahorre agua.",
    contact_lede="Cuéntenos qué problemas tiene en el campo, y nos comunicaremos con usted si su campo parece adecuado para la prueba.",
    form_subject="Nueva consulta TerraByte (español)",
    l_name="Nombre", l_email="Correo electrónico", l_phone="Teléfono (opcional)",
    l_crops="¿Qué cultiva y aproximadamente cuántos acres? (opcional)",
    l_message="¿Qué problemas tiene?",
    send="Enviar",
    consent_html='Al enviar este formulario acepta nuestro <a href="{privacy}">aviso de privacidad</a>. Solo usamos sus datos para responderle.',
    footer_rights="TerraByte",
    footer_privacy="Aviso de privacidad",
    photos="Fotos: USDA, dominio público. Reiter Berry Farms, Watsonville; Leafy Greens, Valle de Salinas.",
    thanks_title="Gracias, recibimos su mensaje",
    thanks_body="Le responderemos pronto, por lo general en uno o dos días.",
    thanks_back="Volver a la página principal",
    privacy_title="Aviso de privacidad",
)

PRIVACY = {
    "en": f"""
<p><strong>Effective December 25, 2026.</strong> TerraByte is a sole proprietorship based in California. This notice explains what information this website collects and what we do with it.</p>
<h2>What we collect</h2>
<ul>
<li><strong>Information you send us.</strong> If you use the contact form or email us, we receive what you provide: your name, email address, and, if you choose, your phone number, whether you are a grower, a house plant owner or a lawn owner, what you grow, your acreage, and your message.</li>
<li><strong>Basic technical data.</strong> Like most websites, our hosting provider (GitHub Pages) and our font provider (Google Fonts) may record your IP address and browser details when you load a page, to deliver and secure the site. We do not use cookies, analytics or advertising trackers.</li>
</ul>
<h2>How we use it</h2>
<p>We use your information only to reply to you, arrange a field demo, and follow up about TerraByte. We do not sell or rent your information, and we do not share it with anyone except the services that help us receive it.</p>
<h2>Services that handle your information</h2>
<ul>
<li><strong>FormSubmit</strong> (formsubmit.co) receives contact form submissions and forwards them to our email.</li>
<li><strong>Google (Gmail)</strong> stores the emails we receive.</li>
<li><strong>GitHub Pages</strong> hosts this website. <strong>Google Fonts</strong> serves the site&#8217;s fonts.</li>
</ul>
<h2>How long we keep it</h2>
<p>We keep your messages only as long as we need them to work with you, and we delete them when you ask.</p>
<h2>Your choices</h2>
<p>You can ask us to show you, correct, or delete the information you have sent us at any time by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>. California residents may have additional rights under state law, and we will honor any such request.</p>
<h2>Children</h2>
<p>This website is meant for growers and businesses. We do not knowingly collect information from children under 13.</p>
<h2>Changes</h2>
<p>If we change this notice, we will update the date at the top of this page.</p>
<h2>Contact</h2>
<p>Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""",
    "es": f"""
<p><strong>Vigente desde el 25 de diciembre de 2026.</strong> TerraByte es una empresa individual con sede en California. Este aviso explica qué información recoge este sitio web y qué hacemos con ella.</p>
<h2>Qué recogemos</h2>
<ul>
<li><strong>La información que usted nos envía.</strong> Si usa el formulario de contacto o nos escribe un correo, recibimos lo que nos da: su nombre, su correo electrónico y, si lo desea, su teléfono, si es agricultor, dueño de plantas de casa o dueño de césped, lo que cultiva, sus acres y su mensaje.</li>
<li><strong>Datos técnicos básicos.</strong> Como la mayoría de los sitios web, nuestro proveedor de alojamiento (GitHub Pages) y nuestro proveedor de tipografías (Google Fonts) pueden registrar su dirección IP y datos de su navegador al cargar una página, para entregar y proteger el sitio. No usamos cookies, analítica ni rastreadores publicitarios.</li>
</ul>
<h2>Cómo la usamos</h2>
<p>Usamos su información solo para responderle, organizar una demostración en el campo y darle seguimiento sobre TerraByte. No vendemos ni alquilamos su información, y no la compartimos con nadie, salvo con los servicios que nos ayudan a recibirla.</p>
<h2>Servicios que manejan su información</h2>
<ul>
<li><strong>FormSubmit</strong> (formsubmit.co) recibe los envíos del formulario y los reenvía a nuestro correo.</li>
<li><strong>Google (Gmail)</strong> guarda los correos que recibimos.</li>
<li><strong>GitHub Pages</strong> aloja este sitio. <strong>Google Fonts</strong> proporciona las tipografías del sitio.</li>
</ul>
<h2>Cuánto tiempo la guardamos</h2>
<p>Guardamos sus mensajes solo mientras los necesitemos para trabajar con usted, y los borramos cuando nos lo pida.</p>
<h2>Sus opciones</h2>
<p>Puede pedirnos en cualquier momento ver, corregir o borrar la información que nos envió, escribiendo a <a href="mailto:{EMAIL}">{EMAIL}</a>. Los residentes de California pueden tener derechos adicionales bajo la ley estatal, y respetaremos cualquier solicitud de ese tipo.</p>
<h2>Menores</h2>
<p>Este sitio está pensado para agricultores y empresas. No recogemos a sabiendas información de menores de 13 años.</p>
<h2>Cambios</h2>
<p>Si cambiamos este aviso, actualizaremos la fecha al inicio de esta página.</p>
<h2>Contacto</h2>
<p>¿Preguntas? Escriba a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""",
}


def other_url(t, page):
    """Link to the same page in the other language."""
    pairs = {"home": ("index.html", "es/index.html"),
             "privacy": ("privacy.html", "es/privacidad.html"),
             "thanks": ("thanks.html", "es/gracias.html")}
    en, es = pairs[page]
    return f"es/{es[3:]}" if t["lang"] == "en" else f"../{en}"


def head(t, title, page, noindex=False):
    p = t["prefix"]
    canon_en = {"home": "/", "privacy": "/privacy.html", "thanks": "/thanks.html"}[page]
    canon_es = {"home": "/es/", "privacy": "/es/privacidad.html", "thanks": "/es/gracias.html"}[page]
    robots = '\n<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{t['description']}">{robots}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{t['description']}">
<meta property="og:image" content="{SITE}/images/hero-strawberry-field.jpg">
<link rel="alternate" hreflang="en" href="{SITE}{canon_en}">
<link rel="alternate" hreflang="es" href="{SITE}{canon_es}">
<link rel="alternate" hreflang="x-default" href="{SITE}{canon_en}">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap">
<link rel="stylesheet" href="{p}styles.css">
</head>
<body>
"""


def lang_switch(t, page):
    return (f'<a class="lang" href="{other_url(t, page)}" hreflang="{t["other_lang"]}" '
            f'lang="{t["other_lang"]}">{t["other_label"]}</a>')


def nav(t, page, on_home):
    h = "" if on_home else t["home"]
    return f"""  <header class="wrap nav">
    <a class="logo" href="{h}#top">Terra<span>Byte</span></a>
    <nav aria-label="Main">
      <a href="{h}#water">{t['nav_water']}</a>
      <a href="{h}#how">{t['nav_how']}</a>
      <a href="{h}#about">{t['nav_about']}</a>
      {lang_switch(t, page)}
      <a class="btn btn-accent" href="{h}#contact">{t['cta']}</a>
    </nav>
  </header>
"""


def footer(t):
    return f"""<footer class="wrap footer">
  <span>© <span id="year">2026</span> {t['footer_rights']} · terrabytesensor.com · <a href="{t['privacy']}">{t['footer_privacy']}</a></span>
  <span>{t['photos']}</span>
</footer>

<script>document.getElementById('year').textContent = new Date().getFullYear();</script>
</body>
</html>
"""


def home(t):
    p = t["prefix"]
    steps = "\n".join(
        f'    <li><span class="num">0{i}</span><h3>{a}</h3><p>{b}</p></li>'
        for i, (a, b) in enumerate(t["steps"], 1))
    specs = "\n".join(
        f'    <div class="spec"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["specs"])
    about = "\n".join(f"      <p>{x}</p>" for x in t["about"])
    def ver_rows(vals):
        return "\n".join(f"        <div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in zip(t["ver_labels"], vals))
    who = "".join(f'<option value="{o}">{o}</option>' for o in t["who_opts"])
    next_url = f"{SITE}/{'es/' if t['lang'] == 'es' else ''}{t['thanks']}"
    return head(t, t["title"], "home") + f"""
<a class="skip" href="#main">{t['skip']}</a>

<section class="hero" id="top">
  <img class="hero-bg" src="{p}images/hero-strawberry-field.jpg" alt="" aria-hidden="true">
{nav(t, "home", True)}
  <div class="wrap hero-body" id="main">
    <div class="hero-copy">
      <p class="eyebrow eyebrow-light">{t['eyebrow']}</p>
      <h1>{t['h1']}</h1>
      <p class="lede">{t['lede']}</p>
      <div class="actions">
        <a class="btn btn-accent btn-lg" href="#contact">{t['cta']}</a>
        <a class="btn btn-ghost-light btn-lg" href="#how">{t['how_btn']}</a>
      </div>
    </div>

    <div class="panel" role="img" aria-label="{t['panel_label']}">
      <div class="panel-head"><span>{t['panel_head']}</span><span>{t['panel_tag']}</span></div>
      <div class="block">
        <div class="block-row"><span>{t['b1']}</span><span class="pill pill-good">{t['good']}</span></div>
        <div class="bar"><div class="fill fill-good" style="width:64%"></div></div>
      </div>
      <div class="block">
        <div class="block-row"><span>{t['b2']}</span><span class="pill pill-soon">{t['soon']}</span></div>
        <div class="bar"><div class="fill fill-soon" style="width:38%"></div></div>
      </div>
      <div class="block">
        <div class="block-row"><span>{t['b3']}</span><span class="pill pill-now">{t['now']}</span></div>
        <div class="bar"><div class="fill fill-now" style="width:18%"></div></div>
      </div>
    </div>
  </div>
</section>

<section class="water" id="water">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">{t['water_eyebrow']}</p>
    <h2>{t['water_h2']}</h2>
    <p class="water-lede">{t['water_lede']}</p>
    <div class="facts">
      <article class="fact">
        <p class="fact-big">10&#8211;16%</p>
        <p>{t['f1']}</p>
        <a class="src" href="{SOURCES['ucanr']}">{t['f1src']}</a>
      </article>
      <article class="fact">
        <p class="fact-big">~10%</p>
        <p>{t['f2']}</p>
        <a class="src" href="{SOURCES['ucdavis']}">{t['f2src']}</a>
      </article>
      <article class="fact">
        <p class="fact-big">2040</p>
        <p>{t['f3']}</p>
        <a class="src" href="{SOURCES['lnm']}">{t['f3src']}</a>
      </article>
    </div>
    <p class="water-more">{t['more']}</p>
  </div>
</section>

<section class="wrap section" id="how">
  <p class="eyebrow">{t['how_eyebrow']}</p>
  <h2>{t['how_h2']}</h2>
  <ol class="steps">
{steps}
  </ol>
</section>

<section class="wrap crops" id="crops">
  <figure class="crop">
    <img src="{p}images/strawberries-watsonville.jpg" alt="{t['crop1_alt']}" loading="lazy">
    <figcaption><p class="eyebrow eyebrow-light">{t['crop1_tag']}</p><h3>{t['crop1']}</h3><p>{t['crop1_body']}</p></figcaption>
  </figure>
  <figure class="crop">
    <img src="{p}images/salinas-valley-sprinklers.jpg" alt="{t['crop2_alt']}" loading="lazy">
    <figcaption><p class="eyebrow eyebrow-light">{t['crop2_tag']}</p><h3>{t['crop2']}</h3><p>{t['crop2_body']}</p></figcaption>
  </figure>
</section>

<section class="wrap section" id="specs">
  <p class="eyebrow">{t['specs_eyebrow']}</p>
  <h2>{t['specs_h2']}</h2>
  <div class="specs">
{specs}
  </div>
</section>

<section class="wrap section" id="versions">
  <p class="eyebrow">{t['ver_eyebrow']}</p>
  <h2>{t['ver_h2']}</h2>
  <p class="ver-intro">{t['ver_intro']}</p>
  <div class="versions">
    <article class="version version-grower">
      <p class="eyebrow eyebrow-light">{t['ver_g_tag']}</p>
      <h3>{t['ver_g_title']}</h3>
      <p class="ver-sub">{t['ver_g_sub']}</p>
      <dl>
{ver_rows(t['ver_g'])}
      </dl>
      <a class="btn btn-accent" href="#contact">{t['ver_g_btn']}</a>
    </article>
    <article class="version version-home">
      <p class="eyebrow">{t['ver_h_tag']}</p>
      <h3>{t['ver_h_title']}</h3>
      <p class="ver-sub">{t['ver_h_sub']}</p>
      <dl>
{ver_rows(t['ver_h'])}
      </dl>
      <a class="btn btn-outline" href="#contact">{t['ver_h_btn']}</a>
    </article>
    <article class="version version-home">
      <p class="eyebrow">{t['ver_l_tag']}</p>
      <h3>{t['ver_l_title']}</h3>
      <p class="ver-sub">{t['ver_l_sub']}</p>
      <dl>
{ver_rows(t['ver_l'])}
      </dl>
      <a class="btn btn-outline" href="#contact">{t['ver_h_btn']}</a>
    </article>
  </div>
</section>

<section class="about" id="about">
  <div class="wrap about-inner">
    <div>
      <p class="eyebrow">{t['about_eyebrow']}</p>
      <h2>{t['about_h2']}</h2>
    </div>
    <div class="about-copy">
{about}
    </div>
  </div>
</section>

<section class="wrap section" id="pricing">
  <p class="eyebrow">{t['pricing_eyebrow']}</p>
  <h2>{t['pricing_h2']}</h2>
  <div class="pricing-cta">
    <p>{t['pricing_body']}</p>
    <a class="btn btn-accent btn-lg" href="#contact">{t['pricing_btn']}</a>
  </div>
</section>

<section class="cta" id="contact">
  <div class="wrap contact-inner">
    <div class="contact-copy">
      <h2>{t['contact_h2']}</h2>
      <p>{t['contact_lede']}</p>
      <p class="contact-alt"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <form class="form" action="{FORM_ACTION}" method="POST">
      <input type="hidden" name="_subject" value="{t['form_subject']}">
      <input type="hidden" name="_next" value="{next_url}">
      <input type="hidden" name="_template" value="table">
      <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="field"><label for="f-name">{t['l_name']}</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="f-email">{t['l_email']}</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-phone">{t['l_phone']}</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="f-who">{t['l_who']}</label><select id="f-who" name="i_am_a">{who}</select></div>
      <div class="field"><label for="f-crops">{t['l_crops']}</label><input id="f-crops" name="crops_and_acres" type="text"></div>
      <div class="field"><label for="f-message">{t['l_message']}</label><textarea id="f-message" name="message" rows="5" required></textarea></div>
      <p class="consent">{t['consent_html'].format(privacy=t['privacy'])}</p>
      <button class="btn btn-accent btn-lg" type="submit">{t['send']}</button>
    </form>
  </div>
</section>

""" + footer(t)


def simple_page(t, page, title, body):
    return head(t, f"{title} | TerraByte", page, noindex=(page == "thanks")) + f"""
<div class="page-top">
{nav(t, page, False)}</div>
<main class="wrap page" id="main">
<h1>{title}</h1>
{body}
</main>

""" + footer(t)


def write(rel, text):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("wrote", rel)


for t, base in ((EN, ""), (ES, "es/")):
    write(base + "index.html", home(t))
    write(base + t["privacy"], simple_page(t, "privacy", t["privacy_title"], PRIVACY[t["lang"]]))
    thanks_body = (f'<p class="page-lede">{t["thanks_body"]}</p>\n'
                   f'<p><a class="btn btn-accent btn-lg" href="{t["home"]}">{t["thanks_back"]}</a></p>')
    write(base + t["thanks"], simple_page(t, "thanks", t["thanks_title"], thanks_body))
