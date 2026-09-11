#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ГЕНЕРАТОР САЙТА
Запуск:  python3 build.py
Скрипт пересобирает все .html из шаблонов ниже.

Зачем он нужен: шапка, подвал, калькулятор, тарифы и форма одинаковы на всех
страницах. Правите их ОДИН раз здесь — они обновляются на всех страницах сразу.
Если не хотите пользоваться скриптом, просто правьте готовые .html руками.
"""

import os, datetime

# ============================================================
# НАСТРОЙКИ — МЕНЯЙТЕ ЗДЕСЬ
# ============================================================
CFG = {
    "brand":    "Akadesium",                  # название
    "initial":  "A",                          # буква в логотипе
    "domain":   "https://www.akadesium.de",   # ваш домен без слэша в конце
    "phone":    "+49 176 45730276",
    "phone_raw":"+4917645730276",
    "whatsapp": "4917645730276",
    "whatsapp_display": "+49 176 45730276",
    "email":    "admin@akadesium.de",
    "ab_preis": "35",                         # минимальная цена за страницу
    "adresse":  "[Straße Nr., PLZ Ort, Deutschland]",
    # >>> ЗАМЕНИТЬ на свой адрес формы из Formspree: https://formspree.io → New Form →
    #     скопировать endpoint вида https://formspree.io/f/abcdwxyz
    "formspree": "https://formspree.io/f/xyeybaaq",
}

OUT = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()

# ============================================================
# ИКОНКИ (inline SVG, белые на синем круге)
# Меняются здесь один раз — применяются везде.
# ============================================================
def logo_mark(size=40):
    """Фирменный знак: перо в круге с градиентом. Меняется здесь один раз."""
    return (f'<svg class="mark" width="{size}" height="{size}" viewBox="0 0 44 44" fill="none" aria-hidden="true">'
            '<defs><linearGradient id="mg" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#7C8FF5"/><stop offset="1" stop-color="#3A52D2"/>'
            '</linearGradient></defs>'
            '<rect width="44" height="44" rx="13" fill="url(#mg)"/>'
            '<path d="M13 31c0-8 6-14 15-15-1 9-6 14-15 15z" fill="#fff" opacity=".95"/>'
            '<path d="M13 31c4-4 8-6 13-7" stroke="#3A52D2" stroke-width="1.6" stroke-linecap="round"/>'
            '<circle cx="30" cy="14" r="2.6" fill="#fff"/></svg>')


def svg(name, size=26):
    d = {
      "kappe":   '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5"/>',
      "stift":   '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/>',
      "chat":    '<path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 8.4 8.4 0 0 1-3.8-.9L3 20l1.3-4.2A8.4 8.4 0 0 1 12 3.1a8.4 8.4 0 0 1 9 8.4z"/>',
      "lupe":    '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
      "blitz":   '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>',
      "schloss": '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
      "schild":  '<path d="M12 3 4 6v6c0 4.5 3.2 8.6 8 9.7 4.8-1.1 8-5.2 8-9.7V6l-8-3z"/><path d="m9 12 2 2 4-4"/>',
      "robot":   '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 4v4M9 14h.01M15 14h.01M9 17.5h6"/>',
      "karte":   '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
      "uhr":     '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
      "euro":    '<path d="M17 6a7 7 0 1 0 0 12"/><path d="M4 10h9M4 14h9"/>',
      "person":  '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6.5 8-6.5s8 2.5 8 6.5"/>',
      "paket":   '<path d="m12 2 9 5v10l-9 5-9-5V7l9-5z"/><path d="m3 7 9 5 9-5M12 12v10"/>',
      "euro_zurueck": '<path d="M20.5 12a8.5 8.5 0 1 0-2.6 6.1"/><path d="M21 13.5V18h-4.5"/><path d="M14.5 9a4 4 0 1 0 0 6"/><path d="M7 11h6M7 13.6h6"/>',
      "muenzen": '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v6c0 1.7 3.6 3 8 3s8-1.3 8-3V6"/><path d="M4 12v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>',
      # --- иконки блока «Datenschutz und Vertraulichkeit» ---
      "dsgvo":   '<path d="M12 3 4 6.2v5.6c0 4.4 3.2 8.4 8 9.5 4.8-1.1 8-5.1 8-9.5V6.2L12 3z"/><path d="m8.8 12.1 2.3 2.3 4.1-4.4"/>',
      "anonym":  '<circle cx="12" cy="8" r="4" stroke-dasharray="3 2.6"/><path d="M4.5 20.5a7.5 7.5 0 0 1 15 0"/>',
      "sicher":  '<rect x="4" y="10.5" width="16" height="10.5" rx="2.4"/><path d="M8 10.5V7.4a4 4 0 0 1 8 0v3.1"/><path d="M12 14.6v2.6"/>',
      "akte":    '<path d="M13.5 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8.5L13.5 3z"/><path d="M13.5 3v5.5H19"/><rect x="9.2" y="12.6" width="5.6" height="4.4" rx="1.1"/><path d="M10.7 12.6v-1.2a1.3 1.3 0 0 1 2.6 0v1.2"/>',
    }
    return (f'<svg class="ico-svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            f'{d.get(name, d["kappe"])}</svg>')


def wa_svg(size=30):
    """Официальный контур логотипа WhatsApp — белый на зелёном круге."""
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
            '<path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15'
            '-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475'
            '-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52'
            '.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207'
            '-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372'
            '-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487'
            '.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413'
            '.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378'
            'l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884'
            '2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884'
            'm8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945'
            'L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893'
            'a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>')


# ============================================================
# ОБЩИЕ БЛОКИ
# ============================================================

def head(title, desc, canonical, depth=0):
    p = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#FFFFFF">
<meta name="color-scheme" content="light">
<meta name="format-detection" content="telephone=no">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{CFG['domain']}/{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bitter:wght@600;700;800&family=DM+Sans:wght@400;500;700&family=JetBrains+Mono:wght@400;500;700&display=swap">
<link rel="stylesheet" href="{p}assets/style.css">
</head>
<body>
"""

# Пункты выпадающего меню «Leistungen»: (файл, название, цена от)
LEISTUNGEN_MENU = [
    ("bachelorarbeit-schreiben-lassen.html", "Unterstützung bei der Bachelorarbeit", "ab 35 €"),
    ("masterarbeit-schreiben-lassen.html",   "Unterstützung bei der Masterarbeit",   "ab 42 €"),
    ("hausarbeit-schreiben-lassen.html",     "Professionelle Unterstützung bei Hausarbeiten", "ab 26 €"),
    ("seminararbeit-schreiben-lassen.html",  "Unterstützung bei der Seminararbeit",  "ab 26 €"),
    ("diplomarbeit-schreiben-lassen.html",   "Unterstützung bei der Diplomarbeit",   "ab 44 €"),
    ("doktorarbeit-schreiben-lassen.html",   "Unterstützung bei der Doktorarbeit",   "ab 62 €"),
    ("lektorat.html",                        "Lektorat & Korrektorat",          "ab 14 €"),
    ("literaturrecherche.html",              "Literaturrecherche",              "ab 26 €"),
]

# Пункты выпадающего меню «Fachrichtungen» (пока без отдельных страниц —
# ведут на главную. Когда сделаете страницы, замените ссылки.)
FACH_MENU = [
    "BWL & Management", "VWL", "Marketing", "Jura", "Medizin", "Zahnmedizin",
    "Pflegewissenschaft", "Psychologie", "Pädagogik", "Soziale Arbeit",
    "Soziologie", "Informatik", "Maschinenbau", "Elektrotechnik",
    "Bauingenieurwesen", "Architektur", "Chemie", "Biologie",
    "Germanistik", "Geschichte", "Politikwissenschaft", "Sportwissenschaft",
]

# Ссылки верхней полосы (как на wirschreiben.com)
TOPBAR_LINKS = [
    ("ueber-uns.html", "Über uns"),
    ("index.html#ablauf", "So funktioniert es"),
    ("index.html#faq", "FAQ"),
    ("impressum.html", "Impressum"),
    ("datenschutz.html", "Datenschutzerklärung"),
]

def header(depth=0):
    p = "../" * depth
    leistungen = "".join(
        f'<a href="{p}{f}">{n}<span>{pr}</span></a>' for f, n, pr in LEISTUNGEN_MENU
    )
    faecher = "".join(f'<a href="{p}index.html#fachrichtungen">{f}</a>' for f in FACH_MENU)
    toplinks = "".join(f'<a href="{p}{href}">{name}</a>' for href, name in TOPBAR_LINKS)
    return f"""
<div class="topbar">
  <div class="container">
    <div class="topbar-left">{toplinks}</div>
    <div class="topbar-right">
      <span class="topbar-zeit">9:00 - 18:00 Mo.-So.</span>
      <a class="ico-tel" href="tel:{CFG['phone_raw']}" aria-label="Anrufen">
        <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2"
             stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .3 1.9.6 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.5 2.8.6a2 2 0 0 1 1.7 2z"/></svg>
      </a>
      <a class="ico-wa" href="https://wa.me/{CFG['whatsapp']}" aria-label="WhatsApp">{wa_svg(18)}</a>
    </div>
  </div>
</div>

<header>
  <div class="container nav">
    <a href="{p}index.html" class="logo"><img src="{p}assets/logo.png" alt="{CFG['brand']}"></a>
    <nav class="nav-links" id="navLinks">
      <div class="has-drop"><a href="{p}index.html#leistungen">Leistungen</a>
        <div class="drop">{leistungen}</div>
      </div>
      <div class="has-drop"><a href="{p}index.html#fachrichtungen">Fachrichtungen</a>
        <div class="drop drop-2col">{faecher}</div>
      </div>
      <a href="{p}preise.html">Preise</a>
      <a href="{p}blog/index.html">Blog</a>
    </nav>
    <div class="nav-cta">
      <a href="{p}preise.html#kostenrechner" class="btn-outline">Jetzt Preis kalkulieren</a>
      <button class="burger" id="burger" aria-label="Menü öffnen" aria-expanded="false"
              aria-controls="navLinks"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
"""


def wa_band(titel="Jetzt akademische Unterstützung anfragen",
            unter="anonym, sicher und professionell begleitet — unverbindlich anfragen."):
    """Синяя полоса-призыв с большой зелёной кнопкой WhatsApp. Ставится несколько раз по странице."""
    return f"""
<section class="wa-band">
  <div class="container">
    <h2>{titel}</h2>
    <p>{unter}</p>
    <a class="wa-cta" href="https://wa.me/{CFG['whatsapp']}" target="_blank" rel="noopener">
      <span class="circle">{wa_svg(34)}</span><span>Über WhatsApp Kontakt aufnehmen</span>
    </a>
  </div>
</section>
"""


def promises():
    """Полоса гарантий: одна панель, четыре пункта с разделителями."""
    items = [("robot", "Kein ChatGPT", "Jeder Text von Hand verfasst"),
             ("schild", "Plagiatsfrei geprüft", "Bericht immer inklusive"),
             ("uhr",   "Termingerecht", "Auch bei kurzen Fristen"),
             ("karte", "Teilzahlung möglich", "In Raten statt alles auf einmal")]
    cells = "".join(
        f'<div class="garantie">'
        f'<span class="garantie-ico">{svg(i, 24)}<i class="haken">✓</i></span>'
        f'<div><b>{t}</b><small>{s2}</small></div></div>'
        for i, t, s2 in items)
    return f"""
<div class="container">
  <div class="garantie-leiste">{cells}</div>
</div>
"""


# ============================================================
# СПИСКИ ДЛЯ КАЛЬКУЛЯТОРА И ФОРМЫ  (название, коэффициент цены)
# ============================================================
LEISTUNG_OPTS = [
    ("Bachelorarbeit", "1.10"), ("Masterarbeit", "1.20"), ("Hausarbeit", "1.00"),
    ("Seminararbeit", "1.00"), ("Diplomarbeit", "1.25"), ("Doktorarbeit / Dissertation", "1.45"),
    ("Facharbeit", "1.00"), ("Projektarbeit", "1.05"), ("Studienarbeit", "1.05"),
    ("Examensarbeit", "1.20"), ("Habilitation", "1.60"), ("Exposé", "0.90"),
    ("Abstract", "0.80"), ("Essay", "0.95"), ("Referat", "0.90"),
    ("Praktikumsbericht", "0.90"), ("Portfolioarbeit", "0.95"), ("Fallstudie (Case Study)", "1.10"),
    ("Literature Review", "1.10"), ("Literaturrecherche", "0.75"), ("Literaturverzeichnis", "0.55"),
    ("Themenfindung", "0.70"), ("Gliederung", "0.70"), ("Inhaltsverzeichnis", "0.50"),
    ("Lektorat", "0.52"), ("Korrektorat", "0.42"), ("Proofreading", "0.45"),
    ("Formatierung", "0.35"), ("Layout & Formatierung", "0.40"), ("Plagiatsprüfung", "0.30"),
    ("Umschreiben von Texten", "0.65"), ("Zusammenfassung", "0.70"), ("Exzerpt", "0.70"),
    ("Statistische Auswertung", "1.20"), ("Qualitative Auswertung", "1.20"),
    ("MAXQDA-Auswertung", "1.25"), ("SPSS-Auswertung", "1.25"),
    ("Interviewleitfaden", "0.85"), ("Interviewtranskription", "0.60"),
    ("Interviewauswertung", "1.10"), ("PowerPoint-Präsentation", "0.80"),
    ("PP-Präsentation mit Rede", "0.95"), ("Handout", "0.60"), ("Thesenpapier", "0.70"),
    ("Wissenschaftlicher Artikel", "1.30"), ("Fachartikel", "1.20"), ("Publikation", "1.40"),
    ("Businessplan", "1.20"), ("Konzept", "1.05"), ("Bewerbung / Anschreiben", "0.80"),
    ("Lebenslauf", "0.60"), ("Motivationsschreiben", "0.85"), ("Rede", "0.85"),
    ("Übersetzung", "0.80"), ("Fachübersetzung", "1.00"), ("Sonstige Arbeit", "1.00"),
]

FACH_OPTS = [
    ("Ohne Fachbezug", "1.00"), ("BWL (Betriebswirtschaftslehre)", "1.00"),
    ("VWL (Volkswirtschaftslehre)", "1.00"), ("Marketing", "1.00"), ("Management", "1.00"),
    ("Finanzwissenschaften", "1.05"), ("Rechnungswesen & Controlling", "1.05"),
    ("Wirtschaftsinformatik", "1.05"), ("Jura / Rechtswissenschaften", "1.10"),
    ("Steuerrecht", "1.10"), ("Medizin", "1.10"), ("Zahnmedizin", "1.10"),
    ("Pharmakologie", "1.10"), ("Pflegewissenschaften", "1.05"), ("Psychologie", "1.05"),
    ("Pädagogik", "1.05"), ("Soziale Arbeit", "1.00"), ("Soziologie", "1.00"),
    ("Politikwissenschaft", "1.00"), ("Philosophie", "1.05"), ("Geschichte", "1.00"),
    ("Germanistik", "1.00"), ("Anglistik", "1.00"), ("Sprachwissenschaften", "1.00"),
    ("Medienwissenschaften", "1.00"), ("Kommunikationswissenschaften", "1.00"),
    ("Informatik", "1.05"), ("Mathematik", "1.10"), ("Statistik", "1.10"),
    ("Physik", "1.10"), ("Chemie", "1.10"), ("Biologie", "1.05"),
    ("Naturwissenschaften", "1.05"), ("Maschinenbau", "1.10"), ("Elektrotechnik", "1.10"),
    ("Bauingenieurwesen", "1.10"), ("Ingenieurwissenschaften", "1.10"), ("Architektur", "1.05"),
    ("Geografie", "1.00"), ("Sportwissenschaften", "1.00"), ("Sportmanagement", "1.00"),
    ("Tourismus", "1.00"), ("Gender Studies", "1.00"), ("Sonstige Fachrichtung", "1.00"),
]

def opts(items, selected=None):
    out = ""
    for label, coef in items:
        s = " selected" if label == selected else ""
        out += f'<option value="{coef}"{s}>{label}</option>'
    return out


def calc_widget(default_typ="1.10", hero=False):
    """Анкета-калькулятор. hero=True — компактный вид для первого экрана."""
    sel_leistung = None
    for label, coef in LEISTUNG_OPTS:
        if coef == default_typ:
            sel_leistung = label
            break
    cls = "calc calc-hero" if hero else "calc"
    titel = '<div class="calc-title">Anfrage in 30 Sekunden</div>' if hero else ""
    return f"""
    <div class="{cls}">
      {'<div class="calc-kopf"><span>Anfrage in 2 Minuten</span><b>' + CFG['brand'] + '</b></div>' if hero else ''}
      <form class="calc-grid" id="anfrageForm" method="post" action="{CFG['formspree']}" novalidate>
        <div class="calc-form">
          <div class="field-row">
            <div class="field">
              <label for="artTyp">Leistung *</label>
              <select id="artTyp" name="leistung" data-text required>{opts(LEISTUNG_OPTS, sel_leistung)}</select>
            </div>
            <div class="field">
              <label for="fach">Fachrichtung *</label>
              <select id="fach" name="fachrichtung" data-text required>{opts(FACH_OPTS)}</select>
            </div>
          </div>

          <div class="field-row">
            <div class="field">
              <label for="niveau">Qualitätslevel *</label>
              <select id="niveau" name="niveau" data-text required>
                <option value="39">Budget — Experte mit Bachelorabschluss</option>
                <option value="59" selected>Standard — erfahrener Experte, Bachelor</option>
                <option value="79">Plus — Experte mit Masterabschluss</option>
                <option value="99">Premium — promovierter Experte</option>
              </select>
            </div>
            <div class="field">
              <label for="seiten">Seitenzahl *</label>
              <input type="number" id="seiten" name="seiten" value="40" min="1" max="500" required>
            </div>
          </div>

          <div class="field-row">
            <div class="field">
              <label for="liefertermin">Liefertermin *</label>
              <input type="date" id="liefertermin" name="liefertermin" required>
              <div class="hint" id="fristHint">Frist wirkt sich auf den Preis aus</div>
            </div>
            <div class="field">
              <label for="promo">Promocode</label>
              <input type="text" id="promo" name="promocode" placeholder="Das Feld ist optional">
              <div class="hint" id="promoHint"></div>
            </div>
          </div>

          <div class="field feld-tipp">
            <label for="telefon">Telefonnummer</label>
            <span class="tipp">7% Rabatt bei Angabe Ihrer Telefonnummer</span>
            <div class="phone-row">
              <select id="vorwahl" name="vorwahl">
                <option value="+49">🇩🇪 +49</option>
                <option value="+43">🇦🇹 +43</option>
                <option value="+41">🇨🇭 +41</option>
              </select>
              <input type="tel" id="telefon" name="telefon" placeholder="XX XXXX XXXX">
            </div>
          </div>

          <div class="calc-checks">
            <label class="checkbox">
              <input type="checkbox" id="agbOk" name="datenschutz_agb" required>
              <span>Die Hinweise aus der <a href="datenschutz.html">Datenschutzerklärung</a> und den <a href="agb.html">AGB</a> habe ich gelesen und akzeptiere diese. *</span>
            </label>
            <label class="checkbox">
              <input type="checkbox" id="newsOk" name="newsletter">
              <span>Ich bin damit einverstanden, den Newsletter zu erhalten.</span>
            </label>
          </div>

          <input type="hidden" name="formular" value="Kurzanfrage (Rechner)">

          <!-- Ловушка для ботов: настоящий человек это поле не видит и не заполняет -->
          <div class="hp-feld" aria-hidden="true">
            <label>Bitte dieses Feld frei lassen
              <input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label>
          </div>

          <div class="form-status" role="status" aria-live="polite"></div>
        </div>

        <div class="calc-result">
          <button type="submit" class="btn btn-block" id="calcCta">Unverbindliche Anfrage</button>
        </div>
      </form>
    </div>
"""


def calculator(default_typ="1.10"):
    """Отдельная секция с калькулятором (для страницы цен)."""
    return f"""
<section id="rechner">
  <div class="container">
    <div class="center" style="margin-bottom:28px">
      <h2>Preisrechner: Ihr Angebot in 30 Sekunden</h2>
      <p class="lead">Unverbindlich und kostenlos. Der Preis wird sofort berechnet — Sie entscheiden danach.</p>
    </div>
    {calc_widget(default_typ)}
  </div>
</section>
"""

# ============================================================
#  БОЛЬШОЙ КАЛЬКУЛЯТОР СТОИМОСТИ (страница цен)
# ============================================================

# Базовая цена за нормостраницу для каждого пакета.
# Итог = база пакета × коэффициент вида работы × коэффициент фаха × срочность.
PAKETE = [
    ("budget",   "26", "Budget",   "Bachelor-Autor",
     "Autor mit abgeschlossenem Bachelorstudium im Fachbereich. Recherche, Gliederung, "
     "Plagiatsprüfung und Formatierung sind enthalten.", False),
    ("standard", "32", "Standard", "+ Autorenkontakt",
     "Erfahrener Autor mit Bachelorabschluss und mehrjähriger Praxis. Zusätzlich: "
     "Rückfragen über Ihren persönlichen Ansprechpartner und priorisierte Bearbeitung.", True),
    ("plus",     "41", "Plus",     "Master-Autor · Notengarantie",
     "Autor mit Masterabschluss. Empirische Auswertung (SPSS, R, MAXQDA), "
     "wissenschaftliches Lektorat und Notengarantie inklusive.", False),
    ("premium",  "53", "Premium",  "Promoviert · unbegrenzt Zeit",
     "Promovierter Autor mit Forschungserfahrung, publikationsreifes Niveau, "
     "unbegrenzte Korrekturschleifen ohne Fristbegrenzung.", False),
]

# >>> ЗАМЕНИТЬ на свои данные, когда сделаете сравнение рынка (см. README).
#     Сравнительные цены должны быть подтверждаемы — иначе риск по §5 UWG.
MARKT = {"von": "45", "bis": "95", "ersparnis": "40"}


def kostenrechner():
    """Калькулятор: слева параметры, справа цена и контакт."""
    pakete = ""
    for wert, preis, name, kurz, info, empfohlen in PAKETE:
        pakete += f'''
            <label class="kr-paket{" ist-empfohlen" if empfohlen else ""}">
              <input type="radio" name="paket" value="{name}" data-preis="{preis}"
                     {"checked" if empfohlen else ""}>
              <span class="kr-paket-name">{name}{' <b class="kr-tag">Empfohlen</b>' if empfohlen else ""}</span>
              <span class="kr-paket-kurz">{kurz}</span>
              <span class="kr-info" tabindex="0" role="button" aria-label="Details">i
                <span class="kr-info-box">{info}</span>
              </span>
            </label>'''

    return f"""
<section id="kostenrechner" class="kr-sektion">
  <div class="container">
    <form class="kr" id="kostenrechnerForm" method="post" action="{CFG['formspree']}" novalidate>

      <div class="kr-links">
        <h2>Ghostwriter-Kostenrechner: Ihr Preis in 1 Minute</h2>
        <p class="kr-lead">Wählen Sie Art der Arbeit, Fachrichtung und Termin — den Richtpreis
        sehen Sie sofort, ohne Anfrage.</p>

        <div class="kr-reihe">
          <div class="field">
            <label for="kr-typ">Art der Arbeit <i>*</i></label>
            <select id="kr-typ" name="leistung" data-text required>{opts(LEISTUNG_OPTS, "Bachelorarbeit")}</select>
          </div>
          <div class="field">
            <label for="kr-fach">Fachrichtung <i>*</i></label>
            <select id="kr-fach" name="fachrichtung" data-text required>{opts(FACH_OPTS)}</select>
          </div>
        </div>

        <div class="kr-reihe">
          <div class="field">
            <label for="kr-frist">Liefertermin <i>*</i></label>
            <input type="date" id="kr-frist" name="liefertermin" required>
            <div class="hint" id="kr-fristHint"></div>
          </div>
          <div class="field">
            <label for="kr-seiten">Seitenanzahl <i>*</i></label>
            <input type="number" id="kr-seiten" name="seiten" value="27" min="1" max="300" required>
          </div>
        </div>

        <input type="range" id="kr-slider" class="kr-slider" min="1" max="200" value="27"
               aria-label="Seitenanzahl">
        <p class="kr-note">Eine Normseite ≈ 1.800 Zeichen inkl. Leerzeichen (ca. 250–300 Wörter).</p>

        <div class="kr-pakete-kopf">Paket <i>*</i></div>
        <div class="kr-pakete">{pakete}
        </div>
      </div>

      <div class="kr-rechts">
        <div class="kr-vergleich">
          Vergleichspreis am Markt: {MARKT['von']}–{MARKT['bis']} € pro Seite ·
          bei uns ab {PAKETE[0][1]} € <b>Sie sparen bis zu {MARKT['ersparnis']} %</b>
        </div>

        <div class="kr-preisbox">
          <div class="kr-label">Richtpreis</div>
          <div class="kr-preis" id="kr-preis">—</div>
          <div class="kr-unter">Festpreis, alles inklusive · Zahlung in Etappen möglich</div>
          <div class="kr-zusammenfassung" id="kr-summe"></div>
          <div class="kr-raten" id="kr-raten" hidden></div>
          <div class="kr-chips">
            <span class="kr-chip">{svg("euro_zurueck", 16)} Zahlung in Etappen</span>
            <span class="kr-chip">{svg("schild", 16)} Notengarantie</span>
            <span class="kr-chip">{svg("schloss", 16)} Festpreis ohne versteckte Kosten</span>
          </div>
        </div>

        <div class="kr-kontakt">
          <p class="kr-hinweis">E-Mail oder Telefonnummer — eine Angabe genügt für die
          Rückmeldung. Der Name ist optional.</p>

          <div class="field">
            <label for="kr-tel">Telefonnummer <span class="kr-opt">E-Mail oder Telefon</span></label>
            <div class="phone-row">
              <select id="kr-vorwahl" name="vorwahl">
                <option value="+49">🇩🇪 +49</option>
                <option value="+43">🇦🇹 +43</option>
                <option value="+41">🇨🇭 +41</option>
              </select>
              <input type="tel" id="kr-tel" name="telefon" placeholder="Telefonnummer">
            </div>
          </div>

          <div class="kr-reihe">
            <div class="field">
              <label for="kr-name">Name <span class="kr-opt">optional</span></label>
              <input type="text" id="kr-name" name="nickname" placeholder="Name">
            </div>
            <div class="field">
              <label for="kr-mail">E-Mail <span class="kr-opt">E-Mail oder Telefon</span></label>
              <input type="email" id="kr-mail" name="email" placeholder="E-Mail">
            </div>
          </div>

          <input type="hidden" name="preis" id="kr-preisFeld">
          <input type="hidden" name="formular" value="Kostenrechner (Preisseite)">

          <div class="hp-feld" aria-hidden="true">
            <label>Bitte dieses Feld frei lassen
              <input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label>
          </div>

          <label class="checkbox kr-check">
            <input type="checkbox" name="datenschutz_agb" required>
            <span>Die Hinweise aus der <a href="datenschutz.html">Datenschutzerklärung</a> und den
            <a href="agb.html">AGB</a> habe ich gelesen und akzeptiere diese. *</span>
          </label>

          <div class="form-status" role="status" aria-live="polite"></div>

          <button type="submit" class="kr-btn">Individuellen Festpreis erfahren</button>

          <p class="kr-antwort"><b>Antwort in ca. 15 Minuten — den genauen Festpreis bestätigt
          Ihr persönlicher Berater.</b> · DSGVO-konform, keine Weitergabe an Dritte.</p>
          <p class="kr-disclaimer">Der berechnete Preis ist ein Richtwert. Der endgültige Preis
          kann je nach Komplexität des Themas um bis zu ±10 % abweichen.</p>
        </div>
      </div>
    </form>
  </div>
</section>
"""


def garantien_cards():
    items = [
      ("schloss",  "Vertrauliche Zusammenarbeit", "Ihre Daten und Auftragsdetails bleiben dank SSL-Verschlüsselung und interner Kommunikation streng vertraulich."),
      ("schild",   "Geprüfte Qualität", "Jeder Text wird von erfahrenen Lektor:innen auf sprachliche Präzision, Stil und Grammatik sorgfältig geprüft."),
      ("karte",    "Flexible Teilzahlung", "Sie zahlen bequem in 2, 3 oder 4 Raten — passend zum Umfang Ihrer Arbeit und Ihrer Planung."),
      ("uhr",      "Termingerechte Betreuung", "Wir liefern zuverlässig zum vereinbarten Termin — auf Wunsch auch kapitelweise vorab."),
      ("chat",     "Persönliche Kommunikation", "Direkter Kontakt zum Autor während des gesamten Prozesses. Zwischenstände statt Blackbox."),
      ("euro_zurueck",  "Faire Rückerstattung", "Entspricht die Arbeit trotz Korrekturen nicht der Vereinbarung, erhalten Sie Ihr Geld zurück."),
    ]
    cells = ""
    for n, (i, t, d) in enumerate(items):
        akzent = " ico-akzent" if n == 0 else ""
        cells += (f'<div class="vorteil"><span class="vorteil-ico{akzent}">{svg(i, 30)}</span>'
                  f'<h3>{t}</h3><p>{d}</p></div>')
    return f'<div class="vorteile-grid">{cells}</div>'


def steps(name="Arbeit"):
    return f"""
<section>
  <div class="container">
    <div class="center" style="margin-bottom:38px"><h2>In vier Schritten zu Ihrer {name}</h2></div>
    <div class="steps">
      <div class="step"><h3>Formular ausfüllen</h3><p>Thema, Art der Arbeit, Umfang und Frist — in zwei Minuten erledigt.</p></div>
      <div class="step"><h3>Kontakt mit dem Support</h3><p>Wir klären offene Fragen und nennen Ihnen einen verbindlichen Festpreis.</p></div>
      <div class="step"><h3>Fachautor startet mit der Ausarbeitung</h3><p>Ein passender Fachautor beginnt. Ihr persönlicher Ansprechpartner hält Sie auf dem Laufenden.</p></div>
      <div class="step"><h3>Textgrundlage erhalten &amp; überarbeiten</h3><p>Lieferung inkl. Plagiatsbericht. 14 Tage kostenlose Korrekturen.</p></div>
    </div>
  </div>
</section>
"""

PLAN_DATA = [
    ("Budget", "41", "26", "Akademischer Experte mit Bachelorabschluss in Ihrem Fachbereich", None, False,
     ["Teillieferungen", "Unbegrenzte Revisionen", "Plagiatsprüfung &amp; KI-Check",
      "Formatierung nach Uni-Richtlinien", "Persönlicher Kundenbetreuer",
      "Umfassende Literaturrecherche", "14 Tage Beratung", "Korrektorat", "Geld-zurück-Garantie"]),
    ("Standard", "54", "32", "Erfahrener Experte mit Bachelorabschluss", "Bestes Angebot auf dem Markt", True,
     ["Alles aus Budget", "Wissenschaftliche Methoden nach Vorgabe", "Plagiats- und KI-Reports",
      "Formatierung nach Richtlinien Ihrer Universität", "Persönlicher Manager",
      "30 Tage Beratung", "Korrektorat", "Wissenschaftliches Lektorat",
      "Priorisierte Bearbeitung", "Teillieferungen nach Kapiteln"]),
    ("Plus", "77", "41", "Akademischer Experte mit Masterabschluss", "Einzigartiges Angebot", False,
     ["Alles aus Standard", "Alle wissenschaftlichen Methoden", "Empirische Auswertung (SPSS, R, MAXQDA)",
      "Wissenschaftliches Lektorat", "Korrektorat", "Persönlicher Manager",
      "30 Tage Beratung", "Plagiats- und KI-Reports", "Formatierung", "Teillieferungen"]),
    ("Premium", "99", "53", "Promovierter Experte mit Forschungserfahrung", None, False,
     ["Alles aus Plus", "Publikationsreifes Niveau", "Betreuung durch promovierten Autor",
      "Express-Bearbeitung möglich", "Alle wissenschaftlichen Methoden", "Persönlicher Manager",
      "30 Tage Beratung", "Plagiats- und KI-Reports", "Formatierung", "Teillieferungen"]),
]

def plans(depth=0):
    p = "../" * depth
    cards = ""
    for name, alt, minp, who, badge, featured, feats in PLAN_DATA:
        lis = "".join(f"<li>{x}</li>" for x in feats)
        badge_html = f'<span class="badge-top">{badge}</span>' if badge else ""
        cls = " featured" if featured else ""
        cards += f"""
      <div class="plan{cls}">{badge_html}
        <h3>{name}</h3>
        <div class="price-2"><span class="price">ab {minp} €</span><span class="pro-einheit">/ Normseite</span></div>
        <p class="who">{who}</p>
        <ul>{lis}</ul>
        <a href="{p}preise.html#kostenrechner" class="btn btn-block">JETZT PREIS KALKULIEREN</a>
      </div>"""
    return f"""
<section class="section-alt" id="preise">
  <div class="container">
    <div class="center" style="margin-bottom:44px">
      <h2>Preise für jede akademische Arbeit</h2>
      <p class="lead">Transparente Preise pro Normseite (250 Wörter). Der Endpreis hängt von Fachrichtung, Umfang, Komplexität und Frist ab — bei Eilaufträgen bis zu 35 % Zuschlag.</p>
    </div>
    <div class="plans">{cards}
    </div>
  </div>
</section>
"""

# >>> ЗАМЕНИТЬ на реальных авторов: имя, учёная степень, специализация, город, файл фото.
# Файлы фото кладите в assets/img/autoren/. Пока файла нет — на карточке инициалы.
AUTOREN = [
    ("Lukas Hartmann",     "Dr. rer. pol.", "Wirtschaftswissenschaften",   "Frankfurt am Main", "lukas-hartmann.jpg"),
    ("Sophie Neumann",     "M.A.",          "Sozialwissenschaften",        "Berlin",            "sophie-neumann.jpg"),
    ("Jonas Keller",       "M.Sc.",         "Psychologie",                 "Hamburg",           "jonas-keller.jpg"),
    ("Christine Hoffmann", "Dr. phil.",     "Pädagogik & Bildungswissenschaft", "München",      "christine-hoffmann.jpg"),
    ("Daniel Weber",       "M.A.",          "Geschichte & Politikwissenschaft", "Köln",         "daniel-weber.jpg"),
]


def rating_line():
    """Строка со средней оценкой. Показывается только когда в BEWERTUNGEN стоят реальные цифры."""
    if all(w in ("0.0", "0", "", None) for _, w, _ in BEWERTUNGEN):
        return ""
    schnitt = sum(float(w.replace(",", ".")) for _, w, _ in BEWERTUNGEN) / len(BEWERTUNGEN)
    wert = f"{schnitt:.1f}".replace(".", ",")
    return (f'<p class="rating-line"><b>{wert} / 5</b> — Durchschnitt auf '
            f'unabhängigen Bewertungsplattformen</p>')


def authors():
    """Секция экспертов. >>> ЗАМЕНИТЬ на реальных авторов: имя, число заказов, город.
    Выдуманные профили вычисляются обратным поиском фото и разрушают доверие."""
    cards = ""
    for name, grad, fach, stadt, foto in AUTOREN:
        # фото кладите в assets/img/autoren/ — если файла нет, покажутся инициалы
        pfad = f"assets/img/autoren/{foto}"
        if foto and os.path.exists(os.path.join(OUT, pfad)):
            ava = f'<div class="ava ava-foto"><img src="{pfad}" alt="{name}" loading="lazy"></div>'
        else:
            initialen = "".join(w[0] for w in name.split()[:2])
            ava = f'<div class="ava">{initialen}</div>'
        cards += f"""
      <div class="expert">
        {ava}
        <b>{name}</b>
        <small>{grad}<br>{fach}<br>{stadt}</small>
        <a href="#bestellen" class="btn">Jetzt anfragen</a>
      </div>"""
    return f"""
<section id="autoren">
  <div class="container">
    <div class="center" style="margin-bottom:34px">
      <h2>Erfahrene Fachautoren, die Sie unterstützen</h2>
      <p class="lead">Alle unsere Autoren sind Muttersprachler mit abgeschlossenem Studium und schreiben ausschließlich in ihrem Fachgebiet.</p>
    </div>
    <div class="expert-points">
      <div class="expert-point"><span>◆</span><div>Profilbasierte Zuweisung qualifizierter Fachautoren</div></div>
      <div class="expert-point"><span>◆</span><div>Ein persönlicher Ansprechpartner für Rückfragen und Zwischenstände</div></div>
      <div class="expert-point"><span>◆</span><div>Autorenwechsel möglich, wenn die Zusammenarbeit nicht passt</div></div>
    </div>
    <div class="experts">{cards}
    </div>
    {rating_line()}
  </div>
</section>
"""

def faq(items, title="Häufige Fragen"):
    body = "".join(f"""
      <div class="faq-item">
        <button class="faq-q">{q}</button>
        <div class="faq-a"><p>{a}</p></div>
      </div>""" for q, a in items)
    return f"""
<section id="faq">
  <div class="container">
    <div class="center" style="margin-bottom:30px"><h2>{title}</h2></div>
    <div class="faq">{body}
    </div>
  </div>
</section>
"""

FAQ_COMMON = [
    ("Was macht eine Agentur für wissenschaftliche Unterstützung genau?",
     "Eine Agentur für wissenschaftliche Unterstützung vermittelt akademische Fachautoren, die wissenschaftliche Mustertexte im Auftrag erstellen — von der Literaturrecherche über die Gliederung bis zur vollständigen Ausarbeitung. Die Agentur übernimmt Auswahl und Qualitätskontrolle der Autoren sowie die gesamte Kommunikation."),
    ("Ist akademische Schreibunterstützung in Deutschland legal?",
     "Das Verfassen wissenschaftlicher Mustertexte im Auftrag ist zulässig. Unsere Texte dienen ausschließlich wissenschaftlichen Forschungs- und Studienzwecken und sind nicht zur Einreichung als eigene Prüfungsleistung bestimmt."),
    ("Was kostet die Unterstützung und wie wird der Preis berechnet?",
     "Der Preis richtet sich nach Qualitätslevel, Art der Arbeit, Fachrichtung, Seitenzahl und Frist. Die Preise beginnen bei 26 € pro Normseite. Eine sofortige Orientierung gibt der Preisrechner auf dieser Seite."),
    ("Arbeiten Sie in München, Berlin, Hamburg und anderen Städten?",
     "Ja. Die Zusammenarbeit läuft vollständig online, deshalb spielt Ihr Standort keine Rolle. Wir betreuen Studierende in ganz Deutschland sowie in Österreich und der Schweiz."),
    ("Wie läuft der Prozess ab?",
     "In vier Schritten: Sie füllen das Formular aus, unser Kundenbetreuer klärt die Details und nennt den Festpreis, ein passender Autor übernimmt den Auftrag, und Sie erhalten die Arbeit inklusive Plagiats- und KI-Bericht mit 14 Tagen kostenloser Korrekturen."),
    ("Welche Garantien bieten Sie?",
     "Festpreis nach Auftragserteilung, unbegrenzte Revisionen im vereinbarten Rahmen, 14 Tage kostenlose Korrekturen, Plagiats- und KI-Prüfung sowie Geld-zurück-Garantie, wenn die Arbeit der Vereinbarung nicht entspricht."),
    ("Ist die Zusammenarbeit vertraulich?",
     "Ja. Die gesamte Kommunikation ist anonym, Ihre Daten werden verschlüsselt übertragen und niemals an Dritte weitergegeben. Auch der Autor erfährt Ihren echten Namen nicht."),
    ("Wie schnell kann eine Arbeit fertig sein?",
     "Hausarbeiten ab drei Tagen, Bachelorarbeiten ab sieben Tagen. Für Eilaufträge fällt ein Zuschlag von bis zu 35 % an. Fragen Sie am besten kurz per WhatsApp an, ob ein passender Autor frei ist."),
    ("Wer sind Ihre Fachautoren?",
     "Akademiker mit abgeschlossenem Studium, die ein dreistufiges Auswahlverfahren durchlaufen haben: Prüfung des Abschlusses, bezahlte Testarbeit im Fachgebiet und persönliches Gespräch. Die Qualität wird laufend überprüft."),
]

def order_form():
    return f"""
<section class="order" id="bestellen">
  <div class="container">
    <div class="order-box">
      <h2 class="center h2-sans" style="margin-bottom:34px">Jetzt unverbindlich Kontakt aufnehmen</h2>
      <div class="form-ok" id="formOk">Vielen Dank! Ihre Anfrage ist eingegangen — wir melden uns in Kürze.</div>

      <form id="orderForm" action="{CFG['formspree']}" method="post" novalidate>
        <div class="form-3">

          <div class="form-spalte">
            <div class="field">
              <label for="f-thema">Thema der Arbeit</label>
              <textarea id="f-thema" name="thema" rows="5" placeholder="Thema der Arbeit"></textarea>
            </div>
            <div class="field">
              <label for="f-nick">Nickname</label>
              <input id="f-nick" name="nickname" placeholder="Nickname">
            </div>
            <div class="field">
              <label for="f-mail">E-Mail <i>*</i></label>
              <input id="f-mail" name="email" type="email" required placeholder="name@beispiel.de">
            </div>
          </div>

          <div class="form-spalte">
            <div class="field">
              <label for="f-niveau">Qualitätslevel <i>*</i></label>
              <select id="f-niveau" name="niveau" required>
                <option value="">Qualitätslevel</option>
                <option>Budget</option><option>Standard</option><option>Plus</option><option>Premium</option>
              </select>
            </div>
            <div class="field">
              <label for="f-typ">Arbeitstyp <i>*</i></label>
              <select id="f-typ" name="arbeitstyp" required>{opts(LEISTUNG_OPTS)}</select>
            </div>
            <div class="field">
              <label for="f-fach">Fachrichtung <i>*</i></label>
              <select id="f-fach" name="fachrichtung" required>{opts(FACH_OPTS)}</select>
            </div>
            <div class="field">
              <label for="f-seiten">Seitenzahl <i>*</i></label>
              <input id="f-seiten" name="seiten" type="number" min="1" required placeholder="1">
            </div>
          </div>

          <div class="form-spalte">
            <div class="field">
              <label for="f-frist">Liefertermin <i>*</i></label>
              <input id="f-frist" name="liefertermin" type="date" required>
            </div>
            <div class="field feld-tipp">
              <label for="f-tel">Telefonnummer</label>
              <span class="tipp">7% Rabatt bei Angabe Ihrer Telefonnummer</span>
              <div class="phone-row">
                <select id="f-vorwahl" name="vorwahl">
                  <option value="+49">🇩🇪 +49</option>
                  <option value="+43">🇦🇹 +43</option>
                  <option value="+41">🇨🇭 +41</option>
                </select>
                <input id="f-tel" name="telefon" type="tel" placeholder="XX XXXX XXXX">
              </div>
              <p class="feld-note">* Der Rabatt wird nur bei Angabe einer echten Telefonnummer gewährt.</p>
            </div>
            <div class="field">
              <label for="f-promo">Promocode</label>
              <input id="f-promo" name="promocode" placeholder="Das Feld ist optional">
            </div>
          </div>
        </div>

        <input type="hidden" name="formular" value="Ausführliche Anfrage (Formular unten)">

        <div class="hp-feld" aria-hidden="true">
          <label>Bitte dieses Feld frei lassen
            <input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label>
        </div>

        <div class="form-status" role="status" aria-live="polite"></div>

        <div class="form-abschluss">
          <button type="submit" class="btn btn-lg">Unverbindliche Anfrage</button>
          <label class="checkbox">
            <input type="checkbox" name="datenschutz_agb" required>
            <span>Die Hinweise aus der <a href="datenschutz.html">Datenschutzerklärung</a> und den
            <a href="agb.html">AGB</a> habe ich gelesen und akzeptiere diese. *</span>
          </label>
          <label class="checkbox">
            <input type="checkbox" name="newsletter">
            <span>Ich bin damit einverstanden, den Newsletter zu erhalten.</span>
          </label>
        </div>
      </form>
    </div>
  </div>
</section>
"""


def popups():
    """Три попапа как в референсе: скидка, exit-intent, подтверждение промокода."""
    return """
<!-- Попап 1: скидка (появляется через 25 секунд) -->
<div class="modal" id="modalPromo">
  <div class="modal-box">
    <button class="modal-close" data-close aria-label="Schließen">×</button>
    <div class="modal-discount">−10 %</div>
    <h3>auf Ihre erste Bestellung</h3>
    <p>Nur heute. Code beim Bestellen angeben:</p>
    <div class="promo-code">START10</div>
    <a href="#bestellen" class="btn btn-block" data-close>JETZT BESTELLEN</a>
  </div>
</div>

<!-- Попап 3: подтверждение промокода -->
<div class="modal" id="modalDanke">
  <div class="modal-box">
    <button class="modal-close" data-close aria-label="Schließen">×</button>
    <h3>Vielen Dank!</h3>
    <p>Ihr Promocode wurde aktiviert. Sie erhalten in Kürze eine Bestätigung per E-Mail.</p>
    <a href="#leistungen" class="btn btn-block" data-close>ZU DEN LEISTUNGEN</a>
  </div>
</div>
"""


def social_svg(name, size=18):
    """Настоящие логотипы соцсетей (контуры Simple Icons)."""
    d = {
      "instagram": '<path d="M12 2.16c3.2 0 3.58.01 4.85.07 1.17.05 1.8.25 2.23.41.56.22.96.48 1.38.9.42.42.68.82.9 1.38.16.42.36 1.06.41 2.23.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.05 1.17-.25 1.8-.41 2.23-.22.56-.48.96-.9 1.38-.42.42-.82.68-1.38.9-.42.16-1.06.36-2.23.41-1.27.06-1.65.07-4.85.07s-3.58-.01-4.85-.07c-1.17-.05-1.8-.25-2.23-.41-.56-.22-.96-.48-1.38-.9-.42-.42-.68-.82-.9-1.38-.16-.42-.36-1.06-.41-2.23C2.17 15.58 2.16 15.2 2.16 12s.01-3.58.07-4.85c.05-1.17.25-1.8.41-2.23.22-.56.48-.96.9-1.38.42-.42.82-.68 1.38-.9.42-.16 1.06-.36 2.23-.41C8.42 2.17 8.8 2.16 12 2.16zM12 0C8.74 0 8.33.01 7.05.07 5.78.13 4.9.33 4.14.63a5.9 5.9 0 0 0-2.13 1.38A5.9 5.9 0 0 0 .63 4.14c-.3.76-.5 1.64-.56 2.91C.01 8.33 0 8.74 0 12s.01 3.67.07 4.95c.06 1.27.26 2.15.56 2.91a5.9 5.9 0 0 0 1.38 2.13 5.9 5.9 0 0 0 2.13 1.38c.76.3 1.64.5 2.91.56C8.33 23.99 8.74 24 12 24s3.67-.01 4.95-.07c1.27-.06 2.15-.26 2.91-.56a5.9 5.9 0 0 0 2.13-1.38 5.9 5.9 0 0 0 1.38-2.13c.3-.76.5-1.64.56-2.91.06-1.28.07-1.69.07-4.95s-.01-3.67-.07-4.95c-.06-1.27-.26-2.15-.56-2.91a5.9 5.9 0 0 0-1.38-2.13A5.9 5.9 0 0 0 19.86.63c-.76-.3-1.64-.5-2.91-.56C15.67.01 15.26 0 12 0zm0 5.84a6.16 6.16 0 1 0 0 12.32 6.16 6.16 0 0 0 0-12.32zM12 16a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm7.85-10.4a1.44 1.44 0 1 1-2.88 0 1.44 1.44 0 0 1 2.88 0z"/>',
      "tiktok":    '<path d="M12.53.02C13.84 0 15.14.01 16.44 0c.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/>',
      "mail":      '<path d="M1.5 5.25A2.25 2.25 0 0 1 3.75 3h16.5a2.25 2.25 0 0 1 2.25 2.25v13.5A2.25 2.25 0 0 1 20.25 21H3.75a2.25 2.25 0 0 1-2.25-2.25V5.25zm2.4-.15 8.1 6.08 8.1-6.08H3.9zM21 6.9l-8.4 6.3a1 1 0 0 1-1.2 0L3 6.9v11.85c0 .41.34.75.75.75h16.5c.41 0 .75-.34.75-.75V6.9z"/>',
      "linkedin":  '<path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.42v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zm1.78 13.02H3.55V9h3.57v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/>',
    }
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor" '
            f'aria-hidden="true">{d[name]}</svg>')


# >>> ВПИШИТЕ ссылки на свои профили. Строку без ссылки сайт не показывает —
#     так в подвале не будет иконок, ведущих в никуда.
SOCIALS = [
    ("Instagram", "instagram", "#"),                                  # << вставьте ссылку на профиль
    ("LinkedIn",  "linkedin",  "#"),                                  # << вставьте ссылку на профиль
    ("WhatsApp",  "whatsapp",  f"https://wa.me/{CFG['whatsapp']}"),
    ("E-Mail",    "mail",      f"mailto:{CFG['email']}"),
]

def footer(depth=0):
    p = "../" * depth
    leistungen = "".join(f'<a href="{p}{f}">{n}</a>' for f, n, _ in LEISTUNGEN_MENU)
    socials = "".join(
        f'<a href="{url}" aria-label="{n}" title="{n}" target="_blank" rel="noopener">'
        f'{wa_svg(18) if key == "whatsapp" else social_svg(key)}</a>'
        for n, key, url in SOCIALS if url)
    return f"""
<footer>
  <div class="container">
    <div class="foot-grid">
      <div>
        <div class="logo logo-hell" style="margin-bottom:16px"><img src="{p}assets/logo-weiss.png" alt="{CFG['brand']}"></div>
        <!-- Языковые версии: заведите отдельные домены .at и .ch, когда выйдете на эти рынки -->
        <div class="countries">
          <span class="active">🇩🇪 Deutschland</span>
          <a href="#">🇦🇹 Österreich</a>
          <a href="#">🇨🇭 Schweiz</a>
        </div>
        <div class="foot-contact">
          📞 <a style="display:inline" href="tel:{CFG['phone_raw']}">{CFG['phone']}</a><br>
          ✉ <a style="display:inline" href="mailto:{CFG['email']}">{CFG['email']}</a><br>
          💬 <a style="display:inline" href="https://wa.me/{CFG['whatsapp']}">WhatsApp {CFG['whatsapp_display']}</a>
        </div>
        <p class="foot-disclaimer">
          {CFG['brand']} ist eine Plattform, die Studierenden akademische Unterstützung vermittelt.
          Die von unseren Experten erstellten Texte sind nicht zur Weitergabe oder Nutzung als
          fertige Prüfungsleistungen vorgesehen.
        </p>
        <div class="socials">{socials}</div>
      </div>
      <div>
        <h4>Über {CFG['brand']}</h4>
        <a href="{p}blog/index.html">Blog</a>
        <a href="{p}erfahrungen.html">Erfahrungen</a>
        <a href="{p}preise.html">Preise</a>
        <a href="{p}ueber-uns.html">Über uns</a>
        <a href="{p}kontakt.html">Kontakt</a>
      </div>
      <div>
        <h4>Arbeiten</h4>
        {leistungen}
      </div>
      <div>
        <h4>Rechtliches</h4>
        <a href="{p}impressum.html">Impressum</a>
        <a href="{p}datenschutz.html">Datenschutzerklärung</a>
        <a href="{p}agb.html">AGB</a>
        <a href="{p}widerruf.html">Widerrufsbelehrung</a>
      </div>
    </div>
    <div class="foot-bottom">
      <p>© 2026 {CFG['brand']}. Alle Rechte vorbehalten.</p>
    </div>
  </div>
</footer>

<div class="disclaimer">
  <div class="container">
    Die von unseren Autoren erstellten Texte dienen ausschließlich wissenschaftlichen Forschungs- und Studienzwecken.
    Sie sind nicht zur Weitergabe oder Einreichung als eigene Prüfungsleistung vorgesehen.
    Wir unterstützen oder tolerieren keinerlei Form von Plagiaten oder Täuschungsversuchen.
  </div>
</div>

{popups()}
{proven_widget()}

<a class="wa" href="https://wa.me/{CFG['whatsapp']}" aria-label="WhatsApp" target="_blank" rel="noopener">{wa_svg(32)}</a>

<!-- Панель действий: видна только на телефоне, всегда под рукой -->
<nav class="mobil-bar" aria-label="Schnellzugriff">
  <a class="mb-tel" href="tel:{CFG['phone_raw']}">
    <svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="2"
         stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .3 1.9.6 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.5 2.8.6a2 2 0 0 1 1.7 2z"/></svg>
    <span>Anrufen</span>
  </a>
  <a class="mb-wa" href="https://wa.me/{CFG['whatsapp']}" target="_blank" rel="noopener">
    {wa_svg(20)}<span>WhatsApp</span>
  </a>
  <a class="mb-cta" href="{p}preise.html#kostenrechner">Preis berechnen</a>
</nav>
<script src="{p}assets/main.js"></script>
</body>
</html>
"""

def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    content = "\n".join(line.rstrip() for line in content.split("\n"))
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("✓", path)


# ============================================================
# СЕКЦИИ ГЛАВНОЙ (структура как в референсе)
# ============================================================

# >>> ВПИШИТЕ реальные оценки, когда появятся отзывы (файл иконки, оценка, площадка).
# Пока стоят нули — полоса рейтингов на сайте не выводится.
BEWERTUNGEN = [("provenexpert", "0.0", "ProvenExpert"),
               ("trustami",     "0.0", "Trustami"),
               ("realreviews",  "0.0", "RealReviews"),
               ("forum",        "0.0", "Bewertungsforum")]


def hero_vertrauen():
    """Одна короткая строка со способами оплаты — остальное доверие
    уже перечислено в списке выше и в полосе гарантий под первым экраном."""
    logos = "".join(
        f'<img src="assets/pay/{d}.png" alt="{n}" loading="lazy">'
        for n, d in [("PayPal", "paypal"), ("Apple Pay", "applepay"),
                     ("Google Pay", "googlepay"), ("SEPA", "sepa")])
    return f"""
      <div class="hero-vertrauen">
        <span class="hv-titel">Sichere Zahlung</span>{logos}
      </div>"""


def badges_row():
    """Полоса рейтингов. Иконки лежат в assets/badges/.
    >>> ОЦЕНКИ должны быть настоящими: официальный бейдж площадка выдаёт готовым
    кодом после того, как у вас появятся отзывы. Выдуманные цифры = §5 UWG."""
    items = BEWERTUNGEN
    # пока все оценки нули — полосу не показываем: «0.0 ★» выглядит как ошибка
    # и всё равно ничего не доказывает. Впишите реальные цифры — полоса появится сама.
    if all(w in ("0.0", "0", "", None) for _, w, _ in items):
        return ""
    cells = "".join(
        f'<div class="badge" title="{name}">'
        f'<span class="badge-ico"><img src="assets/badges/{datei}.png" alt="{name}" loading="lazy"></span>'
        f'<b>{wert}</b><span class="badge-star">★</span></div>'
        for datei, wert, name in items)
    return f'<div class="badges">{cells}</div>'


def hinweise():
    return f"""
<section style="padding:44px 0" class="section-alt">
  <div class="container">
    <div class="promises" style="margin-top:0">
      <div class="promise"><span class="ico">💳</span><b>Teilzahlung möglich</b><small>In Raten statt alles auf einmal</small></div>
      <div class="promise"><span class="ico">🚫</span><b>Kein ChatGPT</b><small>Jeder Text wird von Hand verfasst</small></div>
      <div class="promise"><span class="ico">€</span><b>Unterstützung ab {CFG['ab_preis']} €</b><small>Transparent, ohne versteckte Kosten</small></div>
      <div class="promise"><span class="ico">⏱</span><b>Termingerechte Lieferung</b><small>Auch bei kurzen Fristen</small></div>
    </div>
  </div>
</section>
"""


def intro_text():
    return f"""
<section>
  <div class="container narrow center">
    <h2>{CFG['brand']} — Agentur für wissenschaftliche Unterstützung</h2>
    <p class="lead">Als Agentur für wissenschaftliche Unterstützung begleiten wir Studierende im gesamten DACH-Raum bei
    wissenschaftlichen Arbeiten — von der Themenfindung über die Literaturrecherche bis zur fertigen
    Mustervorlage. Jeder Auftrag wird von einem Fachautor mit abgeschlossenem Studium bearbeitet,
    von Hand geschrieben und vor der Lieferung auf Plagiate und KI-Anteile geprüft.</p>
  </div>
</section>
"""


def vorteile():
    return f"""
<section class="section-alt">
  <div class="container">
    <div class="center" style="margin-bottom:34px">
      <h2>Ihre Vorteile auf einen Blick</h2>
      <p class="lead">Wir garantieren Diskretion, geschützte Daten und absolute Sicherheit — von der ersten Anfrage bis zur Lieferung.</p>
    </div>
    {garantien_cards()}
    <div class="dual-cta">
      <a href="#bestellen" class="cta-dunkel">
        {svg("stift", 20)}<span>Jetzt Anfrage stellen</span><i class="pfeil">›</i>
      </a>
      <a href="https://wa.me/{CFG['whatsapp']}" class="cta-gruen">
        {wa_svg(20)}<span>Per WhatsApp Kontakt aufnehmen</span><i class="pfeil">›</i>
      </a>
    </div>
  </div>
</section>
"""


def schritte_num(name="wissenschaftlichen Arbeit"):
    steps_data = [
        ("01", "Formular ausfüllen", "Tragen Sie Thema, Umfang, Fachgebiet und Frist ein — das dauert zwei Minuten und ist unverbindlich.", True),
        ("02", "Kontakt mit Kundensupport", "Unser Team klärt offene Fragen, prüft die Machbarkeit und nennt Ihnen einen verbindlichen Festpreis.", False),
        ("03", "Fachautor startet mit der Ausarbeitung", "Nach Bestätigung beginnt ein passender Fachautor. Über Ihren persönlichen Ansprechpartner bleiben Sie während der gesamten Bearbeitung informiert.", False),
        ("04", "Textgrundlage erhalten & überarbeiten", "Sie erhalten eine individuell ausgearbeitete Textgrundlage inklusive Plagiats- und KI-Bericht — plus 14 Tage kostenlose Korrekturen.", False),
    ]
    cards = ""
    for num, title, text, cta in steps_data:
        btn = '<a href="#bestellen" class="btn">jetzt bestellen</a>' if cta else ""
        cards += f'<div class="step-card"><div class="num">{num}</div><h3>{title}</h3><p>{text}</p>{btn}</div>'
    return f"""
<section>
  <div class="container">
    <div class="center" style="margin-bottom:38px">
      <h2>Ihr Weg in vier Schritten</h2>
    </div>
    <div class="steps-num">{cards}</div>
  </div>
</section>
"""


# Способы оплаты. logos — файлы из assets/pay/ (можно несколько на карточку),
# ico — иконка из набора svg(), если официального логотипа нет.
# >>> ЗАМЕНИТЬ: положите официальные visa.png и mastercard.png в assets/pay/
#     и впишите их в logos первой карточки вместо ico.
PAYMENTS = [
    ("Kredit- und Debitkarte", [],                        "karte", "Visa und Mastercard"),
    ("PayPal",                 ["paypal"],                None,    "Käuferschutz inklusive"),
    ("Apple Pay & Google Pay", ["applepay", "googlepay"], None,    "Bezahlen in zwei Klicks"),
    ("SEPA-Überweisung",       ["sepa"],                  None,    "Klassische Banküberweisung"),
]

def zahlung():
    cells = ""
    for name, logos, ico, desc in PAYMENTS:
        if logos:
            marken = "".join(
                f'<img src="assets/pay/{d}.png" alt="{name}" loading="lazy">' for d in logos)
            kopf = f'<span class="pay-logo">{marken}</span>'
        else:
            kopf = f'<span class="pay-ico">{svg(ico, 26)}</span>'
        cells += f'<div class="paycard">{kopf}<b>{name}</b><small>{desc}</small></div>'
    return f"""
<section class="section-alt">
  <div class="container">
    <div class="center" style="margin-bottom:32px">
      <h2>Bezahlen Sie mit nur 2 Klicks</h2>
      <p class="lead">Vier Zahlungsarten — sicher, verschlüsselt und ohne zusätzliche Gebühren.</p>
    </div>
    <div class="paygrid">{cells}</div>
  </div>
</section>
"""


TOOLS = [
    ("PlagAware", "plagaware", "Die beste Plagiatsprüfung für deutsche Texte"),
    ("Turnitin",  "turnitin",  "Smarte Prüfung für wissenschaftliche Arbeiten"),
    ("PlagScan",  "plagscan",  "Online-Plagiatssoftware für akademische Texte"),
    ("Copyleaks", "copyleaks", "Plagiate und KI-generierte Inhalte erkennen"),
    ("GPT Zero",  "gptzero",   "KI-generierten Text identifizieren"),
]

def plagiat_tools():
    # >>> ЗАМЕНИТЬ чипы на логотипы сервисов, когда получите разрешение на их использование
    cells = "".join(
        f'<div class="tool"><span class="tool-logo"><img src="assets/tools/{datei}.png" alt="{name}" loading="lazy"></span>'
        f'<b>{name}</b><small>{desc}</small></div>'
        for name, datei, desc in TOOLS)
    return f"""
<section class="section-alt" id="plagiat">
  <div class="container">
    <div class="center" style="margin-bottom:36px">
      <p class="eyebrow">Plagiats- und KI-Reports</p>
      <h2 class="h2-gross">Alle unsere Arbeiten sind garantiert frei von Plagiaten und KI.</h2>
      <p class="lead lead-blau">Darauf können Sie sich verlassen. Wir verwenden moderne Tools, um Plagiate und
      KI-generierten Text zu erkennen — darunter Programme, die an zahlreichen deutschen Universitäten
      und Fachhochschulen im Einsatz sind. Am Ende erhalten Sie zwei umfassende Reports, die einen
      plagiats- und KI-freien Text bestätigen.</p>
    </div>
    <div class="tools">{cells}</div>
  </div>
</section>
"""


SPECS = [
    ("kappe","BWL"), ("euro","VWL"), ("blitz","Marketing"), ("person","Management"),
    ("schild","Jura"), ("schild","Juristisches Gutachten"), ("lupe","Medizin"),
    ("lupe","Zahnmedizin"), ("schild","Pharmakologie"), ("person","Pflegewissenschaften"),
    ("chat","Psychologie"), ("kappe","Pädagogik"), ("person","Soziale Arbeit"),
    ("chat","Soziologie"), ("paket","Politikwissenschaften"), ("stift","Philosophie"),
    ("stift","Geschichte"), ("stift","Germanistik"), ("chat","Anglistik"),
    ("chat","Medienwissenschaften"), ("robot","Informatik"), ("blitz","Mathematik"),
    ("muenzen","Statistik"), ("blitz","Physik"), ("lupe","Chemie"), ("lupe","Biologie"),
    ("paket","Maschinenbau"), ("blitz","Elektrotechnik"), ("paket","Bauingenieurwesen"),
    ("schloss","Architektur"), ("karte","Finanzwissenschaften"), ("uhr","Sportwissenschaften"),
    ("paket","Tourismus"), ("person","Gender Studies"), ("kappe","VWA"),
    ("stift","Wissenschaftlicher Artikel"),
]

def fachrichtungen_grid():
    cells = "".join(
        f'<a class="fach-karte" href="#bestellen"><span class="fach-ico">{svg(i, 22)}</span>{n}</a>'
        for i, n in SPECS)
    return f"""
<section id="fachrichtungen">
  <div class="container">
    <div class="center" style="margin-bottom:36px">
      <h2 class="h2-sans">Alle Fachrichtungen</h2>
      <p class="lead">Wir unterstützen Sie in über 50 Fachgebieten —
      von Jura bis Psychologie.</p>
    </div>
    <div class="fachgrid">{cells}</div>
  </div>
</section>
"""


def datenschutz_block():
    """Слева короткий текст о конфиденциальности, справа сетка 2×2 с гарантиями приватности."""
    punkte = [("dsgvo",  "DSGVO-konform",          "Datenschutz nach europäischen Standards"),
              ("anonym", "Anonyme Zusammenarbeit", "Schutz Ihrer Identität"),
              ("sicher", "Sichere Datenübertragung", "Geschützte Kommunikation"),
              ("akte",   "Strenge Vertraulichkeit", "Diskrete Projektabwicklung")]
    karten = "".join(
        f'<div class="ds-karte"><span class="ds-ava">{svg(i, 32)}</span><b>{t}</b><small>{u}</small></div>'
        for i, t, u in punkte)
    return f"""
<section class="section-alt" id="datenschutz">
  <div class="container ds-grid">
    <div>
      <h2 class="h2-sans">Datenschutz und Vertraulichkeit</h2>
      <p class="lead">Ihre persönlichen Daten und Projektunterlagen behandeln wir streng
      vertraulich und gemäß den geltenden Datenschutzbestimmungen. Weitere Informationen
      finden Sie in unserer <a href="datenschutz.html">Datenschutzerklärung</a>.</p>
    </div>
    <div class="ds-panel">{karten}</div>
  </div>
</section>
"""


def auswahl():
    data = [
        ("Persönliches Gespräch", "Wir prüfen nicht nur den Lebenslauf, sondern sprechen mit jedem Bewerber über Fachgebiet, Arbeitsweise und Erfahrung."),
        ("Testaufgabe", "Jeder Bewerber verfasst eine wissenschaftliche Probearbeit in seinem Fachbereich — bezahlt und unter realen Bedingungen."),
        ("Akademische Standards", "Alle Testarbeiten werden nach denselben Kriterien bewertet: Methodik, Quellenarbeit, Argumentation und Sprache."),
        ("Laufende Qualitätskontrolle", "Auch nach der Aufnahme wird jede Arbeit stichprobenartig geprüft. Kundenbewertungen fließen in die Auftragsvergabe ein."),
    ]
    cells = "".join(f'<div class="select-step"><h3>{t}</h3><p>{d}</p></div>' for t, d in data)
    return f"""
<section class="section-alt">
  <div class="container">
    <div class="center" style="margin-bottom:36px">
      <h2>So wählen wir unsere Fachautoren aus</h2>
      <p class="lead">Strenges Auswahlverfahren und echte Expertise — nur etwa jeder zehnte Bewerber schreibt am Ende für uns.</p>
    </div>
    <div class="select-steps">{cells}</div>
  </div>
</section>
"""


def seo_texts():
    return f"""
<section>
  <div class="container seo-block">
    <h2>Wissenschaftliche Schreibunterstützung: professionelle akademische Hilfe</h2>
    <p>Wissenschaftliche Schreibunterstützung bedeutet, dass ein Fachautor mit abgeschlossenem Studium einen
    Mustertext nach Ihren Vorgaben erstellt. Der Text folgt den formalen Anforderungen Ihrer Hochschule,
    nutzt einschlägige Fachliteratur und ist methodisch nachvollziehbar aufgebaut. Sie erhalten damit eine
    Orientierung, an der Sie Ihre eigene Arbeit ausrichten können — inhaltlich, strukturell und sprachlich.</p>
    <p>Der häufigste Grund für eine Anfrage ist nicht fehlendes Wissen, sondern fehlende Zeit. Prüfungsphase,
    Nebenjob, Praktikum oder familiäre Verpflichtungen kollidieren regelmäßig mit der Bearbeitungsfrist.
    Hinzu kommt, dass Betreuerinnen und Betreuer oft wenig Kapazität für Rückfragen haben und Feedback
    erst dann kommt, wenn die Struktur längst festliegt.</p>

    <h2>So finden wir passende akademische Fachautoren</h2>
    <p>Nach Ihrer Anfrage prüft ein Kundenbetreuer zunächst Thema, Umfang und Frist. Anschließend wird der
    Auftrag intern an Autoren des passenden Fachgebiets ausgeschrieben. Entscheidend sind drei Kriterien:
    fachliche Nähe zum Thema, Erfahrung mit der geforderten Methodik und freie Kapazität bis zum Liefertermin.</p>
    <p>Sie erhalten das Profil des vorgesehenen Autors, bevor die Arbeit beginnt, und können jederzeit einen
    Wechsel verlangen, falls die Zusammenarbeit nicht passt. Die Kommunikation läuft dabei durchgehend
    anonym über unsere Plattform.</p>

    <h2>Akademische Schreibunterstützung in Deutschland, Österreich und der Schweiz</h2>
    <p>Die Anforderungen an wissenschaftliche Arbeiten unterscheiden sich zwischen Hochschulen deutlich —
    beim Zitierstil, beim Umfang, bei der Gewichtung von Theorie und Empirie. Unsere Autoren arbeiten
    deshalb immer mit dem Leitfaden Ihres Instituts und nicht mit allgemeinen Vorlagen.</p>
    <p>Die Zusammenarbeit läuft vollständig online, weshalb Ihr Standort keine Rolle spielt. Alle Daten
    werden verschlüsselt übertragen und auf Servern in der EU verarbeitet — vollständig DSGVO-konform.</p>
  </div>
</section>
"""


def ueber_uns():
    """Второй блок: «О нас» — длинный текст по центру и три акцента
    с фирменными знаками в стиле компаса (стрелка, роза ветров, кольцо)."""
    return f"""
<section id="ueber-uns" class="ueber">
  <div class="container ueber-inhalt">
    <h2 class="h2-sans">Akademische Fachautoren finden — passend zu Ihrem Fachgebiet</h2>

    <p>Bei {CFG['brand']} finden Sie akademische Autorinnen und Autoren, die fachlich zu Ihrem
    Studiengang, Ihrem Thema und den Vorgaben Ihrer Hochschule passen. Geprüfte Expertinnen und
    Experten mit Bachelor-, Master- oder Doktortitel begleiten Studierende bei wissenschaftlichen
    Arbeiten — von der Hausarbeit über die Bachelor- und Masterarbeit bis zur Dissertation.
    Unser Service deckt mehr als 30 Fachrichtungen ab: von BWL und Jura über Psychologie und
    Informatik bis hin zu Medizin und Ingenieurwissenschaften. Sie sehen Arbeitsproben ein,
    wählen einen passenden Autor aus und kommunizieren während des gesamten Projekts über
    unser Support-Team.</p>

    <p>Jeder Auftrag beginnt mit einem persönlichen Gespräch: Wir klären Thema, Umfang, Methodik
    und Frist, prüfen die Anforderungen Ihres Instituts und schlagen erst danach einen Autor vor.
    Sie erhalten die Arbeit in Etappen, geben nach jedem Kapitel Feedback und behalten die
    inhaltliche Kontrolle über das gesamte Projekt. Vor der Lieferung durchläuft jeder Text eine
    Plagiats- und KI-Prüfung sowie ein sprachliches Lektorat — beide Berichte gehören ohne
    Aufpreis zum Lieferumfang.</p>

    <p>Unser Anspruch ist klar: höchste Qualität, absolute Vertraulichkeit und individuelle
    Betreuung. Ihre Daten werden verschlüsselt übertragen, auf Servern in der EU verarbeitet und
    niemals an Dritte weitergegeben — auch der Autor erfährt Ihren echten Namen nicht.</p>

    <div class="akzente">
      <div class="akzent">
        <svg viewBox="0 0 64 64" width="62" height="62" aria-hidden="true">
          <path d="M32 4 42 32 32 60 22 32z" fill="#132B54"/>
          <path d="M32 4 42 32H32z" fill="#5B72E8"/>
          <circle cx="32" cy="32" r="4.6" fill="#fff"/>
          <circle cx="32" cy="32" r="4.6" fill="none" stroke="#132B54" stroke-width="2"/>
        </svg>
        <b>Freie Autorenwahl</b>
        <small>Profil ansehen, Autor auswählen, jederzeit wechseln</small>
      </div>

      <div class="akzent">
        <svg viewBox="0 0 64 64" width="62" height="62" aria-hidden="true">
          <path d="M32 2 38 26 62 32 38 38 32 62 26 38 2 32 26 26z" fill="#5B72E8"/>
          <path d="M32 2 38 26 62 32 38 38z" fill="#132B54"/>
          <circle cx="32" cy="32" r="5" fill="#C8A24A"/>
        </svg>
        <b>Geprüfte Qualifikation</b>
        <small>Abschluss verifiziert, Probearbeit bestanden</small>
      </div>

      <div class="akzent">
        <svg viewBox="0 0 64 64" width="62" height="62" aria-hidden="true">
          <circle cx="32" cy="32" r="26" fill="none" stroke="#132B54" stroke-width="4"/>
          <path d="M32 0v10M32 54v10M0 32h10M54 32h10" stroke="#132B54" stroke-width="4" stroke-linecap="round"/>
          <circle cx="32" cy="32" r="9" fill="#5B72E8"/>
        </svg>
        <b>Feste Ansprechperson</b>
        <small>Ein Betreuer von der Anfrage bis zur Abgabe</small>
      </div>
    </div>
  </div>
</section>
"""


def video_block():
    """Короткий структурированный блок «So arbeiten wir»: слева видео, справа
    четыре пункта процесса в две колонки.

    Видео грузится ТОЛЬКО после клика — так требует DSGVO.
    >>> ЗАМЕНИТЬ data-yt на ID своего ролика (часть после v= в ссылке YouTube).
    """
    punkte = [
        ("person", "Ihr Autor", "Zertifizierter Akademiker aus Ihrem Fachbereich"),
        ("chat",   "Fester Ansprechpartner", "Rückfragen und Zwischenstände in jeder Phase"),
        ("schild", "Doppelte Prüfung", "Plagiats- und KI-Report vor der Lieferung"),
        ("stift",  "Unbegrenzte Korrekturen", "Änderungsschleifen bis zum Ergebnis"),
    ]
    lis = "".join(
        f'<div class="prozess"><span class="prozess-ico">{svg(i, 20)}</span>'
        f'<div><b>{t}</b><small>{d}</small></div></div>' for i, t, d in punkte)
    return f"""
<section id="video" class="section-alt video-sektion">
  <div class="container video-grid">
    <div>
      <div class="video-facade" id="videoFacade" data-yt="VIDEO_ID"
           role="button" tabindex="0" aria-label="Video abspielen">
        <div class="video-mitte"><span class="play">▶</span></div>
        <div class="video-titel">{CFG['brand']} — Wir begleiten Sie bei Ihrer wissenschaftlichen Arbeit</div>
      </div>
      <p class="video-hinweis">Das Video wird erst nach dem Klick von YouTube geladen — vorher werden keine Daten übertragen.</p>
    </div>

    <div class="ueber-text">
      <p class="eyebrow">So arbeiten wir</p>
      <h2 class="h2-sans">Vier Dinge, die bei jedem Auftrag gleich bleiben</h2>
      <div class="prozess-grid">{lis}</div>
      <a href="#bestellen" class="btn">Unverbindliche Anfrage</a>
    </div>
  </div>
</section>
"""


def review_badges():
    """Наградные бейджи площадок отзывов.
    >>> ЗАМЕНИТЬ на настоящие: их выдаёт сама площадка готовым HTML-кодом
    после того, как у вас накопятся отзывы. Свои рисовать нельзя — §5 UWG."""
    return f"""
<section class="section-alt" id="auszeichnungen">
  <div class="container">
    <div class="center" style="margin-bottom:34px">
      <p class="eyebrow">Ausgezeichnet</p>
      <h2>Bewertungen unabhängiger Plattformen</h2>
      <p class="lead">Unsere Kunden bewerten uns auf Portalen, die wir nicht kontrollieren.</p>
    </div>
    <div class="siegel">
      <div class="siegel-dunkel">
        <div class="siegel-top"><span class="siegel-check">✓</span><span class="siegel-sterne">★★★★★</span></div>
        <div class="siegel-titel">Top<br><b>Dienstleister</b></div>
        <div class="siegel-fuss">Platzhalter — echtes Siegel einfügen</div>
      </div>

      <div class="siegel-orange">
        <div class="siegel-marke">Bewertungsportal</div>
        <div class="siegel-note">SEHR GUT</div>
        <div class="siegel-sterne-gross">★★★★★</div>
        <div class="siegel-zahl">0,00 / 5,00</div>
        <div class="siegel-quellen">(0 Quellen)</div>
        <div class="siegel-anzahl">0 Kundenbewertungen</div>
      </div>

      <div class="siegel-hell">
        <div class="siegel-top-hell">Customer opinions<br><small>(last 12 months)</small></div>
        <div class="siegel-teal">TOP<br>SERVICE PROVIDER<br><b>2026</b></div>
        <div class="siegel-fuss-hell">✓ Bewertungsportal</div>
      </div>
    </div>
  </div>
</section>
"""


def proven_widget():
    """Плавающий виджет с наградами справа (как ProvenExpert).
    >>> ЗАМЕНИТЬ на embed-код площадки, когда получите настоящую награду."""
    return """
<!-- Плавающий бейдж справа. Чтобы убрать — удалите этот блок. -->
<div class="pe-widget" id="peWidget">
  <button class="pe-close" id="peClose" aria-label="Schließen">×</button>
  <div class="pe-card">
    <div class="pe-head">Customer opinions<br><small>(last 12 months)</small></div>
    <div class="pe-body pe-teal">TOP<br>SERVICE PROVIDER<br><b>2026</b><span>More info ⓘ</span></div>
    <div class="pe-foot">✓ Bewertungsportal</div>
  </div>
  <div class="pe-card">
    <div class="pe-head">Customer opinions<br><small>(last 12 months)</small></div>
    <div class="pe-body pe-gold">TOP<br>RECOMMENDATION<br><b>2026</b><span>More info ⓘ</span></div>
    <div class="pe-foot">✓ Bewertungsportal</div>
  </div>
</div>
"""


# ============================================================
# ГЛАВНАЯ
# ============================================================
def build_index():
    """Порядок секций повторяет референс akad-eule.de."""
    html = head(
        f"Agentur für wissenschaftliche Unterstützung | {CFG['brand']}",
        f"Akademische Schreibunterstützung ab {CFG['ab_preis']} € pro Seite. Ohne KI, plagiatsfrei, mit Geld-zurück-Garantie. Anonym und DSGVO-konform.",
        "index.html")
    html += header()

    # 1. Первый экран: слева оффер и доверие, справа — анкета-калькулятор
    html += f"""
<section class="hero hero-calc" id="rechner">
  <div class="container hero-grid">
    <div>
      <p class="eyebrow">Akademische Schreibunterstützung in Deutschland</p>
      <h1>Ghostwriting Agentur in Deutschland</h1>
      <p class="sub">Agentur für wissenschaftliche Unterstützung. {CFG['brand']} steht für professionelle
      Begleitung durch erfahrene Fachautoren, individuelle Betreuung und termingerechte Umsetzung —
      garantiert ohne KI und plagiatsfrei.</p>
      <ul class="hero-list">
        <li>Keine KI-generierten Inhalte</li>
        <li>Plagiats- und KI-Report inklusive</li>
        <li>14 Tage kostenlose Korrekturen</li>
        <li>Vollständige Anonymität, DSGVO-konform</li>
        <li>Teilzahlung möglich</li>
      </ul>
      {hero_vertrauen()}
      {badges_row()}
    </div>
    <div class="hero-foto">
      <div class="foto-karte">
        <img src="assets/img/berater-frei.png" alt="" aria-hidden="true">
        <span class="chip-dunkel">[Experte geprüft]</span>
        <span class="chip-gold">APA · 2026</span>
      </div>
    </div>

    <div>
      {calc_widget(hero=True)}
    </div>
  </div>
</section>
"""
    html += promises()          # 2. четыре обещания
    html += ueber_uns()         # 5. «О нас»: текст по центру + три акцента
    html += video_block()       # 5а. видео слева, чек-лист справа
    html += vorteile()          # 6. шесть преимуществ + двойной CTA
    html += schritte_num()      # 7. путь в четыре шага
    html += wa_band()           # WhatsApp-призыв
    html += plans()             # 8. четыре тарифа
    html += review_badges()     # 8а. наградные бейджи
    html += zahlung()           # 9. способы оплаты
    html += authors()           # 10. эксперты
    html += wa_band('Ihren passenden Autor finden', 'Schreiben Sie uns — wir antworten in der Regel in 30 Minuten.')
    html += plagiat_tools()     # 11. плагиат и ИИ
    html += datenschutz_block() # 11а. конфиденциальность + авторы
    html += fachrichtungen_grid()  # 12. специальности
    html += auswahl()           # 13. как отбираем авторов

    # 14. блок услуг со ссылками на посадочные
    cards = "".join(
        f'<a class="card" href="{f}"><h3>{n}</h3><p>{pr} pro Normseite</p></a>'
        for f, n, pr in LEISTUNGEN_MENU)
    html += f"""
<section id="leistungen">
  <div class="container">
    <div class="center" style="margin-bottom:30px"><h2>Unsere Leistungen</h2></div>
    <div class="cards">{cards}</div>
  </div>
</section>
"""
    html += wa_band('Noch Fragen? Fragen Sie direkt per WhatsApp', 'Kostenlose Beratung, unverbindlich und anonym.')
    html += seo_texts()         # 15. SEO-тексты
    html += faq(FAQ_COMMON, "FAQ: akademische Unterstützung in Deutschland")  # 16. FAQ из 9 вопросов
    html += order_form()        # 17. полная форма заказа
    html += footer()            # 18. подвал + попапы
    write("index.html", html)


# ============================================================
# ПОСАДОЧНЫЕ СТРАНИЦЫ УСЛУГ
# ============================================================
SERVICES = [
  {
    "slug": "bachelorarbeit-schreiben-lassen",
    "name": "Bachelorarbeit",
    "h1": "Unterstützung bei der Bachelorarbeit",
    "title": "Unterstützung bei der Bachelorarbeit — ohne KI, plagiatsfrei | {b}",
    "desc": "Unterstützung bei der Bachelorarbeit ab 35 € pro Seite: geprüfte Autoren, Plagiatsprüfung inklusive, 14 Tage kostenlose Korrekturen, anonym und DSGVO-konform.",
    "typ": "1.10",
    "lead": "Von der Themenfindung bis zur fertigen Mustervorlage: Wir unterstützen Sie bei Ihrer Bachelorarbeit — garantiert ohne KI, plagiatsfrei und mit Geld-zurück-Garantie.",
    "umfang": "40–80 Seiten", "dauer": "4–8 Wochen", "ab": "35 €",
    "sections": [
      ("Wann sich Unterstützung bei der Bachelorarbeit lohnt",
       "Die Bachelorarbeit fällt fast immer in die Phase, in der ohnehin alles gleichzeitig passiert: letzte Klausuren, Nebenjob, oft schon der Berufseinstieg. Wer dann noch drei Monate für Recherche, Methodik und Schreibarbeit einplanen muss, gerät schnell in Verzug. Hinzu kommt, dass viele Betreuerinnen und Betreuer wenig Zeit für Rückfragen haben und Feedback erst spät kommt — wenn die Struktur der Arbeit längst steht."
       "<br><br>Unsere Autoren übernehmen genau die Teile, an denen es klemmt: die saubere Gliederung, die methodisch korrekte Auswertung, die belastbare Literaturbasis. Sie können den fertigen Mustertext als Orientierung für Ihre eigene Arbeit nutzen und behalten die inhaltliche Kontrolle über jedes Kapitel."),
      ("Aufbau einer Bachelorarbeit",
       "Der formale Aufbau ist an fast allen deutschen Hochschulen gleich. Abweichungen ergeben sich meist nur aus dem Leitfaden des jeweiligen Instituts — den wir bei der Bearbeitung immer zugrunde legen."),
    ],
    "table": [
      ("Deckblatt", "Titel, Name, Matrikelnummer, Betreuer, Abgabedatum", "1 Seite"),
      ("Abstract", "Kurzfassung von Fragestellung, Methode und Ergebnis", "1 Seite"),
      ("Inhaltsverzeichnis", "Gliederung mit Seitenzahlen, automatisch erzeugt", "1–2 Seiten"),
      ("Einleitung", "Problemstellung, Forschungsfrage, Zielsetzung, Aufbau", "5–8 %"),
      ("Theoretischer Teil", "Begriffe, Forschungsstand, theoretischer Rahmen", "30–40 %"),
      ("Methodik", "Forschungsdesign, Datenerhebung, Auswertungsverfahren", "10–15 %"),
      ("Ergebnisse", "Darstellung der Befunde, Tabellen und Abbildungen", "20–25 %"),
      ("Diskussion", "Interpretation, Bezug zur Theorie, Limitationen", "10–15 %"),
      ("Fazit", "Beantwortung der Forschungsfrage, Ausblick", "5 %"),
      ("Literaturverzeichnis", "Alle Quellen nach vorgegebenem Zitierstil", "3–6 Seiten"),
      ("Anhang", "Fragebögen, Transkripte, Auswertungstabellen", "variabel"),
      ("Eidesstattliche Erklärung", "Unterschriebene Erklärung der Eigenständigkeit", "1 Seite"),
    ],
    "faq": [
      ("Wie lange dauert eine Bachelorarbeit bei Ihnen?",
       "In der Regel vier bis acht Wochen, abhängig von Umfang und Fachrichtung. Eilaufträge ab sieben Tagen sind gegen Zuschlag möglich — sprechen Sie uns an, bevor Sie bestellen."),
      ("Bekomme ich die Arbeit in Teilen?",
       "Ja. Standard ist die kapitelweise Lieferung: Sie erhalten Gliederung, Theorieteil, Methodik und Ergebnisteil nacheinander und können nach jedem Schritt Feedback geben."),
      ("Was kostet eine Bachelorarbeit mit 60 Seiten?",
       "Bei der Stufe Standard und normaler Frist liegt der Richtwert bei etwa 3.500 €. Den genauen Preis berechnet Ihnen der Preisrechner auf dieser Seite in wenigen Sekunden."),
      ("Wird auch die empirische Auswertung übernommen?",
       "Ja — quantitativ mit SPSS, R oder Excel, qualitativ mit MAXQDA oder inhaltsanalytisch nach Mayring. Die Auswertungsdateien erhalten Sie zusammen mit der Arbeit."),
    ],
  },
  {
    "slug": "masterarbeit-schreiben-lassen",
    "name": "Masterarbeit",
    "h1": "Unterstützung bei der Masterarbeit",
    "title": "Unterstützung bei der Masterarbeit — geprüfte Fachautoren | {b}",
    "desc": "Unterstützung bei der Masterarbeit: empirisch oder theoretisch, von Autoren mit Master- oder Doktortitel. Plagiatsfrei, ohne KI, mit Geld-zurück-Garantie.",
    "typ": "1.20",
    "lead": "Anspruchsvolle Forschungsfragen, eigene Empirie, hohe Erwartungen an die Methodik — die Masterarbeit ist eine andere Liga als der Bachelor. Unsere Autoren mit Master- und Doktorabschluss begleiten Sie durch alle Phasen.",
    "umfang": "60–100 Seiten", "dauer": "6–12 Wochen", "ab": "42 €",
    "sections": [
      ("Was bei der Masterarbeit anders ist",
       "Im Master wird nicht nur korrekte Wiedergabe des Forschungsstands erwartet, sondern ein eigener Beitrag: eine präzise formulierte Forschungslücke, eine begründete Methodenwahl und eine Diskussion, die über die Zusammenfassung der Ergebnisse hinausgeht. Genau daran scheitern viele Arbeiten — nicht an der Sprache, sondern an der Argumentationslogik."
       "<br><br>Deshalb arbeiten an Masterarbeiten bei uns ausschließlich Autoren, die selbst auf diesem Niveau geforscht haben. Sie prüfen zuerst die Forschungsfrage auf Tragfähigkeit und schlagen Anpassungen vor, bevor eine einzige Seite geschrieben wird."),
      ("Empirische Methoden, die wir abdecken",
       "Quantitativ: deskriptive Statistik, Regressionsanalysen, Strukturgleichungsmodelle, Faktorenanalyse — mit SPSS, R, Stata oder Python. Qualitativ: Experteninterviews, Inhaltsanalyse nach Mayring oder Kuckartz, Grounded Theory, Fallstudien — mit MAXQDA oder ATLAS.ti. Auf Wunsch erhalten Sie die vollständigen Auswertungsdateien und Transkripte."),
    ],
    "table": [
      ("Deckblatt und Sperrvermerk", "Bei Kooperation mit Unternehmen zusätzlich Sperrvermerk", "1–2 Seiten"),
      ("Abstract", "Deutsch und häufig zusätzlich Englisch", "1–2 Seiten"),
      ("Einleitung", "Relevanz, Forschungslücke, Forschungsfrage", "5–8 %"),
      ("Theoretischer Rahmen", "Systematische Aufarbeitung des Forschungsstands", "25–35 %"),
      ("Methodik", "Forschungsdesign, Stichprobe, Gütekriterien", "15 %"),
      ("Empirische Ergebnisse", "Auswertung, Tabellen, Signifikanzen", "20–25 %"),
      ("Diskussion", "Einordnung, Implikationen, Limitationen", "15 %"),
      ("Fazit und Ausblick", "Beitrag zur Forschung, weiterer Forschungsbedarf", "5 %"),
    ],
    "faq": [
      ("Übernehmen Sie auch nur einzelne Kapitel?",
       "Ja. Häufig gefragt sind der Theorieteil, das Methodenkapitel oder die statistische Auswertung. Sie bezahlen dann ausschließlich den beauftragten Umfang."),
      ("Ist eine Kooperation mit einem Unternehmen möglich?",
       "Ja. Wir arbeiten mit Sperrvermerk und behandeln überlassene Unternehmensdaten streng vertraulich. Auf Wunsch unterzeichnen wir eine zusätzliche Vertraulichkeitsvereinbarung."),
      ("Wie läuft die Betreuung während der Bearbeitung?",
       "Sie haben durchgehend Kontakt zum Autor und erhalten Zwischenstände nach vereinbarten Etappen. Änderungen an der Gliederung sind jederzeit möglich."),
      ("Kann die Arbeit auf Englisch verfasst werden?",
       "Ja, englischsprachige Arbeiten werden von muttersprachlichen oder C2-zertifizierten Autoren verfasst."),
    ],
  },
  {
    "slug": "hausarbeit-schreiben-lassen",
    "name": "Hausarbeit",
    "h1": "Professionelle Unterstützung bei Hausarbeiten",
    "title": "Professionelle Unterstützung bei Hausarbeiten — ab 26 € pro Seite | {b}",
    "desc": "Professionelle Unterstützung bei Hausarbeiten ab 26 € pro Seite: 10–20 Seiten, kurzfristig möglich, plagiatsfrei und ohne KI. Lieferung inklusive Plagiatsbericht.",
    "typ": "1.00",
    "lead": "Kurzfristige Abgabe, mehrere Hausarbeiten gleichzeitig, unklare Vorgaben — die häufigsten Gründe, warum Studierende bei Hausarbeiten Unterstützung suchen. Bei uns ab 26 € pro Seite, auf Wunsch in wenigen Tagen.",
    "umfang": "10–20 Seiten", "dauer": "3–14 Tage", "ab": "26 €",
    "sections": [
      ("Warum Hausarbeiten unterschätzt werden",
       "Eine Hausarbeit ist kurz — und genau das macht sie schwierig. Auf fünfzehn Seiten muss eine klar abgegrenzte Fragestellung entwickelt, theoretisch eingeordnet und beantwortet werden. Wer zu breit ansetzt, verliert sich; wer zu eng ansetzt, hat nichts zu schreiben. Die häufigste Kritik in der Bewertung lautet deshalb nicht „zu wenig Quellen“, sondern „Fragestellung nicht trennscharf“."
       "<br><br>Unsere Autoren beginnen deshalb immer mit der Eingrenzung des Themas und stimmen die Gliederung mit Ihnen ab, bevor der Text entsteht."),
      ("Typische Fristen",
       "Der Standard sind sieben bis vierzehn Tage. Kurzfristige Aufträge ab drei Tagen sind in den meisten Fachrichtungen möglich, dann mit einem Zuschlag von bis zu 35 %. Fragen Sie am besten direkt per WhatsApp an — wir prüfen die Machbarkeit innerhalb weniger Minuten."),
    ],
    "table": [
      ("Deckblatt", "Nach Vorgabe des Lehrstuhls", "1 Seite"),
      ("Inhaltsverzeichnis", "Maximal drei Gliederungsebenen", "1 Seite"),
      ("Einleitung", "Thema, Fragestellung, Vorgehen", "1–1,5 Seiten"),
      ("Hauptteil", "Theorie, Analyse, Argumentation", "70–80 %"),
      ("Fazit", "Antwort auf die Fragestellung", "1–1,5 Seiten"),
      ("Literaturverzeichnis", "Nach vorgegebenem Zitierstil", "1–2 Seiten"),
    ],
    "faq": [
      ("Wie schnell kann eine Hausarbeit fertig sein?",
       "In dringenden Fällen innerhalb von drei Tagen. Bei sehr kurzen Fristen empfehlen wir vorab eine kurze Rückfrage, ob ein passender Autor verfügbar ist."),
      ("Kann ich eine bestimmte Note als Ziel angeben?",
       "Sie können Ihre Erwartung angeben, und wir wählen die passende Qualitätsstufe. Eine konkrete Note kann seriös niemand garantieren, da die Bewertung beim Prüfer liegt."),
      ("Werden Vorgaben des Lehrstuhls berücksichtigt?",
       "Ja. Laden Sie den Leitfaden bei der Anfrage hoch — Zitierstil, Schriftgrad, Zeilenabstand und Seitenränder werden exakt übernommen."),
      ("Erhalte ich einen Plagiatsbericht?",
       "Ja, bei jeder Arbeit und ohne Aufpreis, zusammen mit dem Ergebnis der KI-Prüfung."),
    ],
  },
  {
    "slug": "seminararbeit-schreiben-lassen",
    "name": "Seminararbeit",
    "h1": "Unterstützung bei der Seminararbeit",
    "title": "Unterstützung bei der Seminararbeit — plagiatsfrei | {b}",
    "desc": "Unterstützung bei der Seminararbeit: 15–25 Seiten inklusive Gliederung, Literaturrecherche und Plagiatsprüfung. Ohne KI verfasst.",
    "typ": "1.05",
    "lead": "Die Seminararbeit ist die Generalprobe für die Abschlussarbeit — und wird oft genauso streng bewertet. Wir übernehmen Recherche, Struktur und Ausarbeitung.",
    "umfang": "15–25 Seiten", "dauer": "1–3 Wochen", "ab": "26 €",
    "sections": [
      ("Was in Seminararbeiten am häufigsten kritisiert wird",
       "Drei Punkte tauchen in Gutachten immer wieder auf: eine Fragestellung, die im Fazit gar nicht beantwortet wird; ein Theorieteil, der referiert statt zu argumentieren; und Quellen, die zwar zahlreich, aber nicht einschlägig sind. Alle drei Probleme entstehen früh — in der Gliederungsphase."
       "<br><br>Deshalb liefern unsere Autoren zuerst eine kommentierte Gliederung mit vorläufiger Literaturliste. Erst wenn diese steht, beginnt die Ausarbeitung."),
      ("Ablauf und Zwischenstände",
       "Nach der Auftragsbestätigung erhalten Sie innerhalb von 48 Stunden die Gliederung, anschließend den Hauptteil und zuletzt die vollständige Arbeit inklusive Verzeichnissen und Plagiatsbericht. Änderungswünsche sind in jedem Schritt kostenlos."),
    ],
    "table": [
      ("Deckblatt", "Seminartitel, Dozent, Semester", "1 Seite"),
      ("Inhaltsverzeichnis", "Gliederung mit Seitenzahlen", "1 Seite"),
      ("Einleitung", "Hinführung, Fragestellung, Aufbau", "1,5–2 Seiten"),
      ("Theoretischer Teil", "Begriffe und Forschungsstand", "40 %"),
      ("Analyse / Anwendung", "Eigene Auseinandersetzung mit dem Material", "35 %"),
      ("Fazit", "Ergebnis und kritische Einordnung", "1,5–2 Seiten"),
      ("Literaturverzeichnis", "Einschlägige Fachliteratur", "1–3 Seiten"),
    ],
    "faq": [
      ("Kann ich nur die Gliederung und Literaturliste bestellen?",
       "Ja. Viele Studierende beauftragen zunächst Gliederung plus kommentierte Literaturliste und schreiben den Text selbst."),
      ("Wie viele Quellen sind üblich?",
       "Als Richtwert gilt eine Quelle pro Seite, bei theoretisch ausgerichteten Fächern deutlich mehr. Wir richten uns nach den Vorgaben Ihres Lehrstuhls."),
      ("Bekomme ich die verwendeten Quellen als PDF?",
       "Auf Wunsch stellen wir frei zugängliche Quellen als Sammlung bereit, damit Sie im Kolloquium sprechfähig sind."),
      ("Ist eine Präsentation zur Seminararbeit möglich?",
       "Ja, Foliensätze mit Sprechernotizen bieten wir als Zusatzleistung an."),
    ],
  },
  {
    "slug": "diplomarbeit-schreiben-lassen",
    "name": "Diplomarbeit",
    "h1": "Unterstützung bei der Diplomarbeit",
    "title": "Unterstützung bei der Diplomarbeit — erfahrene Fachautoren | {b}",
    "desc": "Unterstützung bei der Diplomarbeit: 60–120 Seiten nach alter Prüfungsordnung, plagiatsfrei, ohne KI, mit kapitelweiser Lieferung.",
    "typ": "1.25",
    "lead": "Diplomstudiengänge gibt es noch — an Fachhochschulen, in Österreich und in der Schweiz. Wir kennen die Anforderungen der alten Prüfungsordnungen.",
    "umfang": "60–120 Seiten", "dauer": "6–12 Wochen", "ab": "44 €",
    "sections": [
      ("Besonderheiten der Diplomarbeit",
       "Diplomarbeiten sind meist umfangreicher als Bachelorarbeiten und deutlich praxisorientierter als Masterarbeiten. Häufig entstehen sie in Zusammenarbeit mit einem Unternehmen, was zusätzliche Anforderungen mit sich bringt: Sperrvermerk, Umgang mit vertraulichen Daten, Abstimmung zwischen Hochschule und Betrieb."
       "<br><br>Unsere Autoren haben Erfahrung mit genau dieser Konstellation und wissen, wie sich betriebliche Praxis und wissenschaftlicher Anspruch in einer Arbeit verbinden lassen."),
      ("Zusammenarbeit mit Unternehmen",
       "Wir arbeiten selbstverständlich mit Sperrvermerk und unterzeichnen auf Wunsch eine gesonderte Vertraulichkeitsvereinbarung. Überlassene Unternehmensdaten werden ausschließlich für Ihre Arbeit verwendet und nach Abschluss gelöscht."),
    ],
    "table": [
      ("Deckblatt und Sperrvermerk", "Bei Unternehmenskooperation obligatorisch", "1–2 Seiten"),
      ("Einleitung", "Ausgangslage im Unternehmen, Zielsetzung", "5–8 %"),
      ("Theoretische Grundlagen", "Modelle und Konzepte des Fachgebiets", "25–30 %"),
      ("Praxisteil", "Analyse der betrieblichen Ist-Situation", "25 %"),
      ("Konzeption / Lösung", "Handlungsempfehlungen, Umsetzungskonzept", "20 %"),
      ("Fazit", "Kritische Würdigung und Ausblick", "5 %"),
    ],
    "faq": [
      ("Arbeiten Sie auch nach österreichischen Vorgaben?",
       "Ja. Wir kennen die Anforderungen von Hochschulen in Österreich und der Schweiz und richten uns nach dem jeweiligen Leitfaden."),
      ("Können Unternehmensdaten sicher übermittelt werden?",
       "Ja, über eine verschlüsselte Verbindung. Server stehen in der EU, die Verarbeitung erfolgt DSGVO-konform."),
      ("Wie erfolgt die Lieferung bei so großem Umfang?",
       "Kapitelweise nach vereinbartem Zeitplan, damit Sie durchgehend Feedback geben können."),
      ("Ist Express möglich?",
       "Bei Diplomarbeiten empfehlen wir mindestens vier Wochen. Kürzere Fristen prüfen wir individuell."),
    ],
  },
  {
    "slug": "doktorarbeit-schreiben-lassen",
    "name": "Doktorarbeit",
    "h1": "Unterstützung bei der Doktorarbeit",
    "title": "Unterstützung bei der Doktorarbeit — promovierte Fachautoren | {b}",
    "desc": "Unterstützung bei der Dissertation: promovierte Autoren, kapitelweise Lieferung, absolute Vertraulichkeit, ohne KI verfasst.",
    "typ": "1.45",
    "lead": "Eine Dissertation entsteht über Jahre — und scheitert selten am Wissen, sondern an Zeit, Struktur und Durchhaltevermögen. Unsere promovierten Autoren begleiten einzelne Kapitel oder das gesamte Projekt.",
    "umfang": "150–300 Seiten", "dauer": "individuell", "ab": "62 €",
    "sections": [
      ("Realistische Erwartungen",
       "Eine Dissertation lässt sich nicht in wenigen Wochen erstellen — jedenfalls nicht auf einem Niveau, das einer Begutachtung standhält. Seriöse Unterstützung heißt hier: Aufarbeitung des Forschungsstands, methodische Beratung, statistische Auswertung, Strukturierung und sprachliche Überarbeitung einzelner Kapitel."
       "<br><br>Wir arbeiten deshalb bei Promotionsprojekten grundsätzlich etappenweise und stimmen jeden Abschnitt mit Ihnen ab."),
      ("Typische Teilleistungen",
       "Am häufigsten beauftragt werden: systematische Literaturübersicht (Systematic Review), Methodenkapitel, statistische Auswertung mit Interpretation, sprachliches Lektorat auf Publikationsniveau sowie die Vorbereitung von Fachartikeln für kumulative Promotionen."),
    ],
    "table": [
      ("Exposé", "Forschungsfrage, Stand der Forschung, Zeitplan", "10–20 Seiten"),
      ("Literaturübersicht", "Systematische Aufarbeitung, ggf. als Review", "40–60 Seiten"),
      ("Methodik", "Design, Stichprobe, Instrumente, Gütekriterien", "20–30 Seiten"),
      ("Ergebnisse", "Auswertung mit Tabellen und Abbildungen", "40–60 Seiten"),
      ("Diskussion", "Einordnung in den Forschungsstand", "30–40 Seiten"),
      ("Publikationen", "Bei kumulativer Promotion: Fachartikel", "variabel"),
    ],
    "faq": [
      ("Kann ich nur die statistische Auswertung beauftragen?",
       "Ja. Sie liefern den Datensatz, wir übernehmen Auswertung, Ergebnisdarstellung und Interpretation inklusive Syntax-Dateien."),
      ("Wie wird Vertraulichkeit bei Promotionsprojekten sichergestellt?",
       "Durch anonyme Kommunikation, verschlüsselte Datenübertragung und auf Wunsch eine gesonderte Vertraulichkeitsvereinbarung."),
      ("Unterstützen Sie auch bei der Publikation?",
       "Ja, bei Aufbereitung und sprachlicher Überarbeitung von Manuskripten für Fachzeitschriften."),
      ("Wie wird abgerechnet?",
       "Etappenweise nach Kapiteln. Sie zahlen jeweils erst den nächsten Abschnitt, wenn der vorherige abgenommen ist."),
    ],
  },
  {
    "slug": "lektorat",
    "name": "Lektorat",
    "h1": "Lektorat und Korrektorat für wissenschaftliche Arbeiten",
    "title": "Wissenschaftliches Lektorat ab 14 € pro Seite | {b}",
    "desc": "Lektorat und Korrektorat für Bachelor-, Master- und Doktorarbeiten: Sprache, Stil, Zitierweise, Formatierung. Schnell und diskret.",
    "typ": "0.60",
    "lead": "Ihre Arbeit steht — aber Sprache, Zitierweise oder Formatierung sind noch nicht abgabereif. Unser Lektorat bringt den Text auf wissenschaftliches Niveau, ohne Ihre Argumentation zu verändern.",
    "umfang": "beliebig", "dauer": "2–7 Tage", "ab": "14 €",
    "sections": [
      ("Korrektorat oder Lektorat?",
       "Das Korrektorat prüft Rechtschreibung, Grammatik, Zeichensetzung und einheitliche Formatierung. Das Lektorat geht weiter: Es überarbeitet Satzbau, wissenschaftlichen Stil, Übergänge zwischen Abschnitten, Konsistenz der Fachbegriffe und die formale Korrektheit der Zitation."
       "<br><br>Für Abschlussarbeiten empfehlen wir das Lektorat — die häufigsten Punktabzüge entstehen nicht durch Tippfehler, sondern durch unklare Formulierungen und uneinheitliche Quellenangaben."),
      ("Was geprüft wird",
       "Rechtschreibung und Grammatik · wissenschaftlicher Stil und Satzbau · Konsistenz der Terminologie · Zitierweise nach APA, Harvard, Chicago, MLA oder Vorgaben des Lehrstuhls · Vollständigkeit und Formatierung des Literaturverzeichnisses · Verzeichnisse, Nummerierung, Abbildungs- und Tabellenbeschriftungen · Seitenränder, Schriftgrad, Zeilenabstand."),
    ],
    "table": [
      ("Korrektorat", "Rechtschreibung, Grammatik, Zeichensetzung", "ab 11 € / Seite"),
      ("Lektorat", "Zusätzlich Stil, Struktur, Zitierweise", "ab 28 € / Seite"),
      ("Formatierung", "Verzeichnisse, Layout, Vorlagen", "ab 11 € / Seite"),
      ("Plagiatsprüfung", "Bericht einer professionellen Software", "inklusive"),
    ],
    "faq": [
      ("Wird der Inhalt meiner Arbeit verändert?",
       "Nein. Wir korrigieren Sprache und Form. Inhaltliche Vorschläge markieren wir als Kommentar, die Entscheidung bleibt bei Ihnen."),
      ("Erhalte ich die Änderungen nachvollziehbar?",
       "Ja, standardmäßig mit aktivierter Änderungsverfolgung in Word plus einer bereinigten Fassung."),
      ("Wie schnell geht ein Lektorat?",
       "Bei 60 Seiten in der Regel zwei bis drei Arbeitstage, Express innerhalb von 24 Stunden möglich."),
      ("Ist ein Lektorat an der Hochschule erlaubt?",
       "Sprachliche Überarbeitung ist an den meisten Hochschulen ausdrücklich zulässig. Prüfen Sie zur Sicherheit die Vorgaben Ihrer Prüfungsordnung."),
    ],
  },
  {
    "slug": "literaturrecherche",
    "name": "Literaturrecherche",
    "h1": "Literaturrecherche für wissenschaftliche Arbeiten",
    "title": "Literaturrecherche mit kommentierter Quellenliste | {b}",
    "desc": "Professionelle Literaturrecherche: einschlägige Fachquellen, kommentierte Liste, Zusammenfassungen und Bewertung der Relevanz.",
    "typ": "0.75",
    "lead": "Der Einstieg entscheidet über die Note. Wir liefern eine belastbare Literaturbasis mit Zusammenfassungen — damit Sie mit den richtigen Quellen starten statt mit den erstbesten.",
    "umfang": "20–80 Quellen", "dauer": "3–10 Tage", "ab": "26 €",
    "sections": [
      ("Was Sie erhalten",
       "Eine strukturierte Liste einschlägiger Quellen aus Fachdatenbanken — nicht aus der ersten Google-Seite. Zu jeder Quelle: vollständige Angabe im gewünschten Zitierstil, Kurzzusammenfassung von drei bis fünf Sätzen, Einordnung der Relevanz für Ihre Fragestellung und Hinweis, in welchem Kapitel sie sich einsetzen lässt."
       "<br><br>Auf Wunsch liefern wir zusätzlich eine thematische Gliederung der Quellen, die sich direkt als Grundlage für den Theorieteil verwenden lässt."),
      ("Genutzte Datenbanken",
       "Je nach Fach: Web of Science, Scopus, JSTOR, PubMed, PsycINFO, EconLit, SpringerLink, ScienceDirect, WISO sowie Bibliothekskataloge und Repositorien deutscher Hochschulen."),
    ],
    "table": [
      ("Quellenliste", "Vollständige Angaben im gewünschten Zitierstil", "inklusive"),
      ("Kurzzusammenfassungen", "3–5 Sätze pro Quelle", "inklusive"),
      ("Relevanzbewertung", "Einordnung zur Fragestellung", "inklusive"),
      ("Thematische Gliederung", "Vorschlag für den Theorieteil", "optional"),
      ("PDF-Sammlung", "Frei zugängliche Volltexte", "optional"),
    ],
    "faq": [
      ("Bekomme ich die Volltexte?",
       "Frei zugängliche Volltexte stellen wir bereit. Lizenzpflichtige Texte nennen wir mit Fundstelle, damit Sie sie über Ihre Hochschulbibliothek abrufen können."),
      ("Wie viele Quellen brauche ich?",
       "Faustregel: eine Quelle pro Seite, in theorielastigen Fächern mehr. Wir beraten Sie nach Vorgaben Ihres Lehrstuhls."),
      ("Ist die Recherche aktuell?",
       "Ja, wir priorisieren Veröffentlichungen der letzten fünf bis zehn Jahre und ergänzen Standardwerke des Fachgebiets."),
      ("Kann daraus später die ganze Arbeit werden?",
       "Ja, die Recherche wird bei einem Folgeauftrag angerechnet."),
    ],
  },
]

# Пункты в первом экране — свои для каждой услуги. Меняйте текст здесь.
USP = {
  "bachelorarbeit-schreiben-lassen": [
    "Themenfindung, Gliederung und Exposé", "Recherche und Quellenauswahl",
    "Plagiats- und KI-Bericht inklusive", "Formatierung nach Leitfaden Ihrer Hochschule",
    "14 Tage kostenlose Korrekturen"],
  "masterarbeit-schreiben-lassen": [
    "Empirische und theoretische Arbeiten", "Methodik, Auswertung und Statistik",
    "Plagiats- und KI-Bericht inklusive", "Lieferung in Etappen mit Teilzahlung",
    "14 Tage kostenlose Korrekturen"],
  "hausarbeit-schreiben-lassen": [
    "Auch kurzfristig ab 3 Tagen", "Recherche und Quellenauswahl",
    "Plagiats- und KI-Bericht inklusive", "Zitierweise nach Vorgabe (APA, Harvard, DIN)",
    "14 Tage kostenlose Korrekturen"],
  "seminararbeit-schreiben-lassen": [
    "Passend zum Seminarthema und Lehrstuhl", "Recherche und Quellenauswahl",
    "Plagiats- und KI-Bericht inklusive", "Auf Wunsch mit Handout und Präsentation",
    "14 Tage kostenlose Korrekturen"],
  "diplomarbeit-schreiben-lassen": [
    "Erfahrung mit älteren Prüfungsordnungen", "Methodik, Auswertung und Statistik",
    "Plagiats- und KI-Bericht inklusive", "Lieferung in Etappen mit Teilzahlung",
    "14 Tage kostenlose Korrekturen"],
  "doktorarbeit-schreiben-lassen": [
    "Autoren mit abgeschlossener Promotion", "Exposé, Forschungsdesign und Methodik",
    "Plagiats- und KI-Bericht inklusive", "Kapitelweise Lieferung über mehrere Monate",
    "Vertraulichkeit per NDA"],
  "lektorat": [
    "Sprache, Stil und Verständlichkeit", "Rechtschreibung, Grammatik, Zeichensetzung",
    "Zitierweise und Quellenverzeichnis prüfen", "Formatierung nach Leitfaden Ihrer Hochschule",
    "Ihre Argumentation bleibt unverändert"],
  "literaturrecherche": [
    "Aktuelle Fachliteratur der letzten 5–10 Jahre", "Kommentierte Quellenliste",
    "Zugang über Hochschulbibliotheken und Datenbanken", "Fertige Zitationsdatei (BibTeX, RIS)",
    "Wird beim Folgeauftrag angerechnet"],
}
USP_STANDARD = ["Recherche und Quellenauswahl", "Plagiats- und KI-Bericht inklusive",
                "Formatierung nach Leitfaden Ihrer Hochschule",
                "14 Tage kostenlose Korrekturen", "Geld-zurück-Garantie"]


def build_service(s):
    title = s["title"].format(b=CFG["brand"])
    html = head(title, s["desc"], s["slug"] + ".html")
    html += header()
    html += f"""
<div class="container breadcrumb"><a href="index.html">Startseite</a> › {s['name']}</div>

<section class="hero hero-calc hero-service" id="rechner">
  <div class="container hero-grid hero-grid-2">
    <div>
      <h1>{s['h1']}</h1>
      <p class="sub">{s['lead']}</p>
      <div class="hero-trust" style="margin-bottom:20px">
        <span><b>Umfang:</b> {s['umfang']}</span>
        <span><b>Dauer:</b> {s['dauer']}</span>
        <span><b>Preis:</b> ab {s['ab']} pro Seite</span>
      </div>
      <ul class="hero-list">
        {"".join(f"<li>{u}</li>" for u in USP.get(s["slug"], USP_STANDARD))}
      </ul>
      <div class="hero-kontakt">
        <span>Lieber direkt sprechen? Mo.–So. 9:00–18:00 Uhr</span>
        <div class="hero-kontakt-btns">
          <a class="hk-tel" href="tel:{CFG['phone_raw']}">{CFG['phone']}</a>
          <a class="hk-wa" href="https://wa.me/{CFG['whatsapp']}" target="_blank" rel="noopener">
            {wa_svg(18)}<span>WhatsApp</span></a>
        </div>
      </div>
      {badges_row()}
    </div>
    <div>
      {calc_widget(default_typ=s["typ"], hero=True)}
    </div>
  </div>
</section>
"""
    html += promises()

    # текстовые блоки
    body = ""
    for h2, text in s["sections"]:
        body += f"<h2>{h2}</h2><p>{text}</p>"
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in s["table"])
    html += f"""
<section>
  <div class="container narrow prose">
    {body}
    <div class="tablewrap">
      <table>
        <thead><tr><th>Bestandteil</th><th>Inhalt</th><th>Umfang</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <div class="inline-cta">
      <p>Preis für Ihre {s['name']} in 30 Sekunden berechnen</p>
      <a href="preise.html#kostenrechner" class="btn">Zum Preisrechner</a>
    </div>
  </div>
</section>
"""
    html += f"""
<section class="section-alt">
  <div class="container">
    <div class="center" style="margin-bottom:34px"><h2>Warum {CFG['brand']}</h2></div>
    {garantien_cards()}
  </div>
</section>
"""
    html += wa_band()
    html += steps(s["name"])
    html += plans()
    html += authors()
    html += faq(s["faq"] + FAQ_COMMON[:3], f"Häufige Fragen zur {s['name']}")
    html += order_form()
    html += footer()
    write(s["slug"] + ".html", html)


# ============================================================
# ПРОСТЫЕ СТРАНИЦЫ
# ============================================================
def simple_page(slug, title, desc, h1, inner, with_form=True):
    html = head(title, desc, slug)
    html += header()
    html += f"""
<div class="container breadcrumb"><a href="index.html">Startseite</a> › {h1}</div>
<section class="page-head"><div class="container narrow"><h1>{h1}</h1></div></section>
<section style="padding-top:20px"><div class="container narrow prose">{inner}</div></section>
"""
    if with_form:
        html += order_form()
    html += footer()
    write(slug, html)


# ============================================================
#  СТРАНИЦА ЦЕН
# ============================================================

# (название, цена от €/страница, [варианты объёма в страницах], ссылка)
PREISLISTEN = [
    ("Hausarbeit",        26, [10, 15, 20],    "hausarbeit-schreiben-lassen.html"),
    ("Seminararbeit",     26, [12, 15, 20],    "seminararbeit-schreiben-lassen.html"),
    ("Bachelorarbeit",    35, [40, 50, 60],    "bachelorarbeit-schreiben-lassen.html"),
    ("Masterarbeit",      42, [60, 80, 100],   "masterarbeit-schreiben-lassen.html"),
    ("Diplomarbeit",      44, [60, 80, 100],   "diplomarbeit-schreiben-lassen.html"),
    ("Doktorarbeit",      62, [120, 160, 200], "doktorarbeit-schreiben-lassen.html"),
    ("Lektorat",          14, [20, 40, 60],    "lektorat.html"),
    ("Literaturrecherche",26, [10, 20, 30],    "literaturrecherche.html"),
]

# Дополнительные услуги: (название, цена, единица)
ZUSATZ = [
    ("Wissenschaftliches Lektorat",        "14 €",  "pro Normseite"),
    ("Korrektorat (Rechtschreibung, Stil)","11 €",  "pro Normseite"),
    ("Formatierung nach Uni-Vorgaben",     "5 €",   "pro Normseite"),
    ("Plagiats- und KI-Prüfung",           "1,35 €","pro Normseite"),
    ("Literaturrecherche",                 "26 €",  "pro Normseite"),
    ("Exposé",                             "35 €",  "pro Normseite"),
    ("Gliederung und Forschungskonzept",   "35 €",  "pro Normseite"),
    ("Statistische Auswertung (SPSS, R)",  "44 €",  "pro Normseite"),
    ("PowerPoint-Präsentation mit Redetext","32 €", "pro Folie"),
    ("Übersetzung Deutsch ⇄ Englisch",     "25 €",  "pro Normseite"),
    ("Transkription von Interviews",       "23 €",  "pro 10 Min. Audio"),
]

INKLUSIVE = [
    "Deckblatt, Inhalts-, Abbildungs- und Literaturverzeichnis",
    "Recherche und Auswahl wissenschaftlicher Quellen",
    "Plagiatsbericht und KI-Bericht als PDF",
    "Formatierung nach dem Leitfaden Ihrer Hochschule",
    "Tabellen, Abbildungen und Anhang",
    "14 Tage kostenlose Korrekturen ohne Stückzahlbegrenzung",
    "Persönlicher Ansprechpartner während des gesamten Projekts",
    "Lieferung in Etappen bei Arbeiten ab 30 Seiten",
]

PREIS_VORTEILE = [
    ("euro",    "Transparente Preise",   "Der Preis pro Normseite steht vor der Bestellung fest — Sie sehen ihn im Rechner, bevor Sie etwas absenden."),
    ("schild",  "Keine versteckten Kosten", "Plagiatsprüfung, Formatierung und Korrekturen sind im Seitenpreis enthalten und werden nicht nachberechnet."),
    ("muenzen", "Faire Tarife",          "Vier Qualitätsstufen — Sie zahlen für die Qualifikation, die Ihre Arbeit tatsächlich braucht."),
    ("paket",   "Flexible Konditionen",  "Ab 30 Seiten Zahlung in Etappen: die nächste Rate erst, wenn Sie den vorherigen Teil geprüft haben."),
]

PREIS_GARANTIEN = [
    ("Was kostet meine Arbeit am Ende wirklich?",
     "Nach der Anfrage erhalten Sie ein verbindliches Festpreisangebot. Ab diesem Moment ändert sich der Preis nicht mehr — auch dann nicht, wenn die Arbeit aufwendiger wird als geplant."),
    ("Bleibe ich anonym?",
     "Sie arbeiten unter einem frei gewählten Nickname. Weder Ihr Klarname noch Ihre Hochschule werden benötigt, und Autoren erhalten ausschließlich die fachlichen Angaben zum Auftrag."),
    ("Wie werden meine Daten geschützt?",
     "Übertragung ausschließlich verschlüsselt, Speicherung auf Servern in der EU, Verarbeitung nach DSGVO. Details stehen in unserer Datenschutzerklärung."),
    ("Was passiert, wenn ich nicht zufrieden bin?",
     "14 Tage lang korrigieren wir kostenlos und ohne Begrenzung der Anzahl. Entspricht das Ergebnis danach immer noch nicht der Vereinbarung, erstatten wir den Betrag."),
    ("Wer schreibt meine Arbeit?",
     "Ausschließlich Autoren mit abgeschlossenem Studium im jeweiligen Fachgebiet — geprüft über Zeugnis, bezahlte Probearbeit und persönliches Gespräch. Jeder Text entsteht von Hand, ohne KI."),
]

FAQ_PREISE = [
  ("Was kostet eine Bachelorarbeit?",
   "Eine Bachelorarbeit beginnt bei 35 € pro Normseite. Bei 40 Seiten liegt der Gesamtpreis damit bei etwa 1.400–1.570 €, je nach Fachrichtung, Qualitätsstufe und Frist."),
  ("Wie setzt sich der Preis zusammen?",
   "Vier Faktoren: die Qualitätsstufe (Abschluss des Autors), die Art der Arbeit, die Fachrichtung und der Liefertermin. Der Rechner auf dieser Seite zeigt Ihnen die Kombination sofort."),
  ("Was kostet eine Masterarbeit?",
   "Eine Masterarbeit beginnt bei 42 € pro Normseite. Bei 80 Seiten ergibt das rund 3.360–3.790 € — abhängig davon, ob eine empirische Auswertung nötig ist."),
  ("Was kostet eine Hausarbeit?",
   "Eine Hausarbeit beginnt bei 26 € pro Normseite. Für die üblichen 10–15 Seiten liegt der Preis bei etwa 260–440 €."),
  ("Was kostet eine Doktorarbeit?",
   "Eine Dissertation beginnt bei 62 € pro Normseite und wird immer kapitelweise kalkuliert und geliefert. Sie zahlen jeweils nur die nächste Etappe."),
  ("Warum ist ein Eilauftrag teurer?",
   "Kurze Fristen bedeuten, dass ein Autor andere Projekte zurückstellen und parallel arbeiten muss. Der Zuschlag liegt je nach Restzeit zwischen 10 % und 35 %."),
  ("Gibt es Rabatte?",
   "Ja: 7 % bei Angabe Ihrer Telefonnummer sowie Aktionscodes, die Sie im Rechner eingeben können. Rabatte lassen sich kombinieren."),
  ("Kann ich in Raten zahlen?",
   "Ab 30 Seiten teilen wir die Zahlung in Etappen auf, die an Teillieferungen gekoppelt sind. Die nächste Rate wird erst fällig, wenn Sie den vorherigen Teil erhalten und geprüft haben."),
]


def preis_vorteile():
    cells = "".join(
        f'<div class="pv-karte"><span class="pv-ico">{svg(i, 24)}</span>'
        f'<b>{t}</b><small>{d}</small></div>' for i, t, d in PREIS_VORTEILE)
    return f"""
<section>
  <div class="container">
    <div class="pv-grid">{cells}</div>
  </div>
</section>
"""


def _spanne(ab, seiten):
    """Диапазон цены: базовая ставка и +12 % на сложность, округление до 10 €."""
    lo = int(round(ab * seiten / 10.0)) * 10
    hi = int(round(ab * seiten * 1.12 / 10.0)) * 10
    return f"{lo:,}".replace(",", ".") + " – " + f"{hi:,}".replace(",", ".") + " €"


def preis_listen():
    karten = ""
    for name, ab, seiten, link in PREISLISTEN:
        zeilen = "".join(
            f"<tr><td>{s} Seiten</td><td>{_spanne(ab, s)}</td></tr>" for s in seiten)
        karten += f"""
      <div class="pl-karte">
        <div class="pl-kopf">
          <h3>{name}</h3>
          <span class="pl-ab">ab {ab} €<i>/ Seite</i></span>
        </div>
        <table class="pl-tab"><tbody>{zeilen}</tbody></table>
        <a href="{link}" class="pl-link">Zur Leistung <i>›</i></a>
      </div>"""
    return f"""
<section class="section-alt">
  <div class="container">
    <div class="center" style="margin-bottom:38px">
      <h2>Preisliste nach Art der Arbeit</h2>
      <p class="lead">Richtwerte für gängige Seitenzahlen, inklusive Recherche, Plagiatsprüfung und Formatierung.
      Der genaue Preis hängt von Fachrichtung, Qualitätsstufe und Frist ab.</p>
    </div>
    <div class="pl-grid">{karten}
    </div>
    <p class="pl-hinweis">Eine Normseite entspricht rund 250 Wörtern. Komplexe Themen bis&nbsp;+10&nbsp;%,
    Eilaufträge je nach Restzeit bis&nbsp;+35&nbsp;%. Alle Angaben sind Richtwerte — verbindlich ist das Angebot nach Ihrer Anfrage.</p>
  </div>
</section>
"""


def inklusive_block():
    li = "".join(f"<li>{x}</li>" for x in INKLUSIVE)
    zeilen = "".join(
        f'<tr><td>{n}</td><td class="zs-preis">ab {p}</td><td class="zs-einheit">{e}</td></tr>'
        for n, p, e in ZUSATZ)
    return f"""
<section>
  <div class="container ink-grid">
    <div class="ink-box">
      <h2 class="h2-sans">Im Seitenpreis enthalten</h2>
      <p class="lead">Diese Leistungen werden nicht extra berechnet — sie gehören bei jedem Auftrag dazu.</p>
      <ul class="check-liste">{li}</ul>
    </div>
    <div class="ink-box">
      <h2 class="h2-sans">Zusatzleistungen</h2>
      <p class="lead">Einzeln buchbar, auch ohne Hauptauftrag.</p>
      <div class="tablewrap">
        <table class="zusatz-tab">
          <thead><tr><th>Leistung</th><th>Preis</th><th>Einheit</th></tr></thead>
          <tbody>{zeilen}</tbody>
        </table>
      </div>
    </div>
  </div>
</section>
"""


def preis_garantien():
    cells = "".join(
        f'<div class="pg-karte"><b>{f}</b><p>{a}</p></div>' for f, a in PREIS_GARANTIEN)
    return f"""
<section class="section-alt">
  <div class="container">
    <div class="center" style="margin-bottom:36px">
      <h2>Was der Preis Ihnen garantiert</h2>
    </div>
    <div class="pg-grid">{cells}</div>
  </div>
</section>
"""


# ============================================================
#  СТРАНИЦА «О НАС»
# ============================================================

WERTE = [
    ("schild",  "Qualität",       "Jede Arbeit entsteht von Hand, von einem Autor mit abgeschlossenem Studium im passenden Fach. Keine KI-Texte, keine wiederverwendeten Passagen."),
    ("schloss", "Vertraulichkeit","Sie arbeiten unter einem Nickname. Auch der Autor erfährt weder Ihren Namen noch Ihre Hochschule."),
    ("euro",    "Transparenz",    "Der Preis steht vor der Bestellung fest. Was im Seitenpreis enthalten ist, steht offen auf der Preisseite — nichts wird nachberechnet."),
    ("uhr",     "Verlässlichkeit","Termine werden vor der Zusage geprüft, nicht danach. Ab 30 Seiten liefern wir in Etappen, damit Sie den Fortschritt sehen."),
]

LEISTUNGSFELDER = [
    ("stift", "Akademische Schreibunterstützung",
     "Mustertexte für Haus-, Seminar-, Bachelor-, Master-, Diplom- und Doktorarbeiten — von der Gliederung bis zum fertigen Manuskript.",
     "bachelorarbeit-schreiben-lassen.html"),
    ("lupe",  "Lektorat und Korrektorat",
     "Sprache, Stil, Zitierweise und Formatierung Ihrer eigenen Arbeit — inhaltlich bleibt Ihre Argumentation unangetastet.",
     "lektorat.html"),
    ("kappe", "Recherche und Auswertung",
     "Literaturrecherche mit kommentierter Quellenliste sowie statistische Auswertung mit SPSS, R oder MAXQDA.",
     "literaturrecherche.html"),
]

INKL_AUFTRAG = [
    "Arbeit unter Nickname — vollständige Anonymität",
    "Keine KI-generierten Texte",
    "Plagiats- und KI-Bericht als PDF",
    "Formatierung nach dem Leitfaden Ihrer Hochschule",
    "Persönlicher Ansprechpartner statt wechselnder Support",
    "14 Tage kostenlose Korrekturen",
    "Server in der EU, Verarbeitung nach DSGVO",
    "Geld-zurück-Garantie bei Abweichung von der Vereinbarung",
]

PREIS_KLARHEIT = [
    "Keine versteckten Gebühren und keine Nachberechnung",
    "Festpreis vor Beginn der Arbeit",
    "Zahlung in Etappen ab 30 Seiten",
    "Korrekturen innerhalb der Frist sind kostenlos",
    "Beratung und Kalkulation sind unverbindlich",
]


def werte_block():
    cells = "".join(
        f'<div class="wert-karte"><span class="wert-ico">{svg(i, 24)}</span>'
        f'<h3>{t}</h3><p>{d}</p></div>' for i, t, d in WERTE)
    return f"""
<section class="section-alt">
  <div class="container">
    <div class="center" style="margin-bottom:38px">
      <h2>Wofür wir stehen</h2>
      <p class="lead">Vier Grundsätze, an denen sich jeder Auftrag messen lassen muss.</p>
    </div>
    <div class="werte-grid">{cells}</div>
  </div>
</section>
"""


def felder_block():
    cells = "".join(
        f'<a class="feld-karte" href="{l}"><span class="feld-ico">{svg(i, 24)}</span>'
        f'<h3>{t}</h3><p>{d}</p><span class="feld-mehr">Mehr erfahren ›</span></a>'
        for i, t, d, l in LEISTUNGSFELDER)
    return f"""
<section>
  <div class="container">
    <div class="center" style="margin-bottom:36px">
      <h2>Womit wir Sie unterstützen</h2>
      <p class="lead">Drei Bereiche — je nachdem, an welcher Stelle Ihrer Arbeit es gerade klemmt.</p>
    </div>
    <div class="felder-grid">{cells}</div>
  </div>
</section>
"""


def inkl_block():
    li = "".join(f"<li>{x}</li>" for x in INKL_AUFTRAG)
    pk = "".join(f"<li>{x}</li>" for x in PREIS_KLARHEIT)
    return f"""
<section class="section-alt">
  <div class="container ink-grid">
    <div class="ink-box">
      <h2 class="h2-sans">In jedem Auftrag enthalten</h2>
      <p class="lead">Unabhängig von Art, Umfang und Qualitätsstufe.</p>
      <ul class="check-liste">{li}</ul>
    </div>
    <div class="ink-box">
      <h2 class="h2-sans">Klarheit beim Preis</h2>
      <p class="lead">Was wir Ihnen zusichern, bevor Sie etwas bezahlen.</p>
      <ul class="check-liste">{pk}</ul>
      <a href="preise.html" class="btn" style="margin-top:22px">Zur Preisübersicht</a>
    </div>
  </div>
</section>
"""


def kontakt_block():
    return f"""
<section>
  <div class="container">
    <div class="center" style="margin-bottom:34px">
      <h2>So erreichen Sie uns</h2>
      <p class="lead">Mo.–So. von 9:00 bis 18:00 Uhr — auch am Wochenende.</p>
    </div>
    <div class="kontakt-grid">
      <div class="kontakt-karte">
        <span class="kontakt-ico">{svg("uhr", 22)}</span>
        <b>Erreichbarkeit</b>
        <p>Mo.–So. 9:00–18:00 Uhr<br>Antwort in der Regel innerhalb einer Stunde</p>
      </div>
      <div class="kontakt-karte">
        <span class="kontakt-ico">{svg("chat", 22)}</span>
        <b>Telefon und E-Mail</b>
        <p><a href="tel:{CFG['phone_raw']}">{CFG['phone']}</a><br>
        <a href="mailto:{CFG['email']}">{CFG['email']}</a></p>
      </div>
      <div class="kontakt-karte">
        <span class="kontakt-ico">{svg("blitz", 22)}</span>
        <b>WhatsApp</b>
        <p>Schnellster Weg für Rückfragen<br>
        <a href="https://wa.me/{CFG['whatsapp']}" target="_blank" rel="noopener">{CFG['whatsapp_display']}</a></p>
      </div>
    </div>
  </div>
</section>
"""


def build_pages():
    # ---- Preise ----
    html = head(f"Preise für akademische Unterstützung — transparent ab {CFG['ab_preis']} € pro Seite | {CFG['brand']}",
                "Preise für akademische Unterstützung: Preisrechner, vier Qualitätsstufen, Preisliste nach Art der Arbeit, "
                "Zusatzleistungen und Zahlung in Raten. Festpreis nach der Anfrage.",
                "preise.html")
    html += header()
    html += """
<div class="container breadcrumb"><a href="index.html">Startseite</a> › Preise</div>
<section class="page-head"><div class="container narrow"><h1>Preise für akademische Unterstützung</h1>
<p class="lead">Alle Preise verstehen sich pro Normseite mit rund 250 Wörtern. Nach Ihrer Anfrage erhalten Sie
ein verbindliches Festpreisangebot — ab dann ändert sich der Preis nicht mehr.</p></div></section>
"""
    html += preis_vorteile()
    html += kostenrechner()
    html += plans()
    html += preis_listen()
    html += inklusive_block()
    html += zahlung()
    html += wa_band("Unsicher, welche Stufe Sie brauchen?",
                    "Schreiben Sie uns kurz Thema und Frist — wir rechnen es unverbindlich durch.")
    html += preis_garantien()
    html += faq(FAQ_PREISE, "Häufige Fragen zu den Preisen")
    html += order_form()
    html += footer()
    write("preise.html", html)

    # ---- Über uns ----
    html = head(f"Über uns — {CFG['brand']}",
                "Wer hinter dem akademischen Schreib- & Recherche-Service steht: Grundsätze, Leistungen, Auswahl der Autoren, "
                "Preisklarheit und Kontakt.",
                "ueber-uns.html")
    html += header()
    html += f"""
<div class="container breadcrumb"><a href="index.html">Startseite</a> › Über uns</div>
<section class="page-head"><div class="container narrow"><h1>Akademische Unterstützung mit klaren Regeln</h1>
<p class="lead">{CFG['brand']} begleitet Studierende im deutschsprachigen Raum bei wissenschaftlichen Arbeiten —
mit Mustertexten, Recherche, Auswertung und Lektorat. Anonym, ohne KI und zu einem Preis, der vorher feststeht.</p></div></section>
"""
    html += promises()
    html += werte_block()
    html += felder_block()
    html += inkl_block()
    html += auswahl()
    html += authors()
    html += wa_band("Noch Fragen zu unserer Arbeitsweise?",
                    "Schreiben Sie uns — unverbindlich und ohne Registrierung.")
    html += kontakt_block()
    html += f"""
<section class="section-alt">
  <div class="container narrow prose">
    <h2>Rechtlicher Rahmen</h2>
    <p>Die von uns erstellten Texte dienen ausschließlich wissenschaftlichen Forschungs- und Studienzwecken
    sowie als Vorlage und Orientierung für die eigene Arbeit. Sie sind nicht dazu bestimmt, unverändert als
    eigene Prüfungsleistung eingereicht zu werden. Wir unterstützen keine Form von Täuschung im
    Prüfungsverfahren. Die Verantwortung für die Verwendung der gelieferten Texte liegt beim Auftraggeber.</p>
  </div>
</section>
"""
    html += order_form()
    html += footer()
    write("ueber-uns.html", html)

    # ---- Erfahrungen ----
    simple_page("erfahrungen.html",
        f"Erfahrungen und Bewertungen | {CFG['brand']}",
        "Kundenbewertungen zu unserer akademischen Schreibunterstützung.",
        "Erfahrungen unserer Kunden",
        """
<p class="lead">ЗАМЕНИТЬ настоящими отзывами. Пока их нет — оставьте страницу с приглашением оставить отзыв или удалите её из меню. Выдуманные отзывы в Германии подпадают под §5 UWG.</p>
<h2>Format für echte Bewertungen</h2>
<div class="tablewrap"><table>
<thead><tr><th>Element</th><th>Beispiel</th></tr></thead>
<tbody>
<tr><td>Bewertung</td><td>★★★★★</td></tr>
<tr><td>Text</td><td>Konkret: was war die Aufgabe, was hat geholfen</td></tr>
<tr><td>Name, Alter</td><td>Anna, 27</td></tr>
<tr><td>Art der Arbeit</td><td>Masterarbeit, Psychologie</td></tr>
<tr><td>Datum</td><td>TT.MM.JJJJ</td></tr>
</tbody></table></div>
<h2>Unabhängige Plattformen</h2>
<p>Legen Sie zusätzlich Profile bei ProvenExpert, Trustpilot oder Kundennote an und verlinken Sie diese hier. Bewertungen auf Plattformen, die Sie nicht kontrollieren, wirken deutlich glaubwürdiger als Zitate auf der eigenen Website.</p>
""")

    # ---- Kontakt ----
    simple_page("kontakt.html",
        f"Kontakt | {CFG['brand']}",
        "Kontaktieren Sie uns per Telefon, E-Mail oder WhatsApp — Antwort in der Regel innerhalb von 30 Minuten.",
        "Kontakt",
        f"""
<p class="lead">Wir antworten in der Regel innerhalb von 30 Minuten — auch am Wochenende.</p>
<ul>
  <li><strong>Telefon:</strong> <a href="tel:{CFG['phone_raw']}">{CFG['phone']}</a></li>
  <li><strong>E-Mail:</strong> <a href="mailto:{CFG['email']}">{CFG['email']}</a></li>
  <li><strong>WhatsApp:</strong> <a href="https://wa.me/{CFG['whatsapp']}">Chat starten</a></li>
</ul>
<h2>Erreichbarkeit</h2>
<p>Montag bis Freitag 9–20 Uhr, Samstag und Sonntag 10–18 Uhr (MEZ).</p>
""")

    # ---- Юридические страницы (каркас) ----
    legal = {
      "impressum.html": ("Impressum", f"""
<div style="background:#FFF7E6;border:1px solid #F0D9A8;border-radius:12px;padding:18px;margin-bottom:26px">
<strong>ЗАМЕНИТЬ данные в квадратных скобках.</strong> Impressum по §5 DDG обязателен для каждого
коммерческого сайта в Германии. Отсутствие или ошибка — прямой повод для Abmahnung с расходами
от 500 €. Заполните и покажите юристу.
</div>

<h2>Angaben gemäß § 5 DDG</h2>
<p>[Firmenname / Inhaber]<br>
[Straße und Hausnummer]<br>
[PLZ und Ort]<br>
Deutschland</p>

<h2>Vertreten durch</h2>
<p>[Vor- und Nachname der vertretungsberechtigten Person]</p>

<h2>Kontakt</h2>
<ul>
  <li>Telefon: <a href="tel:{CFG['phone_raw']}">{CFG['phone']}</a></li>
  <li>E-Mail: <a href="mailto:{CFG['email']}">{CFG['email']}</a></li>
  <li>Erreichbarkeit: Mo.–So. 9:00–18:00 Uhr</li>
</ul>

<h2>Registereintrag</h2>
<p>Eintragung im Handelsregister<br>
Registergericht: [Amtsgericht ...]<br>
Registernummer: [HRB ...]</p>
<p><em>Hinweis: Bei Einzelunternehmen ohne Handelsregistereintrag entfällt dieser Abschnitt ersatzlos.</em></p>

<h2>Umsatzsteuer-Identifikationsnummer</h2>
<p>Umsatzsteuer-Identifikationsnummer gemäß § 27 a Umsatzsteuergesetz:<br>[DE ...]</p>
<p><em>Hinweis: Kleinunternehmer nach § 19 UStG geben stattdessen die Steuernummer an oder lassen
den Abschnitt weg und ergänzen den Kleinunternehmerhinweis auf den Rechnungen.</em></p>

<h2>Redaktionell verantwortlich gemäß § 18 Abs. 2 MStV</h2>
<p>[Vor- und Nachname]<br>[Straße und Hausnummer]<br>[PLZ und Ort]</p>

<h2>Verbraucherstreitbeilegung</h2>
<p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer
Verbraucherschlichtungsstelle teilzunehmen (§ 36 VSBG).</p>

<h2>Haftung für Inhalte</h2>
<p>Als Diensteanbieter sind wir gemäß § 7 Abs. 1 DDG für eigene Inhalte auf diesen Seiten nach den
allgemeinen Gesetzen verantwortlich. Nach §§ 8 bis 10 DDG sind wir als Diensteanbieter jedoch nicht
verpflichtet, übermittelte oder gespeicherte fremde Informationen zu überwachen oder nach Umständen zu
forschen, die auf eine rechtswidrige Tätigkeit hinweisen. Verpflichtungen zur Entfernung oder Sperrung
der Nutzung von Informationen nach den allgemeinen Gesetzen bleiben hiervon unberührt. Eine
diesbezügliche Haftung ist jedoch erst ab dem Zeitpunkt der Kenntnis einer konkreten Rechtsverletzung
möglich. Bei Bekanntwerden entsprechender Rechtsverletzungen entfernen wir diese Inhalte umgehend.</p>

<h2>Haftung für Links</h2>
<p>Unser Angebot enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben.
Deshalb können wir für diese fremden Inhalte auch keine Gewähr übernehmen. Für die Inhalte der verlinkten
Seiten ist stets der jeweilige Anbieter oder Betreiber der Seiten verantwortlich. Die verlinkten Seiten
wurden zum Zeitpunkt der Verlinkung auf mögliche Rechtsverstöße überprüft; rechtswidrige Inhalte waren
zum Zeitpunkt der Verlinkung nicht erkennbar. Bei Bekanntwerden von Rechtsverletzungen entfernen wir
derartige Links umgehend.</p>

<h2>Urheberrecht</h2>
<p>Die durch die Seitenbetreiber erstellten Inhalte und Werke auf diesen Seiten unterliegen dem deutschen
Urheberrecht. Die Vervielfältigung, Bearbeitung, Verbreitung und jede Art der Verwertung außerhalb der
Grenzen des Urheberrechtes bedürfen der schriftlichen Zustimmung des jeweiligen Autors bzw. Erstellers.
Downloads und Kopien dieser Seite sind nur für den privaten, nicht kommerziellen Gebrauch gestattet.</p>
"""),
      "datenschutz.html": ("Datenschutzerklärung", f"""
<div style="background:#FFF7E6;border:1px solid #F0D9A8;border-radius:12px;padding:18px;margin-bottom:26px">
<strong>ЗАМЕНИТЬ данные в квадратных скобках.</strong> Текст должен соответствовать вашим реальным
процессам: у какого хостера сайт, через какой сервис уходит форма, какая аналитика стоит, кто
принимает платежи. С каждым из них нужен договор AVV (Art. 28 DSGVO). Проверить у юриста.
</div>

<h2>1. Verantwortlicher</h2>
<p>Verantwortlicher im Sinne der Datenschutz-Grundverordnung (DSGVO) ist:</p>
<p>[Firmenname / Inhaber]<br>[Straße und Hausnummer]<br>[PLZ und Ort]<br>
E-Mail: <a href="mailto:{CFG['email']}">{CFG['email']}</a><br>
Telefon: <a href="tel:{CFG['phone_raw']}">{CFG['phone']}</a></p>
<p><em>[Falls benannt:] Datenschutzbeauftragter: [Name, Kontakt]</em></p>

<h2>2. Grundsätze</h2>
<p>Wir verarbeiten personenbezogene Daten ausschließlich im Rahmen der gesetzlichen Bestimmungen,
insbesondere der DSGVO und des BDSG. Die Nutzung unserer Website ist grundsätzlich ohne Angabe
personenbezogener Daten möglich. Personenbezogene Daten werden nur erhoben, soweit dies für die
Bearbeitung Ihrer Anfrage oder die Durchführung des Vertrages erforderlich ist.</p>

<h2>3. Hosting und Server-Logfiles</h2>
<p>Diese Website wird gehostet bei [Hosting-Anbieter, Anschrift]. Der Anbieter verarbeitet Daten in
unserem Auftrag auf Grundlage eines Vertrages zur Auftragsverarbeitung nach Art. 28 DSGVO. Die Server
befinden sich in [Land / EU].</p>
<p>Bei jedem Aufruf einer Seite werden automatisch Informationen in sogenannten Server-Logfiles
gespeichert: Browsertyp und -version, verwendetes Betriebssystem, Referrer-URL, Hostname des zugreifenden
Rechners, Uhrzeit der Serveranfrage und IP-Adresse. Diese Daten werden nicht mit anderen Datenquellen
zusammengeführt. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO — unser berechtigtes Interesse an einer
technisch fehlerfreien Darstellung und der Sicherheit unserer Systeme. Die Logfiles werden nach
[7 / 30] Tagen gelöscht.</p>

<h2>4. SSL-/TLS-Verschlüsselung</h2>
<p>Diese Seite nutzt aus Sicherheitsgründen eine SSL- bzw. TLS-Verschlüsselung. Eine verschlüsselte
Verbindung erkennen Sie daran, dass die Adresszeile des Browsers von „http://" auf „https://" wechselt.
Bei aktiver Verschlüsselung können die Daten, die Sie an uns übermitteln, nicht von Dritten mitgelesen
werden.</p>

<h2>5. Anfrageformular und Preisrechner</h2>
<p>Wenn Sie uns über das Formular eine Anfrage senden, verarbeiten wir folgende Angaben: gewählte
Leistung, Fachrichtung, Qualitätsstufe, Seitenzahl, Liefertermin, Thema der Arbeit, Nickname,
E-Mail-Adresse, freiwillig angegebene Telefonnummer sowie optional hochgeladene Dateien.</p>
<p>Die Angabe eines Klarnamens ist nicht erforderlich — Sie können ein Pseudonym verwenden.
Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (vorvertragliche Maßnahmen und Vertragserfüllung),
bei freiwilligen Angaben zusätzlich Art. 6 Abs. 1 lit. a DSGVO (Einwilligung). Eine erteilte
Einwilligung können Sie jederzeit mit Wirkung für die Zukunft widerrufen.</p>
<p>Der Preisrechner arbeitet vollständig im Browser. Die Berechnung erfolgt lokal auf Ihrem Gerät;
es werden dabei keine Daten an uns übertragen, solange Sie das Formular nicht absenden.</p>
<p>Das Formular wird technisch abgewickelt über [Formulardienst, Anbieter, Anschrift]. Mit dem Anbieter
besteht ein Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO.</p>

<h2>6. Hochgeladene Dateien</h2>
<p>Von Ihnen hochgeladene Dokumente verwenden wir ausschließlich zur Bearbeitung Ihres Auftrags. Sie
werden nur an den mit Ihrem Projekt betrauten Autor weitergegeben und nach Abschluss des Auftrags
sowie Ablauf der Korrekturfrist nach [Frist, z. B. 90 Tagen] gelöscht, sofern keine gesetzlichen
Aufbewahrungspflichten entgegenstehen.</p>

<h2>7. Kontaktaufnahme per E-Mail, Telefon und WhatsApp</h2>
<p>Wenn Sie uns per E-Mail oder Telefon kontaktieren, werden Ihre Angaben zur Bearbeitung des Anliegens
und für den Fall von Anschlussfragen gespeichert. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b bzw. lit. f
DSGVO.</p>
<p>Auf unserer Website finden Sie Links zu WhatsApp. Erst wenn Sie einen solchen Link aktiv anklicken,
werden Daten an WhatsApp Ireland Limited übermittelt. Bitte beachten Sie, dass für die Nutzung von
WhatsApp die Datenschutzbestimmungen des Anbieters gelten und eine Übermittlung von Daten in Drittländer
stattfinden kann. Wenn Sie das vermeiden möchten, nutzen Sie bitte E-Mail oder Telefon.</p>

<h2>8. Videoinhalte (YouTube)</h2>
<p>Auf einzelnen Seiten binden wir Videos ein. Das Video wird <strong>nicht automatisch geladen</strong>:
Zunächst sehen Sie nur ein Vorschaubild von unserem eigenen Server. Erst wenn Sie auf den Play-Button
klicken, wird eine Verbindung zu YouTube (Google Ireland Limited) hergestellt und Ihre IP-Adresse an
Google übermittelt. Wir nutzen den erweiterten Datenschutzmodus (youtube-nocookie.com).
Rechtsgrundlage für das Laden nach Ihrem Klick ist Art. 6 Abs. 1 lit. a DSGVO.</p>

<h2>9. Cookies</h2>
<p>Diese Website setzt derzeit ausschließlich technisch notwendige Speichermechanismen ein, die für den
Betrieb erforderlich sind (z. B. das einmalige Anzeigen von Hinweisfenstern während Ihres Besuchs).
Eine Einwilligung ist hierfür nach § 25 Abs. 2 TDDDG nicht erforderlich.</p>
<p><em>[Falls Sie später Analyse- oder Marketing-Tools einsetzen: Diese dürfen erst nach aktiver
Einwilligung über ein Cookie-Banner geladen werden. Der entsprechende Abschnitt ist dann hier zu
ergänzen.]</em></p>

<h2>10. Zahlungsdienstleister</h2>
<p>Zur Abwicklung von Zahlungen setzen wir [Zahlungsdienstleister, z. B. Stripe, PayPal, Klarna] ein.
Bei Auswahl einer Zahlungsart werden die für die Abwicklung erforderlichen Daten an den jeweiligen
Anbieter übermittelt. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO. Es gelten ergänzend die
Datenschutzbestimmungen der Anbieter.</p>

<h2>11. Empfänger und Auftragsverarbeiter</h2>
<p>Personenbezogene Daten geben wir nur weiter an: den mit Ihrem Projekt betrauten Autor (ausschließlich
fachliche Angaben, kein Klarname), den Hosting-Anbieter, den Formulardienst, den Zahlungsdienstleister
sowie bei gesetzlicher Verpflichtung an Behörden. Mit allen Dienstleistern bestehen Verträge zur
Auftragsverarbeitung nach Art. 28 DSGVO.</p>

<h2>12. Übermittlung in Drittländer</h2>
<p>Eine Übermittlung in Länder außerhalb der EU bzw. des EWR findet nur statt, soweit dies zur
Vertragserfüllung erforderlich ist oder Sie eingewilligt haben. In diesen Fällen stützen wir die
Übermittlung auf die Standardvertragsklauseln der EU-Kommission (Art. 46 Abs. 2 lit. c DSGVO) oder
einen Angemessenheitsbeschluss.</p>

<h2>13. Speicherdauer</h2>
<p>Wir speichern personenbezogene Daten nur so lange, wie es für die genannten Zwecke erforderlich ist.
Danach werden sie gelöscht, es sei denn, handels- oder steuerrechtliche Aufbewahrungsfristen
(in der Regel 6 bzw. 10 Jahre nach §§ 257 HGB, 147 AO) stehen dem entgegen.</p>

<h2>14. Ihre Rechte</h2>
<p>Sie haben jederzeit das Recht auf:</p>
<ul>
  <li>Auskunft über die zu Ihrer Person gespeicherten Daten (Art. 15 DSGVO)</li>
  <li>Berichtigung unrichtiger Daten (Art. 16 DSGVO)</li>
  <li>Löschung Ihrer Daten (Art. 17 DSGVO)</li>
  <li>Einschränkung der Verarbeitung (Art. 18 DSGVO)</li>
  <li>Datenübertragbarkeit (Art. 20 DSGVO)</li>
  <li>Widerspruch gegen die Verarbeitung (Art. 21 DSGVO)</li>
  <li>Widerruf einer erteilten Einwilligung mit Wirkung für die Zukunft (Art. 7 Abs. 3 DSGVO)</li>
</ul>
<p>Wenden Sie sich hierfür formlos an <a href="mailto:{CFG['email']}">{CFG['email']}</a>.</p>

<h2>15. Beschwerderecht bei der Aufsichtsbehörde</h2>
<p>Sie haben das Recht, sich bei einer Datenschutz-Aufsichtsbehörde über die Verarbeitung Ihrer
personenbezogenen Daten zu beschweren. Zuständig ist die Aufsichtsbehörde des Bundeslandes, in dem
wir unseren Sitz haben: [zuständige Landesdatenschutzbehörde, Anschrift, Website].</p>

<h2>16. Änderungen dieser Datenschutzerklärung</h2>
<p>Wir passen diese Datenschutzerklärung an, sobald Änderungen unserer Leistungen oder der Rechtslage
dies erfordern. Es gilt jeweils die auf dieser Seite veröffentlichte Fassung.</p>
<p><em>Stand: [Monat Jahr]</em></p>
"""),
      "agb.html": ("Allgemeine Geschäftsbedingungen", """
<div style="background:#FFF7E6;border:1px solid #F0D9A8;border-radius:12px;padding:18px;margin-bottom:24px">
<strong>ЗАМЕНИТЬ.</strong> AGB в этой нише — самый чувствительный документ: именно здесь фиксируется,
что вы продаёте образцы, а не готовые к сдаче работы. Составляется юристом.
</div>
<h2>§ 1 Geltungsbereich</h2><p>[...]</p>
<h2>§ 2 Vertragsgegenstand</h2>
<p>Gegenstand des Vertrages ist die Erstellung wissenschaftlicher Mustertexte, die ausschließlich Forschungs- und Studienzwecken dienen. Eine Einreichung als eigene Prüfungsleistung ist nicht Vertragsgegenstand und nicht gestattet.</p>
<h2>§ 3 Zustandekommen des Vertrages</h2><p>[...]</p>
<h2>§ 4 Preise und Zahlungsbedingungen</h2><p>[...]</p>
<h2>§ 5 Korrekturen und Nacherfüllung</h2><p>[...]</p>
<h2>§ 6 Nutzungsrechte</h2><p>[...]</p>
<h2>§ 7 Haftung</h2><p>[...]</p>
"""),
      "widerruf.html": ("Widerrufsbelehrung", """
<div style="background:#FFF7E6;border:1px solid #F0D9A8;border-radius:12px;padding:18px;margin-bottom:24px">
<strong>ЗАМЕНИТЬ.</strong> Используйте официальный образец Muster-Widerrufsbelehrung и адаптируйте
под свой случай с юристом — особенно пункт о досрочном начале оказания услуги.
</div>
<h2>Widerrufsrecht</h2>
<p>Verbraucher haben das Recht, binnen vierzehn Tagen ohne Angabe von Gründen diesen Vertrag zu widerrufen.</p>
<h2>Folgen des Widerrufs</h2><p>[...]</p>
<h2>Erlöschen des Widerrufsrechts</h2>
<p>[Regelung für vorzeitigen Beginn der Dienstleistung nach ausdrücklicher Zustimmung]</p>
<h2>Muster-Widerrufsformular</h2><p>[...]</p>
"""),
    }
    for slug, (h1, inner) in legal.items():
        simple_page(slug, f"{h1} | {CFG['brand']}", h1, h1, inner, with_form=False)


# ============================================================
# БЛОГ
# ============================================================
POSTS = [
  {
    "slug": "gliederung-bachelorarbeit",
    "title": "Gliederung der Bachelorarbeit: Aufbau, Beispiele und typische Fehler",
    "desc": "Wie eine gute Gliederung für die Bachelorarbeit aussieht — mit Beispielstruktur, Seitenverteilung und den häufigsten Fehlern.",
    "date": "2026-08-01",
    "lead": "Die Gliederung entscheidet, ob eine Bachelorarbeit funktioniert. Wer sie sauber aufbaut, schreibt schneller — und bekommt in der Regel die bessere Note.",
    "body": """
<h2>Warum die Gliederung wichtiger ist als der erste Satz</h2>
<p>Betreuerinnen und Betreuer erkennen an der Gliederung innerhalb von zwei Minuten, ob eine Arbeit trägt. Sichtbar wird: Ist die Fragestellung eingegrenzt? Steht Theorie im Verhältnis zur Empirie? Führt der Aufbau tatsächlich zu einer Antwort?</p>
<h2>Beispielstruktur einer empirischen Bachelorarbeit</h2>
<div class="tablewrap"><table>
<thead><tr><th>Kapitel</th><th>Inhalt</th><th>Anteil</th></tr></thead>
<tbody>
<tr><td>1. Einleitung</td><td>Relevanz, Forschungsfrage, Aufbau</td><td>7 %</td></tr>
<tr><td>2. Theoretischer Rahmen</td><td>Begriffe, Modelle, Forschungsstand</td><td>35 %</td></tr>
<tr><td>3. Methodik</td><td>Design, Stichprobe, Erhebung, Auswertung</td><td>13 %</td></tr>
<tr><td>4. Ergebnisse</td><td>Darstellung ohne Interpretation</td><td>22 %</td></tr>
<tr><td>5. Diskussion</td><td>Interpretation, Limitationen</td><td>15 %</td></tr>
<tr><td>6. Fazit</td><td>Antwort auf die Forschungsfrage, Ausblick</td><td>8 %</td></tr>
</tbody></table></div>
<h2>Die fünf häufigsten Fehler</h2>
<ol>
<li><strong>Zu viele Ebenen.</strong> Drei Gliederungsebenen reichen fast immer. Punkt 2.3.4.1 signalisiert, dass die Struktur nicht durchdacht ist.</li>
<li><strong>Einzelne Unterpunkte.</strong> Wer 3.1 hat, braucht auch 3.2. Ein einzelner Unterpunkt ist logisch immer ein Fehler.</li>
<li><strong>Theorie ohne Bezug zur Empirie.</strong> Jedes Theoriekapitel muss später im Ergebnisteil gebraucht werden. Was nicht gebraucht wird, fliegt raus.</li>
<li><strong>Ergebnisse und Diskussion vermischt.</strong> Erst darstellen, dann interpretieren — sonst wird die Argumentation unnachvollziehbar.</li>
<li><strong>Fazit ohne Antwort.</strong> Das Fazit muss die Frage aus der Einleitung wörtlich beantworten.</li>
</ol>
<h2>Praktisches Vorgehen</h2>
<p>Formulieren Sie zuerst die Forschungsfrage in einem Satz. Schreiben Sie danach zu jedem geplanten Kapitel einen Satz, der erklärt, welchen Beitrag es zur Beantwortung leistet. Kapitel, für die dieser Satz nicht gelingt, gehören nicht in die Arbeit.</p>
"""
  },
  {
    "slug": "deckblatt-hausarbeit",
    "title": "Deckblatt der Hausarbeit: Pflichtangaben und Vorlage",
    "desc": "Welche Angaben auf das Deckblatt einer Hausarbeit gehören, wie es formatiert wird und welche Fehler Punkte kosten.",
    "date": "2026-07-18",
    "lead": "Das Deckblatt wird als Erstes gesehen und in Sekunden bewertet. Fehlende Pflichtangaben sind der häufigste vermeidbare Abzug.",
    "body": """
<h2>Pflichtangaben</h2>
<ul>
<li>Name der Hochschule, des Fachbereichs und des Instituts</li>
<li>Titel der Veranstaltung und Semester</li>
<li>Name der Dozentin oder des Dozenten</li>
<li>Titel der Hausarbeit (und ggf. Untertitel)</li>
<li>Vor- und Nachname, Matrikelnummer, Studiengang, Fachsemester</li>
<li>E-Mail-Adresse und Abgabedatum</li>
</ul>
<h2>Formatierung</h2>
<p>Übliche Vorgaben: Schriftart Times New Roman 12 pt oder Arial 11 pt, Zeilenabstand 1,5, Seitenränder 2,5 cm. Das Deckblatt erhält keine Seitenzahl, wird bei der Zählung aber mitgezählt — die Nummerierung startet sichtbar erst ab Seite 2 oder 3.</p>
<h2>Typische Fehler</h2>
<ol>
<li>Titel weicht vom angemeldeten Thema ab</li>
<li>Matrikelnummer fehlt</li>
<li>Semesterangabe veraltet</li>
<li>Deckblatt trägt eine Seitenzahl</li>
<li>Eigenes Layout, obwohl der Lehrstuhl eine Vorlage vorgibt</li>
</ol>
<p>Prüfen Sie immer zuerst den Leitfaden Ihres Instituts — er hat Vorrang vor jeder allgemeinen Empfehlung.</p>
"""
  },
  {
    "slug": "expose-bachelorarbeit",
    "title": "Exposé für die Bachelorarbeit: Aufbau und Beispiel",
    "desc": "Was in ein Exposé gehört, wie lang es sein sollte und wie Sie damit die Zusage Ihres Betreuers bekommen.",
    "date": "2026-07-02",
    "lead": "Das Exposé entscheidet, ob Ihr Thema angenommen wird. Es ist kurz — und genau deshalb anspruchsvoll.",
    "body": """
<h2>Umfang und Zweck</h2>
<p>Üblich sind zwei bis fünf Seiten. Das Exposé soll zeigen, dass Ihr Thema bearbeitbar ist: dass es eine Forschungslücke gibt, dass eine Methode dazu passt und dass die Arbeit in der vorgegebenen Zeit machbar ist.</p>
<h2>Aufbau</h2>
<div class="tablewrap"><table>
<thead><tr><th>Abschnitt</th><th>Inhalt</th></tr></thead>
<tbody>
<tr><td>Arbeitstitel</td><td>Präzise, nicht werblich</td></tr>
<tr><td>Problemstellung</td><td>Warum das Thema relevant ist</td></tr>
<tr><td>Forschungsstand</td><td>Was bereits untersucht wurde — und was nicht</td></tr>
<tr><td>Forschungsfrage</td><td>Eine Hauptfrage, maximal drei Teilfragen</td></tr>
<tr><td>Methodik</td><td>Vorgehen, Datengrundlage, Auswertung</td></tr>
<tr><td>Vorläufige Gliederung</td><td>Kapitelstruktur</td></tr>
<tr><td>Zeitplan</td><td>Meilensteine bis zur Abgabe</td></tr>
<tr><td>Literatur</td><td>10–20 einschlägige Quellen</td></tr>
</tbody></table></div>
<h2>Woran Exposés scheitern</h2>
<p>Fast immer an einer zu weiten Forschungsfrage. „Welchen Einfluss hat Social Media auf Jugendliche?“ ist keine Bachelorarbeit, sondern ein Forschungsprogramm. Grenzen Sie ein: welche Plattform, welche Altersgruppe, welcher Effekt, welcher Zeitraum.</p>
"""
  },
]

def build_blog():
    # список статей
    cards = "".join(f"""
      <a class="post" href="{p['slug']}.html">
        <span class="date">{datetime.date.fromisoformat(p['date']).strftime('%d.%m.%Y')}</span>
        <h3>{p['title']}</h3>
        <p>{p['desc']}</p>
      </a>""" for p in POSTS)

    html = head(f"Blog — Tipps zum wissenschaftlichen Schreiben | {CFG['brand']}",
                "Anleitungen und Vorlagen für Bachelorarbeit, Hausarbeit und Co. — Gliederung, Deckblatt, Exposé, Zitieren.",
                "blog/index.html", depth=1)
    html += header(depth=1)
    html += f"""
<section class="page-head"><div class="container"><h1>Blog</h1>
<p class="lead">Anleitungen zum wissenschaftlichen Schreiben — kostenlos und ohne Anmeldung.</p></div></section>
<section style="padding-top:24px"><div class="container"><div class="posts">{cards}</div></div></section>
"""
    html += footer(depth=1)
    write("blog/index.html", html)

    # статьи
    for p in POSTS:
        h = head(f"{p['title']} | {CFG['brand']}", p["desc"], f"blog/{p['slug']}.html", depth=1)
        h += header(depth=1)
        h += f"""
<div class="container breadcrumb"><a href="../index.html">Startseite</a> › <a href="index.html">Blog</a> › {p['title']}</div>
<section class="page-head"><div class="container narrow">
  <span class="date" style="color:var(--muted);font-size:13px">{datetime.date.fromisoformat(p['date']).strftime('%d.%m.%Y')}</span>
  <h1>{p['title']}</h1>
  <p class="lead">{p['lead']}</p>
</div></section>
<section style="padding-top:10px"><div class="container narrow prose">
  {p['body']}
  <div class="inline-cta">
    <p>Keine Zeit für die eigene Arbeit? Wir unterstützen Sie.</p>
    <a href="../preise.html#kostenrechner" class="btn">Preis berechnen</a>
  </div>
</div></section>
"""
        h += footer(depth=1)
        write(f"blog/{p['slug']}.html", h)


# ============================================================
# SITEMAP + ROBOTS
# ============================================================
def build_seo():
    urls = ["index.html", "preise.html", "ueber-uns.html", "erfahrungen.html", "kontakt.html",
            "impressum.html", "datenschutz.html", "agb.html", "widerruf.html", "blog/index.html"]
    urls += [s["slug"] + ".html" for s in SERVICES]
    urls += [f"blog/{p['slug']}.html" for p in POSTS]

    body = "".join(f"""
  <url>
    <loc>{CFG['domain']}/{u}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>monthly</changefreq>
  </url>""" for u in urls)

    write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}
</urlset>
""")

    write("robots.txt", f"""User-agent: *
Allow: /

Sitemap: {CFG['domain']}/sitemap.xml
""")


if __name__ == "__main__":
    build_index()
    for s in SERVICES:
        build_service(s)
    build_pages()
    build_blog()
    build_seo()
    print("\nГотово. Открывайте index.html в браузере.")
