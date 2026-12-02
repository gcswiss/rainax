"""Landingpages für Kampagnen: /start/ (Gast oder Business?), /download/ (Gäste) und /business/ (Betriebe).

Wird von tools/build.py aufgerufen. Texte sind deutsch; die Übersetzungen stehen wie bei allen Seiten in tools/i18n.py.
"""

IOS_URL = "https://apps.apple.com/ch/app/mood-up-party-radar/id6748701886"
ANDROID_URL = "https://play.google.com/store/apps/details?id=com.mycompany.moodup"

ARROW = '<svg aria-hidden="true"><use href="#i-arrow"/></svg>'


def store_buttons(extra_class: str = "") -> str:
    return f"""<div class="stores{extra_class}" data-stores>
          <a class="store" data-store="ios" href="{IOS_URL}" target="_blank" rel="noopener" aria-label="Mood Up im App Store laden"><svg aria-hidden="true"><use href="#i-apple"/></svg><span><small>Laden im</small>App Store</span></a>
          <a class="store" data-store="android" href="{ANDROID_URL}" target="_blank" rel="noopener" aria-label="Mood Up bei Google Play laden"><svg aria-hidden="true"><use href="#i-play"/></svg><span><small>Jetzt bei</small>Google Play</span></a>
        </div>"""


def fan(left: str, mid: str, right: str, alt: str) -> str:
    return f"""<div class="hero__visual reveal" style="--d:120ms">
        <div class="rings" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
        <div class="fan" data-fan><div class="fan__in">
          <img class="f1" src="../img/{left}" width="640" height="1270" alt="">
          <img class="f3" src="../img/{right}" width="640" height="1270" alt="">
          <img class="f2" src="../img/{mid}" width="640" height="1270" alt="{alt}">
        </div></div>
      </div>"""


ICON = {
    "guest": '<path d="M9 18V6l11-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
    "biz": '<path d="M3 21h18M5 21V8l7-5 7 5v13"/><path d="M9 21v-6h6v6"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
    "target": '<circle cx="12" cy="12" r="2"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="10"/>',
    "photo": '<path d="M4 5h16v14H4z"/><path d="m4 15 4-4 4 4 3-3 5 5"/><circle cx="15.5" cy="9" r="1.5"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6M22 11h-6"/>',
    "pulse": '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
    "chart": '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-6"/>',
}


def icon(name: str, cls: str = "card__icon") -> str:
    return f'<div class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24">{ICON[name]}</svg></div>'


# --------------------------------------------------------------------------- /start/
def start_body() -> str:
    return f"""<section class="choose">
  <div class="container">
    <span class="eyebrow reveal">Find your vibe</span>
    <h1 class="reveal" style="--d:60ms">Willkommen bei Mood Up. <em>Wer bist du?</em></h1>
    <p class="choose__lead reveal" style="--d:120ms">Wähle aus, was zu dir passt.</p>
    <div class="choose__grid">
      <a class="choice reveal" href="../download/index.html" style="--d:160ms">
        {icon("guest", "choice__icon")}
        <span class="choice__tag">Gast</span>
        <h2>Ich will ausgehen.</h2>
        <p>Partys, Bars und Clubs in deiner Nähe live auf der Karte finden.</p>
        <span class="choice__cta">App laden {ARROW}</span>
      </a>
      <a class="choice choice--biz reveal" href="../business/index.html" style="--d:220ms">
        {icon("biz", "choice__icon")}
        <span class="choice__tag">Business</span>
        <h2>Ich habe eine Bar, einen Club oder organisiere Events.</h2>
        <p>Mehr Sichtbarkeit und mehr Gäste mit Mood Up.</p>
        <span class="choice__cta">Für Betriebe {ARROW}</span>
      </a>
    </div>
    <p class="choose__note reveal">Gratis für Gäste · Swiss made</p>
  </div>
</section>"""


# --------------------------------------------------------------------------- /download/
def download_body() -> str:
    return f"""<section class="hero hero--sub">
    <div class="container hero__grid">
      <div>
        <span class="eyebrow reveal">Für Gäste · Gratis</span>
        <h1 class="reveal" style="--d:60ms">Hol dir <em>Mood Up.</em></h1>
        <p class="hero__lead reveal" style="--d:120ms">Die Party-App für dein Handy: Sieh live, wo heute am meisten los ist, und finde Bars, Clubs und Events in deiner Nähe.</p>
        <div class="reveal" style="--d:180ms">{store_buttons(" stores--big")}</div>
        <div class="qr reveal" style="--d:240ms">
          <figure><img src="../assets/qr-ios.png" width="164" height="164" alt="QR-Code zum App Store"><figcaption>iPhone</figcaption></figure>
          <figure><img src="../assets/qr-android.png" width="164" height="164" alt="QR-Code zu Google Play"><figcaption>Android</figcaption></figure>
          <p>Am Computer? Scanne den Code mit deinem Handy.</p>
        </div>
      </div>
      {fan("screen-1.webp", "screen-3.webp", "screen-5.webp", "Mood Up App: Specials und Bars &amp; Clubs in deiner Nähe")}
    </div>
  </section>

  <section class="section">
    <div class="container">
      <span class="eyebrow reveal">So einfach geht's</span>
      <h2 class="lp-title reveal">In drei Schritten zur Party.</h2>
      <ol class="lp-steps lp-steps--3">
        <li class="reveal"><b>App laden</b><span>Gratis im App Store und bei Google Play.</span></li>
        <li class="reveal" style="--d:60ms"><b>Standort freigeben</b><span>Damit Mood Up dir zeigt, was in deiner Nähe los ist.</span></li>
        <li class="reveal" style="--d:120ms"><b>Party finden</b><span>Filter nach Musik, Alter und Stimmung – und los.</span></li>
      </ol>
    </div>
  </section>

  <section class="users" aria-labelledby="dl-users">
    <div class="container users__grid">
      <div class="users__head reveal">
        <span class="eyebrow">Für Users</span>
        <h2 id="dl-users">Die richtigen Orte. Zur richtigen <em>Zeit.</em></h2>
      </div>
      <ol class="users__list">
        <li class="reveal"><i>01</i><span>Live-Map mit personalisierten Empfehlungen</span></li>
        <li class="reveal"><i>02</i><span>Filter nach Musikstil, Alter &amp; Stimmung</span></li>
        <li class="reveal"><i>03</i><span>Events in der Nähe entdecken</span></li>
        <li class="reveal"><i>04</i><span>Lieblingslocations folgen</span></li>
        <li class="reveal"><i>05</i><span>Exklusive Inhalte erhalten</span></li>
      </ol>
    </div>
  </section>

  <section class="cta" id="download">
    <div class="container">
      <div class="cta__box cta__box--slim reveal">
        <div class="cta__text">
          <h2>Wo geht's heute ab?</h2>
          <p>Lade Mood Up gratis und finde es in Sekunden heraus.</p>
          {store_buttons(" stores--ink")}
        </div>
      </div>
      <p class="note reveal">Mehr über die App? <a href="../index.html#app">So funktioniert's</a> · Du hast eine Bar oder einen Club? <a href="../business/index.html">Mood Up für Betriebe</a></p>
    </div>
  </section>"""


# --------------------------------------------------------------------------- /business/
BIZ_FAQ = [
    ("Was kostet Mood Up für meinen Betrieb?",
     "Der Einstieg ist gratis: Location auf der Karte, Party-Erstellung, Chat-Funktion für Users und Followers sammeln. Mit Pro für CHF 49.90 pro Monat kommen Statistik (Views und Klicks), Followers anschreiben und Storys posten dazu."),
    ("Für wen ist Mood Up gedacht?", "Für Bars, Clubs und Veranstalter, die mehr Gäste erreichen und ihre Abende besser füllen wollen."),
    ("Kann ich meine Inhalte selbst bearbeiten?", "Ja. Deine Events und Specials erfasst und aktualisierst du selbst, schnell und unkompliziert."),
    ("Wer sieht meine Events?", "Deine Location und deine Partys erscheinen auf der Live-Map für Mood-Up-User in deiner Nähe. Mit Pro schreibst du deine Follower zusätzlich direkt an."),
    ("Wie kündige ich das Pro-Abo?", "Das Pro-Abo läuft monatlich. Du kannst es jederzeit über dein Stripe-Konto oder per E-Mail kündigen, die Kündigung gilt auf Ende der laufenden Abrechnungsperiode."),
]


def biz_cta(label: str = "Jetzt Kontakt aufnehmen", cls: str = "btn btn--pink", interest: str = "") -> str:
    data = f' data-interest="{interest}"' if interest else ""
    return f'<a class="{cls}" href="#kontakt" data-lead-cta{data}>{label} {ARROW}</a>'


def business_body() -> str:
    feats = [("photo", "Eigene Profilseite mit Bildern, Videos &amp; Infos"), ("users", "Follower aufbauen und langfristig binden"),
             ("bell", "Direkte Push-Nachrichten an Follower"), ("target", "Radius-Push für lokale Zielgruppen"),
             ("pulse", "Gezielte Ansprache nach Musikstil, Eventtyp &amp; Alter"), ("chart", "Höhere Auslastung")]
    cards = "\n".join(f'          <article class="card card--sm reveal" style="--d:{i * 50}ms">{icon(k)}<h3>{t}</h3></article>' for i, (k, t) in enumerate(feats))
    faq = "\n        ".join(f'<details class="reveal"><summary>{q}<i aria-hidden="true"></i></summary><p>{a}</p></details>' for q, a in BIZ_FAQ)
    return f"""<section class="hero hero--sub">
    <div class="container hero__grid">
      <div>
        <span class="eyebrow reveal">Für Bars, Clubs &amp; Veranstalter</span>
        <h1 class="reveal" style="--d:60ms">Mehr Gäste. <em>Volle Abende.</em></h1>
        <p class="hero__lead reveal" style="--d:120ms">Mood Up zeigt deine Location live auf der Karte, genau dann, wenn Leute entscheiden, wohin es geht. Starte gratis und erreiche Partygänger in deiner Nähe.</p>
        <div class="btn-row reveal" style="--d:180ms">{biz_cta()}<a class="btn btn--ghost" href="#preise">Preise ansehen</a></div>
        <p class="hero__meta reveal" style="--d:240ms">
          <span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Gratis-Eintrag</span>
          <span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Pro ab CHF 49.90 / Monat</span>
          <span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Swiss made</span>
        </p>
      </div>
      {fan("screen-1.webp", "screen-5.webp", "screen-4.webp", "Mood Up App: Profil einer Location mit Folgen, Gäste-Chat, Route und Anrufen")}
    </div>
  </section>

  <section class="section section--tight">
    <div class="container">
      <span class="eyebrow reveal">Warum Mood Up</span>
      <h2 class="lp-title reveal">Gäste entscheiden spontan. <em>Sei dort, wo sie suchen.</em></h2>
      <div class="why">
        <article class="why__item reveal">{icon("eye", "why__icon")}<h3>Sichtbar im richtigen Moment</h3><p>Wer ausgehen will, öffnet die Karte und sieht, wo heute was los ist. Deine Location ist mittendrin.</p></article>
        <article class="why__item reveal" style="--d:60ms">{icon("bell", "why__icon")}<h3>Direkter Draht zu deinen Gästen</h3><p>Follower erhalten deine Partys, Specials und Storys direkt aufs Handy.</p></article>
        <article class="why__item reveal" style="--d:120ms">{icon("target", "why__icon")}<h3>Gezielt in deiner Nähe</h3><p>Mit Radius-Push erreichst du Leute in deiner Umgebung, passend nach Musikstil, Eventtyp und Alter.</p></article>
      </div>
    </div>
  </section>

  <section class="clubs" aria-labelledby="biz-feat">
    <div class="container clubs__grid">
      <div class="reveal">
        <span class="eyebrow">Was du bekommst</span>
        <h2 id="biz-feat">Starke Präsenz. Direkte Kommunikation.</h2>
        <p class="clubs__lead">Deine Location erscheint auf der Live-Party-Map. Events erfasst und aktualisierst du schnell und unkompliziert, und Mood Up bringt sie zu den Partygängern in deiner Nähe.</p>
        {biz_cta("Kontakt aufnehmen", "btn btn--ink")}
      </div>
      <div class="cards">
{cards}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <span class="eyebrow reveal">So startest du</span>
      <h2 class="lp-title reveal">In vier Schritten auf der Karte.</h2>
      <ol class="lp-steps">
        <li class="reveal"><b>Anfrage senden</b><span>Fülle das Formular aus, wir melden uns bei dir.</span></li>
        <li class="reveal" style="--d:60ms"><b>Profil einrichten</b><span>Bilder, Videos und Infos zu deiner Location.</span></li>
        <li class="reveal" style="--d:120ms"><b>Events erfassen</b><span>Partys und Specials schnell und unkompliziert selbst eintragen.</span></li>
        <li class="reveal" style="--d:180ms"><b>Gefunden werden</b><span>Deine Location erscheint auf der Live-Map, Gäste folgen dir.</span></li>
      </ol>
      <div class="lp-center reveal">{biz_cta()}</div>
    </div>
  </section>

  <section class="section section--tight" id="preise" aria-labelledby="biz-price">
    <div class="container">
      <span class="eyebrow reveal">Preise</span>
      <h2 id="biz-price" class="lp-title reveal">Einfach starten. Mehr mit <em>Pro.</em></h2>
      <div class="plans">
        <article class="plan reveal">
          <span class="plan__tag">Gratis</span>
          <h3 class="plan__price">CHF 0</h3>
          <p class="plan__sub">Alles, um gefunden zu werden.</p>
          <ul class="ticks"><li>Location auf der Karte</li><li>Party-Erstellung</li><li>Chat-Funktion für Users</li><li>Followers sammeln</li></ul>
          {biz_cta("Gratis starten", "btn btn--pink", "gratis")}
        </article>
        <article class="plan plan--pink reveal" style="--d:80ms">
          <span class="plan__tag">Pro</span>
          <h3 class="plan__price">CHF 49.90<small> / Monat</small></h3>
          <p class="plan__sub">Alles aus Gratis, dazu:</p>
          <ul class="ticks"><li>Statistik: Views und Klicks</li><li>Followers anschreiben</li><li>Storys posten</li></ul>
          {biz_cta("Pro anfragen", "btn btn--ink", "pro")}
        </article>
      </div>
    </div>
  </section>

  <section class="brand-band brand-band--cta" aria-labelledby="biz-band">
    <div class="container">
      <h2 id="biz-band" class="reveal">Bereit für mehr Gäste?</h2>
      <div class="brand-band__row">
        <p class="reveal">Schreib uns. Wir melden uns so schnell wie möglich.</p>
        <div class="reveal">{biz_cta("Jetzt Kontakt aufnehmen", "btn btn--ink")}</div>
      </div>
    </div>
  </section>

  <section class="faq" aria-labelledby="biz-faq">
    <div class="container faq__grid">
      <div class="reveal">
        <span class="eyebrow">Fragen</span>
        <h2 id="biz-faq">Gut zu wissen.</h2>
      </div>
      <div class="faq__list">
        {faq}
      </div>
    </div>
  </section>

  <section class="section section--tight lead-section" id="kontakt" aria-labelledby="biz-form">
    <div class="container contact">
      <div class="reveal">
        <span class="eyebrow">Kontakt</span>
        <h2 id="biz-form" class="lp-title">Lass uns sprechen.</h2>
        <p class="clubs__lead lead-section__lead">Erzähl uns kurz von deiner Location. Wir melden uns so schnell wie möglich.</p>
        <div class="contact__cards">
          <a class="ccard" href="mailto:info@mood-up.ch"><span>E-Mail</span><b>info@mood-up.ch</b></a>
          <a class="ccard" href="tel:+41715236881"><span>Telefon</span><b>+41 71 523 68 81</b></a>
        </div>
      </div>
      <form class="form reveal" data-lead data-to="info@mood-up.ch" data-subject="Business-Anfrage über mood-up.ch" data-err="Bitte fülle die markierten Felder aus." novalidate>
        <fieldset class="seg">
          <legend>Interesse</legend>
          <label><input type="radio" name="interest" value="Gratis" data-interest-value="gratis"><span>Gratis</span></label>
          <label><input type="radio" name="interest" value="Pro" data-interest-value="pro"><span>Pro</span></label>
          <label><input type="radio" name="interest" value="Noch unsicher" data-interest-value="offen" checked><span>Noch unsicher</span></label>
        </fieldset>
        <div class="field"><label for="l-name">Name <span class="req" aria-hidden="true">*</span></label><input id="l-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="l-biz">Betrieb / Location <span class="req" aria-hidden="true">*</span></label><input id="l-biz" name="business" autocomplete="organization" required></div>
        <div class="field-row">
          <div class="field"><label for="l-city">Ort <span class="req" aria-hidden="true">*</span></label><input id="l-city" name="city" autocomplete="address-level2" required></div>
          <div class="field"><label for="l-phone">Telefon (optional)</label><input id="l-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="l-mail">E-Mail <span class="req" aria-hidden="true">*</span></label><input id="l-mail" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="l-msg">Nachricht (optional)</label><textarea id="l-msg" name="message" rows="4"></textarea></div>
        <p class="err" data-lead-err hidden role="alert">Bitte fülle die markierten Felder aus.</p>
        <button class="btn btn--pink" type="submit">Anfrage senden {ARROW}</button>
        <p class="form__note">Öffnet dein E-Mail-Programm mit der fertigen Anfrage an info@mood-up.ch.</p>
      </form>
    </div>
  </section>

  <div class="sticky-cta" data-sticky-cta hidden>
    <span>Mehr Gäste mit Mood Up</span>
    {biz_cta("Kontakt aufnehmen", "btn btn--pink btn--sm")}
  </div>"""
