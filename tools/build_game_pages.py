"""Builds the <body> of the game pages (earthlings.html, endlessrails.html)
from the GAMES data below: gallery, info panel, press, creator coverage,
timeline and credits. The <head> of each page (title, OG tags, JSON-LD)
is kept as is, so edit that directly in the HTML.

Usage, from the repo root:  python3 tools/build_game_pages.py

Only public/ is published, so this script stays off the website."""
import html
import re
import sys
from pathlib import Path

SITE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "public"
esc = html.escape

STEAM_SYMBOL = '''    <svg width="0" height="0" style="position:absolute" aria-hidden="true">
        <symbol id="steam-logo" viewBox="0 0 24 24">
            <path fill="currentColor" d="M11.979 0C5.678 0 .511 4.86.022 11.037l6.432 2.658c.545-.371 1.203-.59 1.912-.59.063 0 .125.004.188.006l2.861-4.142V8.91c0-2.495 2.028-4.524 4.524-4.524 2.494 0 4.524 2.031 4.524 4.527s-2.03 4.525-4.524 4.525h-.105l-4.076 2.911c0 .052.004.105.004.159 0 1.875-1.515 3.396-3.39 3.396-1.635 0-3.016-1.173-3.331-2.727L.436 15.27C1.862 20.307 6.486 24 11.979 24c6.627 0 11.999-5.373 11.999-12S18.605 0 11.979 0zM7.54 18.21l-1.473-.61c.262.543.714.999 1.314 1.25 1.297.539 2.793-.076 3.332-1.375.263-.63.264-1.319.005-1.949s-.75-1.121-1.377-1.383c-.624-.26-1.29-.249-1.878-.03l1.523.63c.956.4 1.409 1.5 1.009 2.455-.397.957-1.497 1.41-2.454 1.012H7.54zm11.415-9.303c0-1.662-1.353-3.015-3.015-3.015-1.665 0-3.015 1.353-3.015 3.015 0 1.665 1.35 3.015 3.015 3.015 1.663 0 3.015-1.35 3.015-3.015zm-5.273-.005c0-1.252 1.013-2.266 2.265-2.266 1.249 0 2.266 1.014 2.266 2.266 0 1.251-1.017 2.265-2.266 2.265-1.253 0-2.265-1.014-2.265-2.265z"/>
        </symbol>
        <symbol id="play-icon" viewBox="0 0 24 24">
            <path fill="currentColor" d="M8 5.14v13.72a1 1 0 0 0 1.52.85l10.6-6.86a1 1 0 0 0 0-1.7L9.52 4.29A1 1 0 0 0 8 5.14z"/>
        </symbol>
    </svg>'''

GAMES = {
    "endlessrails": {
        "name": "ENDLESS RAILS",
        "alt_name": "Endless Rails",
        "release": ("2026-09-29", "2026 September 29"),
        "summary": "Endless Rails is an isometric bullet heaven roguelite where you defeat hordes of monsters with your drones to protect your train as it rolls through the wasteland.",
        "trailer": "https://www.youtube.com/watch?v=7UaIv8Gmw-g",
        "vgc": ("https://videogamescritic.com/game/endless-rails-4601120?utm_source=vgc-badge&utm_medium=embed&utm_campaign=compact",
                "https://videogamescritic.com/badge/game/4601120.svg"),
        "steam": "https://store.steampowered.com/app/4601120/Endless_Rails/",
        "presskit": "https://drive.google.com/drive/folders/1xZDVHPRljWwAWrLhWExbO_7CZgFit_6S?usp=sharing",
        "shot_full": "screenshots/endlessrails/{i}.jpg",
        "shot_thumb": "screenshots/endlessrails/thumbs/{i}.jpg",
        "about": [
            "Endless Rails is an isometric bullet heaven roguelite. Command a fleet of drones as they orbit your train, tearing through swarms of enemies that try to derail your journey across a hostile wasteland.",
            "Every run, you pick your loadout, upgrade your drones, and push deeper into the rails. The further you go, the crazier it gets.",
            "Fast-paced, chaotic, and endlessly replayable — one more run always turns into five.",
        ],
        # Order chosen by the studio (TheSixthAxis last on purpose).
        "press": [
            ("Engadget", "Feature", "EN", "Photography adventures, chaotic sheepherding and other new indie games worth checking out", "Oct 3, 2026",
             "https://www.engadget.com/2276442/photography-adventures-chaotic-sheepherding-and-other-new-indie-games-worth-checking-out/"),
            ("Spielemagazin.de", "Review", "DE", "Endless Rails Review", "Oct 2, 2026",
             "https://www.spielemagazin.de/spiele/reviews/endless-rails/38577"),
            ("InsertCoins.press", "Review", "EN", "Endless Rails: review", "Oct 1, 2026",
             "https://insertcoins.press/en/articles/endless-rails-test"),
            ("Geeks.guru", "Review", "FR", "Endless Rails", "",
             "https://www.geeks.guru/gg-jeux-video/jeux-video-action-reflexion/endless-rails"),
            ("PlayDome", "Review", "HU", "Könnyed roguelite vonatos lövöldözést kínál az Endless Rails", "Sep 30, 2026",
             "https://www.playdome.hu/hirek/65566/konnyed-roguelite-vonatos-lovoldozest-kinal-az-endless-rails"),
            ("TheSixthAxis", "Review", "EN", "Endless Rails Review", "Oct 12, 2026",
             "https://www.thesixthaxis.com/2026/10/12/endless-rails-review/"),
        ],
        # (video id, channel, title) from YouTube oEmbed on 2026-12-07
        "creators": [
            ("acQv8ABCkRM", "ProRogueBear", "This Is Basically BROTATO... But With TRAINS! - Endless Rails"),
            ("LvbKpak__go", "OHRye", "I Made The ULTIMATE Battle Train!"),
            ("WxOwXALXTF8", "Maxims Zweitkanal", "Tower Defense auf Schienen mit Drohnen?! | Endless Rails Ersteindruck"),
            ("KZ58AYtSMwI", "Gohjoe", "I exploded SPACE OGRES and POOP MONSTERS in this Action Roguelite Blitz!"),
            ("Xwuf32gElOM", "Stuff+", "On Track for Terrific Train Defence in... | Endless Rails"),
            ("LnLVOd_olh4", "Ultra C", "We Completely BROKE This Survival Roguelike! - Endless Rails"),
            ("FFjoFSav9UI", "CuCu Gaming", "Hívjatok csak Vitézy0015-nek 😂 🚂 🚄 (Endless Rails)"),
        ],
        "timeline": [
            ("2026-03", "March 2026", "Project Start"),
            ("2026-05", "May 2026", "Announcement"),
            ("2026-06", "June 2026", "Steam Next Fest"),
            ("2026-08", "Aug 2026", "Release Announcement"),
            ("2026-09", "Sept 2026", "Release"),
            ("2026-10", "Oct 2026", "Endless Rails @ {POLARIS} (Hamburg, DE)", "https://polaris-con.de/"),
            ("2026-12", "Dec 2026", "Endless Rails @ {PlayIT} (Budapest, HU)", "https://playit.hu/"),
        ],
        "credits": [
            ("Design & Programming", "Marcell Simó"),
            ("Art & Production", "Erik Dózsa"),
            ("Music", "Márton Hangácsi", "https://hangacsimarton.hu"),
            ("SFX (demo)", "Bruno Betko", "https://brunobetko.com"),
            ("PR", "Bonfire PR", "https://www.bonfirepr.co.uk/"),
        ],
    },
    "earthlings": {
        "name": "EARTHLINGS",
        "alt_name": "Earthlings",
        "release": None,  # no date announced yet
        "summary": "Earthlings is a side-scrolling real-time strategy game. Manage your colonies and survive disasters while you make weird monuments for a space delivery guy pretending to be your God.",
        "trailer": "https://www.youtube.com/watch?v=U0DZ998tXUk",
        "vgc": None,
        "steam": "https://store.steampowered.com/app/3508530/Earthlings/",
        "presskit": "https://drive.google.com/drive/folders/1Vx1As3CBFKReaDvgBvOS-QHeY47rWSSi?usp=share_link",
        # 4K originals stay in screenshots/earthlings/; the gallery shows 1920px copies
        "shot_full": "screenshots/earthlings/web/{i}.jpg",
        "shot_thumb": "screenshots/earthlings/thumbs/{i}.jpg",
        "about": [
            "A space delivery guy named G stopped by Earth to pick up his lost tablet. He decided to stay while he was here. Now he's making you create monuments that he sells across the galaxy as his own art, throwing unhinged tantrums whenever deadlines get missed.",
            "You're the only one who can see through his act, but your god-fearing Earthlings will need time to accept that their shady overlord is actually just a very anxious alien with a shipping job.",
            "So you'll play along by building settlements, managing your people, designing & shipping ridiculous monuments, while enduring supernatural events and continuously exploring to survive this chaos.",
        ],
        "press": [
            ("GS+", "News", "HU", "Rettenetesen cuki kolóniaépítős játékkal jelentkezik egy magyar stúdió", "May 13, 2025",
             "https://www.gsplus.hu/puli/rettenetesen-cuki-koloniaepitos-jatekkal-jelentkezik-egy-magyar-studio-366109.html"),
            ("PlayDome (new trailer)", "News", "HU", "Új előzetesen mutatja meg magát újra a hazai fejlesztésű Earthlings, a demo sincs már messze", "Jan 16, 2026",
             "https://www.playdome.hu/hirek/64586/uj-elozetesen-mutatja-meg-magat-ujra-a-hazai-fejlesztesu-earthlings-a-demo-sincs-mar-messze"),
            ("PlayDome (reveal)", "News", "HU", "Földönkívülieknek állítunk szobrot a magyar fejlesztésű Earthlingsben", "May 12, 2025",
             "https://www.playdome.hu/hirek/63593/foldonkivulieknek-allitunk-szobrot-a-magyar-fejlesztesu-earthlingsben"),
        ],
        # (video id, channel, title) from YouTube oEmbed on 2026-12-07
        "creators": [
            ("KbgTs0k-wOc", "RonEmpire", "Earthlings - Against the Storm meets Liftlands - Survival City Builder God Game - Full Gameplay"),
            ("UnxeEDnojD0", "Dracs Fantastic", "Earthlings Survival Game"),
            ("_ExSU3nsdcA", "Orbital Potato", "The Most CREATIVE God Game I've Played In Ages!"),
            ("gCY_wj92nZs", "Bögre Streamek", "Ez bizony egy MAGYAR indie játék! | Earthlings | 949"),
            ("J2axhL2qQnA", "Dzsek Rakétamérnök", "Earthlings - DEMO - Hogy MIT építsünk az Istennek??!!?"),
        ],
        "timeline": [
            ("2025-01", "Jan 2025", "Project Start"),
            ("2025-09", "Sept 2025", "Earthlings @ {Budapest Game Dev Day} (Budapest, HU)", "https://gamedevday.hu/"),
            ("2025-10", "Oct 2025", "Earthlings @ {POLARIS} (Hamburg, DE)", "https://polaris-con.de/"),
            ("2025-10", "Oct 2025", "Earthlings @ {Game Days} (Košice, SK) [[Best Indie Pitch Award!]]", "https://gamedays.sk/"),
            ("2026-01", "Jan 2026", "Demo Launch"),
            ("2026-03", "March 2026", "Project On Hold"),
        ],
        "credits": [
            ("Art", "Erik Dózsa"),
            ("Programming", "Marcell Simó"),
            ("Music", "Paul Zimmermann", "https://paul-zimmermann.com"),
            ("SFX", "Felix Barbarino", "https://www.felixbarbarino.com"),
        ],
    },
}

EXT = 'target="_blank" rel="noopener noreferrer"'


def award(html):
    """Turn [[Award name]] into a gold award label with a trophy."""
    return re.sub(r"\[\[(.+?)\]\]",
                  r'<strong class="award"><span aria-hidden="true">🏆</span> \1</strong>', html)


def linkify(text, url=None):
    """Escape text; with a url, link the part written as {Name} (or all of it).
    Text written as [[Award name]] becomes a gold award label."""
    if not url:
        return award(esc(text.replace("{", "").replace("}", "")))
    if "{" not in text:
        text = "{" + text + "}"
    before, rest = text.split("{", 1)
    name, after = rest.split("}", 1)
    return award(f'{esc(before)}<a href="{esc(url)}" {EXT}>{esc(name)}</a>{esc(after)}')


def body(g):
    out = []
    nav = []
    if g["press"]:
        nav.append(('#press', 'Press'))
    if g["creators"]:
        nav.append(('#coverage', 'Creator Coverage'))
    if g["timeline"]:
        nav.append(('#timeline', 'Timeline'))
    nav.append(('#credits', 'Credits'))
    nav.append(('#contact', 'Get in Touch'))
    nav_html = "\n".join(f'                <li><a href="{h}">{t}</a></li>' for h, t in nav)

    # Gallery
    thumbs = []
    for i in range(1, 11):
        full = g["shot_full"].format(i=i)
        active_cls = " is-active" if i == 1 else ""
        current_attr = ' aria-current="true"' if i == 1 else ""
        thumbs.append(
            f'                    <button class="gallery-thumb{active_cls}" type="button" '
            f'data-full="{full}" data-alt="{g["alt_name"]} screenshot {i}" aria-label="Show screenshot {i}"'
            f'{current_attr}>'
            f'<img src="{g["shot_thumb"].format(i=i)}" alt="" loading="lazy"></button>')
    first = g["shot_full"].format(i=1)

    vgc = ""
    if g["vgc"]:
        vgc = (f'\n                    <a class="vgc-badge" href="{esc(g["vgc"][0])}" {EXT}>'
               f'<img src="{g["vgc"][1]}" alt="{g["alt_name"]} VGC Score" height="28"></a>')
    if g["release"]:
        iso, label = g["release"]
        release = f'<span class="release">Release Date: <time datetime="{iso}">{label}</time></span>'
    else:  # no date yet: point to the demo instead
        release = '<span class="demo-available">Demo available on Steam</span>'

    out.append(f'''<body>
{STEAM_SYMBOL}

    <!-- Top Menu Bar -->
    <header class="header">
        <nav class="nav">
            <a href="index.html" class="logo"><img src="i_studio_logo.png" alt="Studio Monoblok"></a>
            <ul class="nav-links">
{nav_html}
            </ul>
        </nav>
    </header>

    <main>
        <!-- Top: screenshot gallery (left) + game info (right) -->
        <section class="game-hero container">
            <div class="gallery" data-gallery>
                <div class="gallery-main">
                    <img class="is-visible" src="{first}" alt="{g["alt_name"]} screenshot 1">
                    <img alt="" aria-hidden="true">
                </div>
                <div class="gallery-thumbs">
{chr(10).join(thumbs)}
                </div>
            </div>

            <div class="game-panel">
                <h1>{g["name"]}</h1>
                <div class="game-meta">
                    {release}{vgc}
                </div>
                <p class="game-summary">{esc(g["summary"])}</p>
                <div class="game-buttons">
                    <a href="{g["steam"]}" class="btn-steam" {EXT}><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#steam-logo"/></svg>View on Steam</a>
                    <a href="{g["trailer"]}" class="btn-secondary" {EXT}><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#play-icon"/></svg>View Trailer</a>
                    <a href="{g["presskit"]}" class="btn-secondary" {EXT}>Download Press Kit</a>
                </div>
            </div>
        </section>''')

    blocks = []
    if g["press"]:
        items = "\n".join(
            f'                    <li><a href="{esc(url)}" {EXT}>Endless Rails × {esc(outlet)}</a></li>'
            .replace("Endless Rails", g["alt_name"])
            for outlet, kind, lang, headline, date, url in g["press"])
        blocks.append(f'''            <section class="info-block" id="press">
                <h2 class="section-heading">Press</h2>
                <ul class="link-list">
{items}
                </ul>
            </section>''')
    if g["creators"]:
        items = "\n".join(
            f'                    <li><a href="https://www.youtube.com/watch?v={vid}" {EXT}>{esc(channel)} plays {esc(g["alt_name"])}</a></li>'
            for vid, channel, title in g["creators"])
        blocks.append(f'''            <section class="info-block" id="coverage">
                <h2 class="section-heading">Creator Coverage</h2>
                <ul class="link-list">
{items}
                </ul>
            </section>''')
    if g["timeline"]:
        items = "\n".join(
            f'                    <li><time datetime="{iso}">{label}</time><span>{linkify(*rest)}</span></li>'
            for iso, label, *rest in g["timeline"])
        blocks.append(f'''            <section class="info-block" id="timeline">
                <h2 class="section-heading">Project Timeline</h2>
                <ol class="timeline">
{items}
                </ol>
            </section>''')
    items = "\n".join(
        f'                    <div><dt>{esc(role)}</dt><dd>{linkify(name, *link)}</dd></div>'
        for role, name, *link in g["credits"])
    blocks.append(f'''            <section class="info-block" id="credits">
                <h2 class="section-heading">Credits</h2>
                <dl class="credits">
{items}
                </dl>
            </section>''')
    out.append("\n        <!-- Press, coverage, timeline, credits -->\n        <div class=\"info-grid container\">\n"
               + "\n\n".join(blocks) + "\n        </div>")

    out.append('''    </main>

    <!-- Get in Touch -->
    <section class="contact" id="contact">
        <h2>GET IN TOUCH</h2>
        <a href="mailto:studiomonoblok@gmail.com" class="btn">studiomonoblok@gmail.com</a>

        <div class="social-section">
            <h3>Follow Us</h3>
            <div class="social-links">
                <a href="https://www.youtube.com/@StudioMonoblok" target="_blank" rel="noopener noreferrer" aria-label="YouTube"><img src="i_youtube.png" alt="" loading="lazy"></a>
                <a href="https://www.tiktok.com/@studio.monoblok" target="_blank" rel="noopener noreferrer" aria-label="TikTok"><img src="i_tiktok.png" alt="" loading="lazy"></a>
                <a href="https://x.com/StudioMonoblok" target="_blank" rel="noopener noreferrer" aria-label="X/Twitter"><img src="i_x.png" alt="" loading="lazy"></a>
                <a href="https://www.instagram.com/StudioMonoblok" target="_blank" rel="noopener noreferrer" aria-label="Instagram"><img src="i_instagram.png" alt="" loading="lazy"></a>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <span>© Copyright 2026 Studio Monoblok. All Rights Reserved.</span>
        <a href="privacy-policy.html">Privacy Policy</a>
    </footer>

    <script src="js/game.js"></script>
</body>
</html>
''')
    return "\n".join(out)


for slug, g in GAMES.items():
    p = SITE / f"{slug}.html"
    s = p.read_text()
    already_built = "<style>" not in s
    head = s[: s.index("<body>")] if already_built else s[: s.index("    <style>")]
    if slug == "endlessrails":
        old = '"name": "Endless Rails Trailer",\n        "embedUrl": "https://www.youtube.com/embed/WRlh8gcpvtw"'
        head = head.replace(old, '"name": "Endless Rails - Official Launch Trailer",\n        "embedUrl": "https://www.youtube.com/embed/7UaIv8Gmw-g"')
    if not already_built:
        head += ('    <link rel="stylesheet" href="css/components.css">\n'
                 '    <link rel="stylesheet" href="css/game.css">\n</head>\n')
    p.write_text(head + body(g))
    print("wrote", p.name)
