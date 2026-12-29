#!/usr/bin/env python3
"""Génère les pages HTML du site YesMoreBet.

Modifier les textes ici, puis lancer : python3 build.py
Les fichiers .html à la racine sont réécrits.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent

# Mettre False le jour où le site passe sur yesmorebet.fr
APERCU = False

TEL = "+33603328517"
TEL_AFF = "06 03 32 85 17"
WHATSAPP = "https://wa.me/33603328517"
MAIL = "contact@yesmorebet.fr"
INSTA = "https://www.instagram.com/yesmorebet/"
SITE = "https://yesmorebet.fr"

ICO_TEL = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
ICO_WA = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.4A8.4 8.4 0 1 1 21 11.5z"/></svg>'
ICO_MAIL = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>'
ICO_INSTA = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/></svg>'

NAV = [
    ("index.html", "Accueil"),
    ("tarifs.html", "Tarifs"),
    ("galerie.html", "Galerie"),
    ("faq.html", "FAQ"),
    ("contact.html", "Contact"),
]

# Pages par type de soirée et par ville (liens en bas de page et sur l'accueil)
SOIREES = [
    ("animation-casino-alpes-maritimes.html", "Animation casino dans le 06"),
    ("animation-casino-mariage.html", "Animation casino pour un mariage"),
    ("animation-casino-entreprise.html", "Animation casino en entreprise"),
]


def btn_appeler(cls="btn btn-or"):
    return f'<a class="{cls}" href="tel:{TEL}">{ICO_TEL}Appeler</a>'


def btn_whatsapp(cls="btn btn-ligne"):
    return f'<a class="{cls}" href="{WHATSAPP}">{ICO_WA}WhatsApp</a>'


def btn_mail(cls="btn btn-ligne"):
    return f'<a class="{cls}" href="mailto:{MAIL}">{ICO_MAIL}Email</a>'


def contact_bloc(titre="Parlons de votre soirée"):
    return f'''<section><div class="wrap"><div class="contact-bloc">
<div class="suits" aria-hidden="true">♦ ♠ ♥ ♣</div>
<h2>{titre}</h2>
<p>Pour recevoir votre devis gratuit, indiquez-moi la date, le lieu, le nombre d'invités et le type de soirée. Je vous réponds sous 24 à 48 h.</p>
<div class="btns">{btn_appeler()}{btn_whatsapp()}{btn_mail()}</div>
<p style="font-size:14px">{TEL_AFF} · {MAIL}</p>
</div></div></section>'''


def page(fichier, titre, description, corps, image="assets/img/og-yesmorebet.jpg", extra_head=""):
    nav = "\n".join(
        f'<a href="{f}"{" aria-current=page" if f == fichier else ""}>{t}</a>' for f, t in NAV
    )
    for signe in ":?!":
        corps = corps.replace(f" {signe}", f"\u00a0{signe}")
    robots = '<meta name="robots" content="noindex, nofollow">' if APERCU else '<meta name="robots" content="index, follow">'
    url = SITE + "/" + ("" if fichier == "index.html" else fichier)
    html = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{description}">
{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{image}">
<meta name="theme-color" content="#0E0E0E">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/playfair-display-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
{extra_head}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="site-header">
<div class="wrap">
<a class="logo" href="index.html">YesMoreBet <span>Event</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Menu principal">
{nav}
<a class="btn btn-or" href="contact.html">Me contacter</a>
</nav>
</div>
</header>
<main id="contenu">
{corps}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="cols">
<div>
<a class="logo" href="index.html">YesMoreBet <span>Event</span></a>
<p style="margin-top:12px">Animation casino 100 % fictif, sans argent réel, pour vos soirées privées, mariages et événements d'entreprise sur la Côte d'Azur.</p>
</div>
<div>
<h3>Le site</h3>
<ul>{"".join(f'<li><a href="{f}">{t}</a></li>' for f, t in NAV)}</ul>
</div>
<div>
<h3>Vos soirées</h3>
<ul>{"".join(f'<li><a href="{f}">{t}</a></li>' for f, t in SOIREES)}</ul>
</div>
<div>
<h3>Contact</h3>
<ul>
<li><a href="tel:{TEL}">{TEL_AFF}</a></li>
<li><a href="{WHATSAPP}">WhatsApp</a></li>
<li><a href="mailto:{MAIL}">{MAIL}</a></li>
<li><a href="{INSTA}">Instagram @yesmorebet</a></li>
</ul>
</div>
</div>
<div class="bas">
<span>© 2026 YesMoreBet Event · TVA non applicable, article 293 B du CGI</span>
<a href="mentions-legales.html">Mentions légales et confidentialité</a>
</div>
</div>
</footer>
<div class="barre-mobile">{btn_appeler()}{btn_whatsapp("btn btn-ligne")}</div>
<script>
(function(){{var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');if(!b)return;b.addEventListener('click',function(){{var o=n.classList.toggle('ouvert');b.setAttribute('aria-expanded',o?'true':'false');}});}})();
</script>
</body>
</html>
'''
    (ROOT / fichier).write_text(html, encoding="utf-8")
    print("écrit", fichier)


# ---------------------------------------------------------------- ACCUEIL
jsonld = {
    "@context": "https://schema.org",
    "@type": "EntertainmentBusiness",
    "name": "YesMoreBet Event",
    "description": "Animation casino fictif avec croupier professionnel pour soirées privées, mariages et événements d'entreprise sur la Côte d'Azur.",
    "url": SITE,
    "telephone": TEL,
    "email": MAIL,
    "image": SITE + "/assets/img/og-yesmorebet.jpg",
    "areaServed": ["Cannes", "Antibes", "Nice", "Grasse", "Mandelieu-la-Napoule", "Monaco", "Alpes-Maritimes", "Var"],
    "address": {"@type": "PostalAddress", "addressLocality": "Vallauris", "postalCode": "06220", "addressCountry": "FR"},
    "priceRange": "À partir de 450 €",
    "sameAs": [INSTA],
}

accueil = f'''
<section class="hero">
<img src="assets/img/blackjack-croupier-cartes.webp" alt="Croupier YesMoreBet à une table de blackjack avec cartes et jetons personnalisés" fetchpriority="high">
<div class="wrap">
<div class="suits" aria-hidden="true">♦ ♠ ♥ ♣</div>
<h1>L'animation casino fictif pour vos soirées sur la Côte d'Azur</h1>
<p class="lead">De vraies tables de casino, des jetons à nos couleurs et un croupier de métier. Soirées privées, mariages, anniversaires et événements d'entreprise.</p>
<div class="btns">{btn_appeler()}{btn_whatsapp()}<a class="btn btn-ligne" href="tarifs.html">Voir les tarifs</a></div>
</div>
</section>

<div class="wrap">
<div class="stats">
<div class="stat"><strong>8 ans</strong><span>en casino professionnel</span></div>
<div class="stat"><strong>100 %</strong><span>fictif et légal</span></div>
<div class="stat"><strong>Côte d'Azur</strong><span>Cannes, Antibes, Nice, Grasse</span></div>
<div class="stat"><strong>24 à 48 h</strong><span>pour votre devis gratuit</span></div>
</div>
</div>

<section>
<div class="wrap split">
<div class="texte">
<div class="kicker">Le concept</div>
<h2 class="titre">Un vrai casino, sans argent réel</h2>
<p class="lead">Chaque invité reçoit un jeton fictif de 100 en début de soirée, qu'il change à la table. Tout le monde part à égalité. Blackjack, roulette : je vous explique les règles, j'anime la table et je fais monter l'ambiance.</p>
<p style="margin-top:16px">Même ceux qui n'ont jamais mis les pieds dans un casino se prennent au jeu en quelques minutes. Personne ne perd d'argent, tout le monde passe un bon moment, et la soirée se termine par un classement des meilleurs joueurs.</p>
<div class="btns" style="margin-top:28px"><a class="btn btn-or" href="tarifs.html">Voir les formules</a></div>
</div>
<img src="assets/img/roulette-jetons-logo.webp" alt="Cylindre de roulette et piles de jetons sur le tapis YesMoreBet" loading="lazy">
</div>
</section>

<section class="alt">
<div class="wrap">
<div class="centre">
<div class="kicker">Les tables</div>
<h2 class="titre">Du matériel de casino professionnel</h2>
<p class="lead">Des tables fabriquées par un fabricant de matériel de casino, avec des tapis et des jetons aux couleurs YesMoreBet.</p>
</div>
<div class="cards">
<article class="card">
<img src="assets/img/table-blackjack-vue-dessus-sm.webp" alt="Table de blackjack YesMoreBet vue de dessus" loading="lazy">
<div class="corps"><h3>Blackjack</h3><p>Le grand classique. Six places assises, des règles simples, du suspense à chaque carte.</p></div>
</article>
<article class="card">
<img src="assets/img/croupier-roulette-lancer-sm.webp" alt="Croupier lançant la bille de la roulette" loading="lazy">
<div class="corps"><h3>Roulette</h3><p>Le cylindre qui tourne, la bille qui hésite, et toute la table qui retient son souffle.</p></div>
</article>
<article class="card">
<div class="bientot">Bientôt disponible</div>
<div class="corps"><h3>Course de chevaux</h3><p>Une nouvelle table arrive bientôt chez YesMoreBet. Rapide, drôle et accessible à tous.</p></div>
</article>
</div>
</div>
</section>

<section>
<div class="wrap split">
<img src="assets/img/guillaume-blackjack-sourire.webp" alt="Guillaume, croupier et fondateur de YesMoreBet, à sa table de blackjack" loading="lazy">
<div class="texte">
<div class="kicker">Qui suis-je</div>
<h2 class="titre">Guillaume, croupier de métier</h2>
<p class="lead">Après 8 ans en casino professionnel, j'ai créé YesMoreBet pour apporter cette expérience dans les événements privés de la Côte d'Azur.</p>
<p style="margin-top:16px">Je connais les jeux, les gestes et le rythme d'une vraie table. C'est moi que vous avez au téléphone, et c'est moi qui suis derrière la table le soir de votre événement.</p>
</div>
</div>
</section>

<section class="alt">
<div class="wrap">
<div class="centre">
<div class="kicker">Comment ça se passe</div>
<h2 class="titre">Une soirée clé en main</h2>
</div>
<div class="etapes">
<div class="etape"><b>1</b><h3>On en parle</h3><p>Vous m'appelez ou m'écrivez. On fait le point sur votre soirée, le lieu et le nombre d'invités.</p></div>
<div class="etape"><b>2</b><h3>Votre devis</h3><p>Je vous envoie un devis gratuit et sans engagement sous 24 à 48 h.</p></div>
<div class="etape"><b>3</b><h3>J'installe</h3><p>J'arrive avant vos invités avec tout le matériel et j'installe les tables.</p></div>
<div class="etape"><b>4</b><h3>Faites vos jeux</h3><p>J'anime la soirée, puis je range tout. Vous n'avez rien à gérer.</p></div>
</div>
<div class="tags">
<a href="animation-casino-mariage.html">Mariages</a><span>Anniversaires</span><a href="animation-casino-entreprise.html">Soirées d'entreprise</a><span>Soirées privées</span><span>EVG et EVJF</span><span>Soirées sur yacht</span><a href="animation-casino-alpes-maritimes.html">Partout dans le 06</a>
</div>
</div>
</section>
''' + contact_bloc()

page(
    "index.html",
    "Animation casino fictif sur la Côte d'Azur (06) | YesMoreBet Event",
    "Animation casino fictif avec croupier professionnel pour vos soirées privées, mariages et événements d'entreprise à Cannes, Antibes, Nice et sur toute la Côte d'Azur.",
    accueil,
    extra_head='<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>",
)

# ---------------------------------------------------------------- TARIFS
tarifs = f'''
<section>
<div class="wrap stack">
<div class="centre">
<div class="suits" aria-hidden="true">♦ ♠ ♥ ♣</div>
<h1 class="titre">Nos tarifs</h1>
<p class="lead">Une animation casino 100 % fictif, avec de vraies tables professionnelles et un croupier de métier. Après 8 ans en casino professionnel, j'ai créé YesMoreBet pour apporter cette expérience dans vos soirées sur la Côte d'Azur.</p>
</div>

<div class="bandeau">
<p class="grand">Tous nos prix sont indiqués « à partir de »</p>
<p>Chaque soirée fait l'objet d'un devis personnalisé, <strong>100 % gratuit et sans engagement</strong>, envoyé sous 24 à 48 h.</p>
</div>

<article class="offre">
<img src="assets/img/table-blackjack-vue-dessus.webp" alt="Table de blackjack YesMoreBet en jeu" loading="lazy">
<div class="corps">
<div class="infos">
<div class="kicker" style="margin:0">Conseillé jusqu'à 15 invités</div>
<h2>1 table, 1 croupier</h2>
<p>Blackjack ou Roulette, au choix</p>
<ul>
<li>Table professionnelle et croupier de métier</li>
<li>Jetons YesMoreBet personnalisés, 100 % fictifs</li>
<li>Installation et démontage</li>
</ul>
</div>
<div class="prix"><span class="apartir">À partir de</span><strong>790 €</strong><a class="btn btn-ligne" href="contact.html">Me contacter</a></div>
</div>
</article>

<article class="offre vedette">
<img src="assets/img/guillaume-croupier-roulette.webp" alt="Guillaume à la table de roulette YesMoreBet" loading="lazy">
<div class="corps">
<div class="infos">
<span class="badge">La plus demandée</span>
<div class="kicker" style="margin:0">Conseillé de 15 à 40 invités</div>
<h2>2 tables, 2 croupiers</h2>
<p>Blackjack et Roulette</p>
<ul>
<li>Tables professionnelles et croupiers de métier</li>
<li>Jetons YesMoreBet personnalisés, 100 % fictifs</li>
<li>Installation et démontage</li>
</ul>
</div>
<div class="prix"><span class="apartir">À partir de</span><strong>1 490 €</strong><a class="btn btn-or" href="contact.html">Me contacter</a></div>
</div>
</article>

<div class="teaser">
<div class="kicker" style="margin:0">À venir</div>
<h2>3 tables avec la Course de chevaux</h2>
<p class="it">Une nouvelle table arrive bientôt chez YesMoreBet...</p>
<p style="font-size:14px;color:var(--doux)">Pas encore disponible</p>
</div>

<div class="notes">
<p><b>Plus de 40 invités :</b> sur devis, contactez-moi.</p>
<p><b>Déplacement :</b> sans frais de Nice jusqu'à Mandelieu-la-Napoule, Grasse comprise. Plus loin, des frais peuvent s'ajouter.</p>
<p>Chaises non fournies, à prévoir par l'organisateur.</p>
<p class="tva">TVA non applicable, article 293 B du CGI</p>
</div>

<div class="discret">
<div class="infos">
<h2>Vous avez déjà le matériel ?</h2>
<p>Vous avez vos tables, vos cartes et vos jetons ? Je viens avec mon expérience de croupier de casino pour animer votre soirée. Je peux compléter avec mes jetons si besoin.</p>
</div>
<div class="prix"><span class="apartir">Croupier seul, à partir de</span><strong>450 €</strong><small>+ 400 € par croupier supplémentaire</small></div>
</div>

<div class="conditions">
<div>
<h2>Réservation</h2>
<p>Un acompte de 30 % confirme votre date. Le solde de 70 % est réglé en fin de prestation.</p>
</div>
<div>
<h2>Annulation</h2>
<div class="annul">
<span>Plus de 15 jours avant</span><b>100 % de l'acompte remboursé</b>
<span>Entre 15 et 7 jours avant</span><b>50 % remboursé</b>
<span>Moins de 7 jours avant</span><b>Acompte conservé</b>
<span>Annulation de ma part</span><b>100 % remboursé sous 5 jours ouvrés</b>
</div>
</div>
</div>
</div>
</section>
''' + contact_bloc()

page(
    "tarifs.html",
    "Tarifs | YesMoreBet Event, animation casino fictif",
    "Animation casino fictif à partir de 790 € pour une table avec croupier, 1 490 € pour deux tables. Devis gratuit et sans engagement sous 24 à 48 h.",
    tarifs,
)

# ---------------------------------------------------------------- GALERIE
photos = [
    ("blackjack-croupier-cartes", "Croupier à la table de blackjack YesMoreBet"),
    ("guillaume-croupier-roulette", "Guillaume à la table de roulette"),
    ("roulette-jetons-logo", "Cylindre de roulette et jetons sur le tapis YesMoreBet"),
    ("table-blackjack-vue-dessus", "Table de blackjack vue de dessus"),
    ("guillaume-blackjack-sourire", "Guillaume souriant à la table de blackjack"),
    ("cylindre-roulette-bille", "Lancer de bille dans le cylindre de roulette"),
    ("tapis-blackjack-yesmorebet", "Tapis de blackjack aux couleurs YesMoreBet"),
    ("croupier-roulette-lancer", "Croupier lançant la bille à la roulette"),
    ("jetons-yesmorebet-5-50", "Jetons YesMoreBet de 5 et 50"),
    ("roulette-main-logo", "Roulette et jetons sur le tapis YesMoreBet"),
    ("blackjack-table-jeu", "Partie de blackjack en cours"),
    ("roulette-mains-jetons", "Mises sur le tapis de roulette"),
    ("jetons-yesmorebet-gros-plan", "Jetons personnalisés YesMoreBet en gros plan"),
    ("blackjack-rack-jetons", "Croupier au rack de jetons du blackjack"),
    ("tapis-roulette-passe", "Tapis de roulette avec jetons"),
    ("jetons-roulette-piles", "Piles de jetons de roulette"),
    ("roulette-tapis-jetons", "Jetons sur les numéros de la roulette"),
]
galerie = '''
<section>
<div class="wrap">
<div class="centre">
<div class="suits" aria-hidden="true">♦ ♠ ♥ ♣</div>
<h1 class="titre">Galerie</h1>
<p class="lead">Les tables, les jetons et l'ambiance YesMoreBet.</p>
</div>
<div class="galerie">
''' + "\n".join(
    f'<img src="assets/img/{f}-sm.webp" alt="{a}" loading="lazy">' for f, a in photos
) + '''
</div>
</div>
</section>
''' + contact_bloc("Envie de voir ça à votre soirée ?")

page(
    "galerie.html",
    "Galerie | YesMoreBet Event",
    "Photos des tables de blackjack et de roulette YesMoreBet, des jetons personnalisés et du croupier en action.",
    galerie,
)

# ---------------------------------------------------------------- FAQ
faq_items = [
    ("C'est légal ?", "Oui. Les jetons sont 100 % fictifs et n'ont aucune valeur. Il n'y a jamais d'argent réel en jeu. C'est une animation de loisir, au même titre qu'un karaoké ou un photobooth."),
    ("Avec quoi jouent les invités ?", "Chaque invité reçoit un jeton fictif de 100 en début de soirée. À la table, le croupier lui fait la monnaie, par exemple 20 jetons de 5 ou 10 jetons de 10. Tout le monde part à égalité, et la soirée se termine par un classement des meilleurs joueurs."),
    ("Faut-il savoir jouer ?", "Pas du tout. J'explique les règles à chaque nouveau joueur, simplement et avec le sourire. En quelques minutes, tout le monde suit."),
    ("Combien de temps dure l'animation ?", "Ça dépend de plusieurs choses : l'ambiance, le nombre d'invités, le déroulé de votre soirée. Une animation peut durer 1 h 30, 2 heures, souvent plus. Le forfait va jusqu'à 4 heures. Si vous souhaitez que ça dure plus longtemps, on en parle ensemble et je l'intègre à votre devis."),
    ("Combien de temps pour l'installation ?", "Comptez environ 30 minutes avant l'arrivée des invités pour installer, et autant après pour tout ranger. Prévoyez-le dans votre planning."),
    ("De combien de place avez-vous besoin ?", "Environ 2,5 m sur 2,5 m pour une table de blackjack, et 3 m de diamètre pour la roulette. Le sol doit être plat."),
    ("Les chaises sont-elles fournies ?", "Non, elles sont à prévoir par l'organisateur. Comptez 6 chaises pour le blackjack. À la roulette, on joue debout."),
    ("Combien de tables pour mes invités ?", "Jusqu'à 15 invités, une table suffit. De 15 à 40 invités, je conseille deux tables. Au-delà de 40 invités, on en parle et je vous fais une proposition sur mesure."),
    ("Vous vous déplacez où ?", "Partout sur la Côte d'Azur : Cannes, Antibes, Nice, Grasse, Mandelieu, Monaco et alentours. Pour un événement plus loin, appelez-moi, on trouvera une solution."),
    ("Les prix incluent-ils le déplacement ?", "Oui, de Nice jusqu'à Mandelieu-la-Napoule, Grasse comprise. Plus loin, des frais peuvent s'ajouter, et ils sont indiqués dans votre devis avant que vous confirmiez."),
    ("Comment réserver ma date ?", "Un acompte de 30 % confirme votre date. Il vous protège, vous et votre date, et il me protège aussi en cas d'annulation de dernière minute. Le solde est réglé en fin de prestation."),
    ("Et si je dois annuler ?", "Plus de 15 jours avant : l'acompte est remboursé en totalité. Entre 15 et 7 jours avant : 50 % de l'acompte est remboursé. Moins de 7 jours avant : l'acompte est conservé. Si c'est moi qui annule, je vous rembourse 100 % sous 5 jours ouvrés."),
]
faq = '''
<section>
<div class="wrap">
<div class="centre">
<div class="suits" aria-hidden="true">♦ ♠ ♥ ♣</div>
<h1 class="titre">Questions fréquentes</h1>
<p class="lead">Une autre question ? Appelez-moi ou écrivez-moi sur WhatsApp.</p>
</div>
<div class="faq">
''' + "\n".join(
    f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in faq_items
) + '''
</div>
</div>
</section>
''' + contact_bloc()

faq_ld = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq_items
    ],
}
page(
    "faq.html",
    "FAQ | YesMoreBet Event, animation casino fictif",
    "Légalité, durée, installation, espace, déplacement, réservation : toutes les réponses sur l'animation casino fictif YesMoreBet.",
    faq,
    extra_head='<script type="application/ld+json">' + json.dumps(faq_ld, ensure_ascii=False) + "</script>",
)

# ---------------------------------------------------------------- CONTACT
contact = f'''
<section>
<div class="wrap">
<div class="centre">
<div class="suits" aria-hidden="true">♦ ♠ ♥ ♣</div>
<h1 class="titre">Contact</h1>
<p class="lead">Pour recevoir votre devis gratuit, indiquez-moi la date, le lieu, le nombre d'invités et le type de soirée. Je vous réponds sous 24 à 48 h.</p>
</div>
<div class="coord">
<a class="carte" href="tel:{TEL}">{ICO_TEL}<h2>Téléphone</h2><p>{TEL_AFF}</p><p>Tous les jours, de 10 h à 20 h</p></a>
<a class="carte" href="{WHATSAPP}">{ICO_WA}<h2>WhatsApp</h2><p>Écrivez-moi à tout moment</p><p>Le plus rapide pour un devis</p></a>
<a class="carte" href="mailto:{MAIL}">{ICO_MAIL}<h2>Email</h2><p>{MAIL}</p><p>Réponse sous 24 à 48 h</p></a>
</div>
<div class="coord" style="grid-template-columns:repeat(2,minmax(0,1fr))">
<div class="carte"><h2>Zone d'intervention</h2><p>Toute la Côte d'Azur : Cannes, Antibes, Nice, Grasse, Mandelieu, Monaco et alentours. Plus loin, on en parle.</p></div>
<a class="carte" href="{INSTA}">{ICO_INSTA}<h2>Instagram</h2><p>@yesmorebet</p></a>
</div>
</div>
</section>
'''
page(
    "contact.html",
    "Contact | YesMoreBet Event",
    "Contactez YesMoreBet par téléphone, WhatsApp ou email pour un devis gratuit d'animation casino fictif sur la Côte d'Azur.",
    contact,
)

# ---------------------------------------------------------------- PAGES PAR SOIREE ET PAR VILLE
def faq_bloc(items, titre="Vos questions"):
    return f'''<section class="alt"><div class="wrap">
<div class="centre"><h2 class="titre">{titre}</h2></div>
<div class="faq">''' + "\n".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in items) + '''</div>
<p class="centre" style="margin-top:24px"><a href="faq.html">Voir toutes les questions fréquentes</a></p>
</div></section>
'''


def service_ld(nom, description, fichier, zones):
    ld = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": nom,
        "description": description,
        "url": f"{SITE}/{fichier}",
        "areaServed": zones,
        "provider": {"@type": "EntertainmentBusiness", "name": "YesMoreBet Event", "url": SITE, "telephone": TEL},
    }
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"


ZONES = ["Cannes", "Antibes", "Nice", "Grasse", "Mandelieu-la-Napoule", "Monaco"]

# --- Alpes-Maritimes
zone = f'''
<section>
<div class="wrap split">
<div class="texte">
<div class="kicker">Côte d'Azur, Alpes-Maritimes, 06</div>
<h1 class="titre">Animation casino dans toutes les <span style="white-space:nowrap">Alpes-Maritimes</span></h1>
<p class="lead">De Mandelieu à Menton, j'installe de vraies tables de blackjack et de roulette là où vous recevez, et je les anime. Tout est 100 % fictif, sans argent réel.</p>
<p style="margin-top:16px">Mariage, anniversaire, EVG, EVJF, team building, comité d'entreprise ou soirée privée : dites-moi où et quand, je viens avec tout le matériel. Je suis basé à Vallauris, entre Cannes et Antibes.</p>
<div class="btns" style="margin-top:28px">{btn_appeler()}{btn_whatsapp()}</div>
</div>
<img src="assets/img/guillaume-croupier-roulette.webp" alt="Guillaume, croupier YesMoreBet, à la table de roulette" fetchpriority="high">
</div>
</section>

<section class="alt">
<div class="wrap">
<div class="centre">
<div class="kicker">Où je me déplace</div>
<h2 class="titre">Je viens sur toute la Côte d'Azur</h2>
</div>
<div class="etapes" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">
<div class="etape"><h3>Cannes, Le Cannet, Mandelieu</h3><p>Villas, appartements, hôtels et soirées pendant les congrès. Déplacement compris.</p></div>
<div class="etape"><h3>Antibes, Juan-les-Pins, Vallauris</h3><p>Soirées privées, anniversaires, et yachts à quai si la place et l'accès le permettent. Déplacement compris.</p></div>
<div class="etape"><h3>Sophia Antipolis, Valbonne, Biot</h3><p>Team building, repas d'équipe et comités d'entreprise, dans vos locaux ou au restaurant. Déplacement compris.</p></div>
<div class="etape"><h3>Nice, Cagnes, Villeneuve-Loubet</h3><p>Mariages, soirées d'entreprise et réceptions en salle ou à l'hôtel. Déplacement compris.</p></div>
<div class="etape"><h3>Grasse, Mougins, Mouans-Sartoux</h3><p>Mas, domaines et maisons avec jardin, pour un mariage ou une fête de famille. Déplacement compris jusqu'à Grasse.</p></div>
<div class="etape"><h3>Monaco, Menton et le Var</h3><p>Je viens aussi. Des frais de déplacement peuvent s'ajouter, et ils sont indiqués dans votre devis avant que vous confirmiez.</p></div>
</div>
</div>
</section>

<section>
<div class="wrap split">
<img src="assets/img/roulette-main-logo.webp" alt="Cylindre de roulette et jetons sur le tapis YesMoreBet" loading="lazy">
<div class="texte">
<div class="kicker">Avant de réserver</div>
<h2 class="titre">Ce que je vérifie avec vous</h2>
<p class="lead">Les tables font environ 2 mètres de long. Pour que tout se passe bien le jour J, j'ai besoin de connaître les lieux.</p>
<p style="margin-top:16px">Dites-moi s'il y a des escaliers ou un ascenseur, où je peux me garer pour décharger et si le sol est plat. Comptez environ 2,5 m sur 2,5 m pour le blackjack et 3 m de diamètre pour la roulette.</p>
<p style="margin-top:16px">Vous avez déjà vos tables, vos cartes et vos jetons ? Appelez-moi, je peux venir comme croupier seul, et ça vous coûte moins cher.</p>
<div class="btns" style="margin-top:28px"><a class="btn btn-or" href="tarifs.html">Voir les tarifs</a></div>
</div>
</div>
</section>
''' + faq_bloc([
    ("Le déplacement est-il compris ?", "Oui, de Nice jusqu'à Mandelieu-la-Napoule, Grasse comprise. Plus loin, des frais peuvent s'ajouter, et ils sont indiqués dans votre devis."),
    ("Ma ville n'est pas dans la liste, vous venez quand même ?", "Oui, la liste n'est pas complète. Appelez-moi ou écrivez-moi avec l'adresse, et je vous réponds."),
    ("Peut-on jouer dehors ?", "Oui, si le temps est sec, que le sol est plat et que les tables sont à l'abri du vent et de l'humidité. Prévoyez une solution à l'intérieur au cas où."),
    ("Combien de temps à l'avance faut-il réserver ?", "Je conseille 3 à 4 semaines, et un peu plus au printemps et en été."),
], "Vos questions sur le déplacement") + contact_bloc("Une date dans le 06 ?")
page(
    "animation-casino-alpes-maritimes.html",
    "Animation casino dans les Alpes-Maritimes (06) | YesMoreBet Event",
    "Animation casino fictif dans tout le 06 : Cannes, Nice, Antibes, Grasse, Sophia Antipolis, Monaco. Tables de blackjack et de roulette avec croupier professionnel.",
    zone,
    extra_head=service_ld("Animation casino fictif dans les Alpes-Maritimes", "Tables de blackjack et de roulette avec croupier professionnel, sans argent réel, sur toute la Côte d'Azur.", "animation-casino-alpes-maritimes.html", ZONES + ["Sophia Antipolis", "Alpes-Maritimes", "Var"]),
)

# --- Mariage
mariage = f'''
<section>
<div class="wrap split">
<div class="texte">
<div class="kicker">Mariages sur la Côte d'Azur</div>
<h1 class="titre">Une animation casino pour votre mariage</h1>
<p class="lead">Des tables de blackjack et de roulette pour que vos invités s'amusent et fassent connaissance, même ceux qui ne dansent pas. Sans argent réel.</p>
<p style="margin-top:16px">Dans un mariage, les deux familles et les groupes d'amis ne se connaissent pas toujours. Autour d'une table, on se parle vite : on compte ensemble, on s'encourage et on rigole.</p>
<div class="btns" style="margin-top:28px">{btn_appeler()}{btn_whatsapp()}</div>
</div>
<img src="assets/img/roulette-jetons-logo.webp" alt="Table de roulette YesMoreBet avec cylindre en bois et jetons colorés" fetchpriority="high">
</div>
</section>

<section class="alt">
<div class="wrap">
<div class="centre">
<div class="kicker">À quel moment ?</div>
<h2 class="titre">Trois moments où ça marche bien</h2>
</div>
<div class="etapes" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">
<div class="etape"><h3>Pendant le vin d'honneur</h3><p>Vous partez faire les photos, vos invités patientent. Les tables les occupent, et chacun passe quand il veut.</p></div>
<div class="etape"><h3>Après le repas</h3><p>À l'ouverture du bal, une partie des invités danse, l'autre joue. Personne ne reste assis à regarder sa montre.</p></div>
<div class="etape"><h3>La veille ou le lendemain</h3><p>Pour un dîner d'accueil ou un brunch en plus petit comité, une seule table suffit souvent.</p></div>
</div>
</div>
</section>

<section>
<div class="wrap split">
<img src="assets/img/blackjack-table-jeu.webp" alt="Partie de blackjack sur un tapis aux couleurs YesMoreBet" loading="lazy">
<div class="texte">
<div class="kicker">Côté organisation</div>
<h2 class="titre">Rien à gérer pour vous</h2>
<p class="lead">J'arrive avec tout le matériel, j'installe, j'anime et je range.</p>
<p style="margin-top:16px">Je me cale sur votre planning, avec votre wedding planner ou votre lieu de réception si vous en avez. Il me faut un sol plat, environ 2,5 m sur 2,5 m pour le blackjack et 3 m de diamètre pour la roulette. Prévoyez 6 chaises pour le blackjack, la roulette se joue debout.</p>
<p style="margin-top:16px">Si votre lieu de réception ou votre loueur fournit déjà les tables, je peux aussi venir seul pour les animer. C'est un tarif plus bas, dites-le-moi au téléphone.</p>
<div class="btns" style="margin-top:28px"><a class="btn btn-or" href="tarifs.html">Voir les tarifs</a></div>
</div>
</div>
</section>
''' + faq_bloc([
    ("Est-ce que ça convient à tous les invités ?", "Oui, il n'y a jamais d'argent en jeu et j'explique les règles à la table. Les grands-parents jouent aussi bien que les amis. Pour les enfants, c'est à vous et à leurs parents de décider."),
    ("Est-ce que ça gêne le DJ ou le repas ?", "Non. On choisit ensemble un coin un peu à l'écart de la piste, où l'on s'entend parler."),
    ("Quelle durée prévoir dans notre planning ?", "Pour un vin d'honneur, comptez environ 1 h 30. En soirée, on peut aller jusqu'à 4 heures dans le forfait."),
    ("Quand faut-il bloquer la date ?", "Dès que vous avez votre date et votre lieu. Les week-ends du printemps et de l'été partent en premier."),
], "Vos questions sur un mariage") + contact_bloc("Parlons de votre mariage")
page(
    "animation-casino-mariage.html",
    "Animation casino pour mariage, Côte d'Azur | YesMoreBet Event",
    "Occupez vos invités pendant le vin d'honneur ou la soirée : tables de blackjack et de roulette avec croupier professionnel, 100 % fictif, sur la Côte d'Azur.",
    mariage,
    extra_head=service_ld("Animation casino fictif pour mariage", "Tables de blackjack et de roulette avec croupier professionnel pour un mariage, sans argent réel.", "animation-casino-mariage.html", ZONES),
)

# --- Entreprise
entreprise = f'''
<section>
<div class="wrap split">
<div class="texte">
<div class="kicker">Entreprises et comités d'entreprise</div>
<h1 class="titre">Animation casino pour vos soirées d'entreprise</h1>
<p class="lead">Team building, soirée de fin d'année, repas d'équipe ou réception client : des tables de blackjack et de roulette avec un croupier de métier, sans argent réel.</p>
<p style="margin-top:16px">À la table, il n'y a plus de services ni de hiérarchie. Tout le monde a les mêmes jetons fictifs au départ, et les débutants s'en sortent aussi bien que les habitués.</p>
<div class="btns" style="margin-top:28px">{btn_appeler()}{btn_mail()}</div>
</div>
<img src="assets/img/blackjack-croupier-cartes.webp" alt="Croupier YesMoreBet à une table de blackjack" fetchpriority="high">
</div>
</section>

<section class="alt">
<div class="wrap">
<div class="centre">
<div class="kicker">Le déroulé</div>
<h2 class="titre">Une animation qui tient dans votre programme</h2>
</div>
<div class="etapes">
<div class="etape"><b>1</b><h3>J'installe</h3><p>Environ 30 minutes avant, dans vos locaux, au restaurant ou dans votre salle de séminaire.</p></div>
<div class="etape"><b>2</b><h3>Vos équipes arrivent</h3><p>Un mot de bienvenue, un jeton fictif pour chacun, et les premières parties démarrent.</p></div>
<div class="etape"><b>3</b><h3>Tout le monde joue</h3><p>J'explique les règles au fur et à mesure. On vient, on part, on revient quand on veut.</p></div>
<div class="etape"><b>4</b><h3>Le classement</h3><p>J'annonce les meilleurs joueurs, puis je range tout et je repars avec le matériel.</p></div>
</div>
</div>
</section>

<section>
<div class="wrap split">
<img src="assets/img/jetons-yesmorebet-gros-plan.webp" alt="Jetons personnalisés YesMoreBet dans leur rack" loading="lazy">
<div class="texte">
<div class="kicker">Côté pratique</div>
<h2 class="titre">Ce qu'il vous faut pour valider</h2>
<p class="lead">Je vous envoie un devis gratuit sous 24 à 48 h, clair et détaillé, à transmettre à votre direction ou à votre comité d'entreprise.</p>
<p style="margin-top:16px">Il n'y a jamais d'argent réel : les jetons sont fictifs et n'ont aucune valeur. J'en profite aussi pour rappeler aux joueurs les dangers bien réels des jeux d'argent.</p>
<p style="margin-top:16px">Votre entreprise ou votre comité a déjà du matériel de casino ? Je peux intervenir uniquement comme croupier, à un tarif plus bas. Je me déplace à Sophia Antipolis, Cannes, Nice, Antibes, Grasse et Monaco.</p>
<div class="btns" style="margin-top:28px"><a class="btn btn-or" href="tarifs.html">Voir les tarifs</a></div>
</div>
</div>
</section>
''' + faq_bloc([
    ("Peut-on l'organiser dans nos locaux ?", "Oui, s'il y a un sol plat et assez de place : environ 2,5 m sur 2,5 m pour le blackjack et 3 m de diamètre pour la roulette. Prévoyez 6 chaises."),
    ("Est-ce adapté à ceux qui n'aiment pas les jeux ?", "Oui. Personne n'est obligé de jouer, et beaucoup regardent d'abord avant de se lancer."),
    ("Que mettez-vous sur le devis ?", "La prestation, la durée, le déplacement et les conditions de réservation. La TVA n'est pas applicable, article 293 B du CGI."),
    ("Comment réserver la date ?", "Un acompte de 30 % confirme la date, et le solde est réglé en fin de prestation."),
], "Vos questions sur une soirée d'entreprise") + contact_bloc("Parlons de votre événement")
page(
    "animation-casino-entreprise.html",
    "Team building casino et soirée d'entreprise, Côte d'Azur | YesMoreBet",
    "Team building, soirée d'entreprise ou CSE sur la Côte d'Azur : tables de blackjack et de roulette avec croupier professionnel, 100 % fictif. Devis gratuit.",
    entreprise,
    extra_head=service_ld("Animation casino fictif en entreprise", "Tables de blackjack et de roulette avec croupier professionnel pour team building et soirées d'entreprise, sans argent réel.", "animation-casino-entreprise.html", ZONES + ["Sophia Antipolis"]),
)

# ---------------------------------------------------------------- MENTIONS LEGALES
legal = f'''
<section>
<div class="wrap legal">
<h1 class="titre">Mentions légales et confidentialité</h1>

<h2>Éditeur du site</h2>
<p>YesMoreBet Event, entreprise individuelle de Guillaume Peyrot.<br>
SIREN 801 748 914<br>
06220 Vallauris, France<br>
Téléphone : {TEL_AFF}<br>
Email : <a href="mailto:{MAIL}">{MAIL}</a><br>
TVA non applicable, article 293 B du CGI.<br>
Directeur de la publication : Guillaume Peyrot.</p>

<h2>Hébergement</h2>
<p>GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>

<h2>Activité</h2>
<p>YesMoreBet propose des animations de jeux de casino fictifs, à but uniquement ludique. Aucune mise d'argent réel n'est pratiquée. Les jetons utilisés n'ont aucune valeur et ne peuvent être échangés contre de l'argent.</p>

<h2>Propriété intellectuelle</h2>
<p>Les textes, photos et visuels de ce site appartiennent à YesMoreBet Event. Toute reproduction sans autorisation est interdite.</p>

<h2>Données personnelles</h2>
<p>Ce site ne contient aucun formulaire et ne dépose aucun cookie de suivi ou de publicité. Lorsque vous me contactez par téléphone, WhatsApp ou email, vos coordonnées servent uniquement à répondre à votre demande et à établir votre devis. Elles ne sont jamais vendues ni transmises à des tiers.</p>
<p style="margin-top:12px">Vous pouvez demander l'accès, la rectification ou la suppression de vos données à tout moment en écrivant à <a href="mailto:{MAIL}">{MAIL}</a>.</p>
</div>
</section>
'''
page(
    "mentions-legales.html",
    "Mentions légales | YesMoreBet Event",
    "Mentions légales et politique de confidentialité du site YesMoreBet Event.",
    legal,
)
