"""Generate investor / entrepreneur pages and retarget navigation."""
from __future__ import annotations

import json
import re
from pathlib import Path

from site_chrome import ASSETS, SCRIPT, footer_html, refs_nav_item, nav_book

ROOT = Path(__file__).parent
COPY = json.loads((ROOT / "audience_copy.json").read_text(encoding="utf-8"))
BOOKING_URL = "https://outlook.office.com/book/FinstantIntro1@finstantadvisory.com/"
CONTACT = {
    "de": "/de/kontakt/",
    "en": "/en/contact/",
    "it": "/it/contatto/",
}
# Temporarily hide quote + FAQ blocks on entrepreneur pages.
SHOW_ENT_QUOTE_FAQ = False

PATHS = {
    "de": {
        "home": "/de/",
        "inv": "/de/fuer-investoren/",
        "ent": "/de/fuer-unternehmer/",
        "inv_label": "Für Investoren",
        "ent_label": "Für Unternehmer",
        "about": "/de/ueber-uns/",
        "about_label": "Über uns",
        "contact": "/de/kontakt/",
        "contact_label": "Kontakt",
        "home_label": "Home",
        "lang_inv": {"de": "/de/fuer-investoren/", "en": "/en/for-investors/", "it": "/it/per-investitori/"},
        "lang_ent": {"de": "/de/fuer-unternehmer/", "en": "/en/for-entrepreneurs/", "it": "/it/per-imprenditori/"},
    },
    "en": {
        "home": "/en/",
        "inv": "/en/for-investors/",
        "ent": "/en/for-entrepreneurs/",
        "inv_label": "For investors",
        "ent_label": "For entrepreneurs",
        "about": "/en/about/",
        "about_label": "About us",
        "contact": "/en/contact/",
        "contact_label": "Contact",
        "home_label": "Home",
        "lang_inv": {"de": "/de/fuer-investoren/", "en": "/en/for-investors/", "it": "/it/per-investitori/"},
        "lang_ent": {"de": "/de/fuer-unternehmer/", "en": "/en/for-entrepreneurs/", "it": "/it/per-imprenditori/"},
    },
    "it": {
        "home": "/it/",
        "inv": "/it/per-investitori/",
        "ent": "/it/per-imprenditori/",
        "inv_label": "Per investitori",
        "ent_label": "Per imprenditori",
        "about": "/it/chi-siamo/",
        "about_label": "Chi siamo",
        "contact": "/it/contatto/",
        "contact_label": "Contatto",
        "home_label": "Home",
        "lang_inv": {"de": "/de/fuer-investoren/", "en": "/en/for-investors/", "it": "/it/per-investitori/"},
        "lang_ent": {"de": "/de/fuer-unternehmer/", "en": "/en/for-entrepreneurs/", "it": "/it/per-imprenditori/"},
    },
}

EXTRA_CSS = """
    .hero-title--long { max-width: 920px; font-size: clamp(32px, 4.8vw, 58px); }
    .services-grid--split { grid-template-columns: 1fr 1fr; }
    a.service { text-decoration: none; color: inherit; transition: background 0.2s; }
    a.service:hover { background: var(--off-white); }
    .engine { padding: 5rem 3.5rem; border-bottom: 0.5px solid var(--border); background: var(--off-white); }
    .engine-label { font-size: 10px; letter-spacing: 0.2em; text-transform: uppercase; color: var(--gray-mid); margin-bottom: 1rem; }
    .engine-title { font-family: var(--serif); font-size: clamp(28px, 3.5vw, 40px); font-weight: 300; line-height: 1.2; margin-bottom: 2.5rem; max-width: 18em; }
    .engine-title--single { max-width: none; white-space: nowrap; }
    @media (max-width: 900px) {
      .engine-title--single { white-space: normal; max-width: 18em; }
    }
    .engine-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2rem; }
    .engine-grid--4 { grid-template-columns: repeat(4, 1fr); }
    .engine-label + .engine-grid { margin-top: 1.5rem; }
    @media (max-width: 1100px) {
      .engine-grid--4 { grid-template-columns: 1fr 1fr; }
    }
    .engine-num { font-size: 12px; letter-spacing: 0.08em; color: var(--gray-mid); margin-bottom: 1rem; }
    .engine-item-title { font-size: 16px; font-weight: 500; margin-bottom: 0.75rem; }
    .engine-item-body { font-size: 14px; line-height: 1.75; font-weight: 300; color: var(--gray-text); }
    body.page-audience nav,
    body.page-audience nav.is-blurred:not(.is-scrolled) {
      background: rgba(249, 248, 245, 0.96) !important;
      border-bottom-color: var(--border);
      backdrop-filter: blur(16px) saturate(1.15);
      -webkit-backdrop-filter: blur(16px) saturate(1.15);
    }
    body.page-audience nav:not(.is-scrolled) .logo img { filter: none; }
    body.page-audience nav:not(.is-scrolled) .nav-links a { color: var(--gray-text); }
    body.page-audience nav:not(.is-scrolled) .nav-links a:hover { color: var(--black); }
    body.page-audience nav:not(.is-scrolled) .nav-lang-link { color: var(--gray-text); }
    body.page-audience nav:not(.is-scrolled) .nav-lang-link:hover,
    body.page-audience nav:not(.is-scrolled) .nav-lang-link.is-active { color: var(--black); }
    body.page-audience nav:not(.is-scrolled) .nav-lang-sep { color: var(--gray-mid); }
    .hero.hero--plain {
      background: var(--white) !important;
      background-image: none !important;
      min-height: 0 !important;
      padding: calc(5.5rem + var(--nav-height)) 3.5rem 4.5rem;
      justify-content: flex-start;
      align-items: center;
      text-align: center;
    }
    .hero--plain::before,
    .hero--plain::after { display: none; }
    .hero--plain .label { color: var(--gray-text); }
    .hero--plain .hero-title { color: var(--black); margin-left: auto; margin-right: auto; }
    .hero--plain .hero-sub { color: var(--gray-text); margin-left: auto; margin-right: auto; }
    .hero--plain .hero-actions { justify-content: center; }
    .hero--plain .btn-primary {
      background: var(--black);
      color: var(--white);
      box-shadow: none;
    }

    /* Entrepreneur page, mockup layout */
    .hero.hero--ent {
      background: var(--white) !important;
      background-image: none !important;
      min-height: 0 !important;
      padding: calc(4.5rem + var(--nav-height)) 3.5rem 4.5rem;
      display: block;
      text-align: center;
    }
    .hero--ent::before,
    .hero--ent::after { display: none; }
    .hero--ent > nav {
      position: fixed;
      grid-column: 1 / -1;
    }
    .hero--ent .ent-hero-copy {
      max-width: 46rem;
      margin-left: auto;
      margin-right: auto;
    }
    .hero--ent .label {
      color: var(--gray-text);
      margin-bottom: 1.5rem;
    }
    .hero--ent .hero-title {
      color: var(--black);
      margin: 0 auto 1.5rem;
      max-width: none;
      font-size: clamp(36px, 4.6vw, 56px);
      text-align: center;
    }
    .hero--ent .hero-sub {
      color: var(--gray-text);
      margin: 0 auto 2.25rem;
      max-width: none;
      text-align: center;
    }
    .hero--ent .hero-actions { justify-content: center; }
    .hero--ent .btn-primary {
      background: var(--black);
      color: var(--white);
      box-shadow: none;
      padding: 14px 26px;
      font-size: 12px;
      font-weight: 500;
      letter-spacing: 0.04em;
      text-transform: none;
    }
    .ent-hero-media { display: none; }
    .ent-why {
      padding: 5rem 3.5rem;
      background: var(--off-white);
      border-bottom: 0.5px solid var(--border);
    }
    .ent-why-title {
      font-family: var(--serif);
      font-size: clamp(30px, 3.8vw, 44px);
      font-weight: 300;
      line-height: 1.15;
      margin-bottom: 3rem;
      max-width: 16em;
    }
    .ent-why-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 2.5rem 3rem;
    }
    .ent-why-item-title {
      font-size: 16px;
      font-weight: 500;
      margin-bottom: 0.85rem;
    }
    .ent-why-item-body {
      font-size: 14px;
      line-height: 1.75;
      font-weight: 300;
      color: var(--gray-text);
    }
    .ent-process {
      padding: 5rem 3.5rem;
      background: var(--white);
      border-bottom: 0.5px solid var(--border);
    }
    .ent-process-label {
      font-size: 10px;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--gray-mid);
      margin-bottom: 1rem;
    }
    .ent-process-title {
      font-family: var(--serif);
      font-size: clamp(30px, 3.8vw, 44px);
      font-weight: 300;
      line-height: 1.15;
      margin-bottom: 3rem;
      max-width: 18em;
    }
    .ent-process-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 0;
    }
    .ent-process-item {
      padding: 0 1.75rem;
      border-right: 0.5px solid var(--border);
    }
    .ent-process-item:first-child { padding-left: 0; }
    .ent-process-item:last-child { border-right: none; padding-right: 0; }
    .ent-process-num {
      font-family: var(--serif);
      font-size: clamp(40px, 5vw, 56px);
      font-weight: 300;
      line-height: 1;
      color: var(--gray-mid);
      margin-bottom: 1.25rem;
    }
    .ent-process-item-title {
      font-size: 16px;
      font-weight: 500;
      margin-bottom: 0.85rem;
    }
    .ent-process-item-body {
      font-size: 14px;
      line-height: 1.75;
      font-weight: 300;
      color: var(--gray-text);
    }
    .ent-exit {
      padding: 4.5rem 3.5rem;
      background: var(--black);
      color: var(--white);
      display: grid;
      grid-template-columns: minmax(0, 1.4fr) auto;
      gap: 2rem 3rem;
      align-items: center;
    }
    .ent-exit-label {
      font-size: 10px;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: rgba(249, 248, 245, 0.55);
      margin-bottom: 1rem;
    }
    .ent-exit-title {
      font-family: var(--serif);
      font-size: clamp(28px, 3.6vw, 42px);
      font-weight: 300;
      line-height: 1.2;
      margin-bottom: 1rem;
      max-width: 18em;
      color: var(--white);
    }
    .ent-exit-sub {
      font-size: 15px;
      line-height: 1.65;
      font-weight: 300;
      color: rgba(249, 248, 245, 0.78);
      max-width: 40rem;
    }
    .ent-exit .btn-light {
      display: inline-block;
      background: var(--white);
      color: var(--black);
      text-decoration: none;
      padding: 14px 26px;
      font-size: 12px;
      font-weight: 500;
      letter-spacing: 0.04em;
      border-radius: 1px;
      white-space: nowrap;
      transition: opacity 0.2s;
    }
    .ent-exit .btn-light:hover { opacity: 0.82; }

    .ent-social {
      padding: 5.5rem 3.5rem 4.5rem;
      background: var(--white);
      border-bottom: 0.5px solid var(--border);
      text-align: center;
    }
    .ent-quote {
      font-family: var(--serif);
      font-size: clamp(26px, 3.2vw, 36px);
      font-weight: 300;
      font-style: italic;
      line-height: 1.35;
      max-width: 42rem;
      margin: 0 auto 1.25rem;
      color: var(--black);
    }
    .ent-quote-attr {
      font-size: 13px;
      font-weight: 300;
      color: var(--gray-text);
      letter-spacing: 0.02em;
    }
    .ent-faq {
      padding: 4.5rem 3.5rem 5.5rem;
      background: var(--white);
      border-bottom: 0.5px solid var(--border);
    }
    .ent-faq-title {
      font-family: var(--serif);
      font-size: clamp(28px, 3.4vw, 40px);
      font-weight: 300;
      line-height: 1.15;
      margin-bottom: 2.5rem;
    }
    .ent-faq-list { border-top: 0.5px solid var(--border); }
    .ent-faq-item {
      display: grid;
      grid-template-columns: minmax(0, 0.95fr) minmax(0, 1.05fr);
      gap: 1.5rem 3rem;
      padding: 1.65rem 0;
      border-bottom: 0.5px solid var(--border);
      align-items: start;
    }
    .ent-faq-q {
      font-size: 16px;
      font-weight: 500;
      line-height: 1.45;
    }
    .ent-faq-a {
      font-size: 15px;
      font-weight: 300;
      line-height: 1.7;
      color: var(--gray-text);
    }
    .ent-close {
      padding: 6.5rem 3.5rem;
      background: var(--off-white);
      text-align: center;
    }
    .ent-close-title {
      font-family: var(--serif);
      font-size: clamp(30px, 3.8vw, 44px);
      font-weight: 300;
      line-height: 1.15;
      margin-bottom: 1rem;
    }
    .ent-close-sub {
      font-size: 16px;
      font-weight: 300;
      color: var(--gray-text);
      margin-bottom: 2.25rem;
    }
    .ent-close .btn-primary {
      display: inline-block;
      background: var(--black);
      color: var(--white);
      text-decoration: none;
      padding: 14px 28px;
      font-size: 12px;
      font-weight: 500;
      letter-spacing: 0.04em;
      border-radius: 1px;
      transition: opacity 0.2s;
    }
    .ent-close .btn-primary:hover { opacity: 0.72; }

    @media (max-width: 1100px) {
      .ent-process-grid { grid-template-columns: 1fr 1fr; gap: 2.5rem 0; }
      .ent-process-item:nth-child(2) { border-right: none; }
      .ent-process-item:nth-child(3) { padding-left: 0; }
    }
    @media (max-width: 800px) {
      .engine { padding: 3.5rem 1.75rem; }
      .engine-grid { grid-template-columns: 1fr; }
      .services-grid--split { grid-template-columns: 1fr; }
      .hero.hero--plain { padding: calc(4.5rem + var(--nav-height)) 1.75rem 3rem; min-height: 0 !important; }
      .hero.hero--ent {
        padding: calc(4.25rem + var(--nav-height)) 1.75rem 3rem;
      }
      .ent-why { padding: 3.5rem 1.75rem; }
      .ent-why-grid { grid-template-columns: 1fr; gap: 2rem; }
      .ent-process { padding: 3.5rem 1.75rem; }
      .ent-process-grid { grid-template-columns: 1fr; }
      .ent-process-item {
        padding: 0 0 1.75rem;
        border-right: none;
        border-bottom: 0.5px solid var(--border);
      }
      .ent-process-item:last-child { border-bottom: none; padding-bottom: 0; }
      .ent-exit {
        grid-template-columns: 1fr;
        padding: 3.5rem 1.75rem;
      }
      .ent-social { padding: 3.5rem 1.75rem 2.5rem; }
      .ent-faq { padding: 3.25rem 1.75rem 4rem; }
      .ent-faq-item {
        grid-template-columns: 1fr;
        gap: 0.65rem;
        padding: 1.35rem 0;
      }
      .ent-close { padding: 4.5rem 1.75rem; }
    }

    /* Investor page, mockup layout */
    .hero.hero--inv {
      background: var(--white) !important;
      background-image: none !important;
      min-height: 0 !important;
      padding: calc(4.5rem + var(--nav-height)) 3.5rem 4.5rem;
      display: block;
      text-align: center;
    }
    .hero--inv::before,
    .hero--inv::after { display: none; }
    .hero--inv > nav { position: fixed; }
    .hero--inv .inv-hero-copy {
      max-width: 46rem;
      margin-left: auto;
      margin-right: auto;
    }
    .hero--inv .label {
      color: var(--gray-text);
      margin-bottom: 1.5rem;
    }
    .hero--inv .hero-title {
      color: var(--black);
      margin: 0 auto 1.5rem;
      max-width: none;
      font-size: clamp(36px, 4.6vw, 56px);
      text-align: center;
    }
    .hero--inv .hero-title .nowrap,
    .nowrap {
      white-space: nowrap;
    }
    .hero--inv .hero-sub {
      color: var(--gray-text);
      margin: 0 auto 2.25rem;
      max-width: none;
      text-align: center;
    }
    .hero--inv .hero-actions { justify-content: center; }
    .hero--inv .btn-primary {
      background: var(--black);
      color: var(--white);
      box-shadow: none;
      padding: 14px 26px;
      font-size: 12px;
      font-weight: 500;
      letter-spacing: 0.04em;
      text-transform: none;
    }
    .inv-work {
      padding: 5rem 3.5rem;
      background: var(--white);
      border-bottom: 0.5px solid var(--border);
    }
    .inv-work-label,
    .inv-collab-label,
    .inv-case-label {
      font-size: 10px;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--gray-mid);
      margin-bottom: 1rem;
    }
    .inv-work-title,
    .inv-collab-title {
      font-family: var(--serif);
      font-size: clamp(30px, 3.8vw, 44px);
      font-weight: 300;
      line-height: 1.15;
      margin-bottom: 2.75rem;
      max-width: 18em;
    }
    .inv-work-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 0;
    }
    .inv-work-item {
      padding: 0 1.75rem;
      border-right: 0.5px solid var(--border);
    }
    .inv-work-item:first-child { padding-left: 0; }
    .inv-work-item:last-child { border-right: none; padding-right: 0; }
    .inv-work-num { display: none; }
    .inv-work-item-title,
    .inv-collab-item-title {
      font-size: 16px;
      font-weight: 500;
      margin-bottom: 0.85rem;
      line-height: 1.35;
    }
    .inv-work-item-body,
    .inv-collab-item-body {
      font-size: 14px;
      line-height: 1.75;
      font-weight: 300;
      color: var(--gray-text);
    }
    .inv-collab {
      padding: 5rem 3.5rem;
      background: var(--white);
      border-bottom: 0.5px solid var(--border);
    }
    .inv-collab-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 1.25rem;
    }
    .inv-collab-item {
      border: 0.5px solid var(--border);
      padding: 1.75rem 1.5rem;
      background: var(--white);
    }
    .inv-case {
      padding: 5rem 3.5rem;
      background: var(--off-white);
      border-bottom: 0.5px solid var(--border);
    }
    .inv-case-grid {
      display: grid;
      grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.1fr);
      gap: 2.5rem 4rem;
      align-items: start;
    }
    .inv-case-title {
      font-family: var(--serif);
      font-size: clamp(28px, 3.5vw, 40px);
      font-weight: 300;
      line-height: 1.2;
      margin: 0;
      max-width: 12em;
    }
    .inv-case-stats {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 0;
      margin-bottom: 2.25rem;
      border-top: 0.5px solid var(--border);
      padding-top: 0.35rem;
    }
    .inv-case-stat {
      padding: 1.85rem 1.5rem 1.85rem 1.25rem;
      border-right: 0.5px solid var(--border);
    }
    .inv-case-stat:first-child { padding-left: 0; }
    .inv-case-stat:last-child { border-right: none; padding-right: 0; }
    .inv-case-stat-num {
      font-family: var(--serif);
      font-size: clamp(28px, 3.2vw, 36px);
      font-weight: 300;
      line-height: 1;
      margin-bottom: 0.7rem;
    }
    .inv-case-stat-label {
      font-size: 12px;
      font-weight: 300;
      color: var(--gray-text);
      line-height: 1.4;
      padding-right: 0.5rem;
    }
    .inv-case-quote {
      font-family: var(--serif);
      font-size: clamp(20px, 2.4vw, 28px);
      font-weight: 300;
      font-style: italic;
      line-height: 1.4;
      max-width: none;
      margin: 0 0 1rem;
    }
    .inv-case-attr {
      font-size: 13px;
      font-weight: 300;
      color: var(--gray-text);
    }
    .inv-close {
      padding: 5.5rem 3.5rem;
      background: var(--black);
      color: var(--white);
      text-align: center;
    }
    .inv-close-title {
      font-family: var(--serif);
      font-size: clamp(30px, 3.8vw, 44px);
      font-weight: 300;
      line-height: 1.2;
      margin: 0 auto 1rem;
      max-width: 16em;
      color: var(--white);
    }
    .inv-close-sub {
      font-size: 15px;
      font-weight: 300;
      color: rgba(249, 248, 245, 0.75);
      margin-bottom: 2.25rem;
    }
    .inv-close .btn-light {
      display: inline-block;
      background: var(--white);
      color: var(--black);
      text-decoration: none;
      padding: 14px 28px;
      font-size: 12px;
      font-weight: 500;
      letter-spacing: 0.04em;
      border-radius: 1px;
      transition: opacity 0.2s;
    }
    .inv-close .btn-light:hover { opacity: 0.82; }

    @media (max-width: 1100px) {
      .inv-work-grid { grid-template-columns: 1fr 1fr; gap: 2rem 0; }
      .inv-work-item:nth-child(2) { border-right: none; }
      .inv-work-item:nth-child(3) { padding-left: 0; }
      .inv-collab-grid { grid-template-columns: 1fr; }
      .inv-case-grid { grid-template-columns: 1fr; gap: 2rem; }
      .inv-case-stats { grid-template-columns: 1fr 1fr; }
    }
    @media (max-width: 800px) {
      .hero.hero--inv { padding: calc(4.25rem + var(--nav-height)) 1.75rem 3rem; }
      .inv-work,
      .inv-collab,
      .inv-case { padding: 3.5rem 1.75rem; }
      .inv-work-grid { grid-template-columns: 1fr; }
      .inv-work-item {
        padding: 0 0 1.75rem;
        border-right: none;
        border-bottom: 0.5px solid var(--border);
      }
      .inv-work-item:last-child { border-bottom: none; padding-bottom: 0; }
      .inv-case-stats { grid-template-columns: 1fr; }
      .inv-case-stat {
        border-right: none;
        border-bottom: 0.5px solid var(--border);
        padding: 1.15rem 0;
      }
      .inv-case-stat:last-child { border-bottom: none; }
      .inv-close { padding: 4rem 1.75rem; }
    }
"""

AUDIENCE_SNIPPET = '''
AUDIENCE = {
    "de": {"inv_url": "/de/fuer-investoren/", "ent_url": "/de/fuer-unternehmer/", "inv_label": "Für Investoren", "ent_label": "Für Unternehmer"},
    "en": {"inv_url": "/en/for-investors/", "ent_url": "/en/for-entrepreneurs/", "inv_label": "For investors", "ent_label": "For entrepreneurs"},
    "it": {"inv_url": "/it/per-investitori/", "ent_url": "/it/per-imprenditori/", "inv_label": "Per investitori", "ent_label": "Per imprenditori"},
}
'''


def slice_between(html: str, start: str, end: str) -> str:
    i = html.find(start)
    j = html.find(end, i)
    if i < 0 or j < 0:
        raise SystemExit(f"markers missing: {start!r} -> {end!r}")
    return html[i:j]


def clean_panel(html: str) -> str:
    html = html.replace(" audience-panel", "")
    html = re.sub(r'\s*data-audience-panel="[^"]*"', "", html)
    html = html.replace(" hidden>", ">")
    return html.replace(" hidden", "")


def nav_html(lang: str, current: str) -> str:
    p = PATHS[lang]
    langs = p["lang_inv"] if current == "inv" else p["lang_ent"]

    def lang_link(code: str) -> str:
        active = " is-active" if lang == code else ""
        curr = ' aria-current="true"' if lang == code else ""
        return f'<a href="{langs[code]}" class="nav-lang-link{active}" hreflang="{code}" lang="{code}"{curr}>{code.upper()}</a>'

    inv_cur = ' aria-current="page"' if current == "inv" else ""
    ent_cur = ' aria-current="page"' if current == "ent" else ""
    return f"""    <nav class="is-scrolled">
      <a href="{p['home']}" class="logo"><img src="/image.png" alt="Finstant Advisory" width="160" height="40" decoding="async" /></a>
    <ul class="nav-links">
      <li><a href="{p['inv']}"{inv_cur}>{p['inv_label']}</a></li>
      <li><a href="{p['ent']}"{ent_cur}>{p['ent_label']}</a></li>
{refs_nav_item(lang)}
      <li><a href="{p['about']}">{p['about_label']}</a></li>
      <li><a href="{p['contact']}">{p['contact_label']}</a></li>
    </ul>
    <div class="nav-right">
      <div class="nav-lang" role="navigation" aria-label="Language">
        {lang_link('en')}
        <span class="nav-lang-sep">/</span>
        {lang_link('de')}
        <span class="nav-lang-sep">/</span>
        {lang_link('it')}
      </div>
      {nav_book(lang)}
    </div>
    </nav>"""


def page_shell(lang: str, title: str, desc: str, canonical: str, hreflangs: dict, body: str, css: str) -> str:
    alts = "\n".join(
        f'  <link rel="alternate" hreflang="{code}" href="https://www.finstantadvisory.com{href}" />'
        for code, href in hreflangs.items()
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="robots" content="index, follow" />
  <link rel="canonical" href="{canonical}" />
{alts}
  <link rel="alternate" hreflang="x-default" href="https://www.finstantadvisory.com{hreflangs['de']}" />
  <link rel="icon" href="/favi.png" type="image/png" />
  <link rel="apple-touch-icon" href="/favi.png" />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=DM+Sans:wght@300;400;500;600&display=swap" rel="stylesheet" />
  <style>
{css}
{EXTRA_CSS}
  </style>
{ASSETS}
</head>
<body class="page-audience">
{body}
{SCRIPT}
</body>
</html>
"""


def ent_page_html(lang: str, c: dict) -> str:
    why_items = []
    for i, (title, body) in enumerate(c["ent_why"]):
        delay = "" if i == 0 else f" reveal-delay-{i}"
        why_items.append(
            f"""      <div class="ent-why-item reveal{delay}">
        <div class="ent-why-item-title">{title}</div>
        <p class="ent-why-item-body">{body}</p>
      </div>"""
        )
    process_items = []
    for i, (title, body) in enumerate(c["ent_process"], start=1):
        delay = "" if i == 1 else f" reveal-delay-{min(i - 1, 3)}"
        process_items.append(
            f"""      <div class="ent-process-item reveal{delay}">
        <div class="ent-process-num">0{i}</div>
        <div class="ent-process-item-title">{title}</div>
        <p class="ent-process-item-body">{body}</p>
      </div>"""
        )
    faq_items = []
    for q, a in c["ent_faq"]:
        faq_items.append(
            f"""      <div class="ent-faq-item reveal">
        <div class="ent-faq-q">{q}</div>
        <p class="ent-faq-a">{a}</p>
      </div>"""
        )
    quote_faq = ""
    if SHOW_ENT_QUOTE_FAQ:
        quote_faq = f"""
  <section class="ent-social" id="stimmen">
    <blockquote class="ent-quote reveal">{c['ent_quote']}</blockquote>
    <div class="ent-quote-attr reveal">{c['ent_quote_attr']}</div>
  </section>

  <section class="ent-faq" id="faq">
    <h2 class="ent-faq-title reveal">{c['ent_faq_title']}</h2>
    <div class="ent-faq-list">
{chr(10).join(faq_items)}
    </div>
  </section>
"""
    return f"""  <section class="hero hero--ent">
{nav_html(lang, "ent")}
    <div class="ent-hero-copy">
      <div class="label reveal">{c['ent_label']}</div>
      <h1 class="hero-title reveal reveal-delay-1">{c['ent_h1']}</h1>
      <p class="hero-sub reveal reveal-delay-2">{c['ent_sub']}</p>
      <div class="hero-actions reveal reveal-delay-3">
        <a href="{BOOKING_URL}" class="btn-primary" target="_blank" rel="noopener noreferrer">{c['ent_cta']}</a>
      </div>
    </div>
  </section>

  <section class="ent-why" id="warum">
    <h2 class="ent-why-title reveal">{c['ent_why_title']}</h2>
    <div class="ent-why-grid">
{chr(10).join(why_items)}
    </div>
  </section>

  <section class="ent-process" id="ablauf">
    <div class="ent-process-label reveal">{c['ent_process_label']}</div>
    <h2 class="ent-process-title reveal">{c['ent_process_title']}</h2>
    <div class="ent-process-grid">
{chr(10).join(process_items)}
    </div>
  </section>

  <section class="ent-exit" id="exit-readiness">
    <div>
      <div class="ent-exit-label reveal">{c['ent_exit_label']}</div>
      <h2 class="ent-exit-title reveal">{c['ent_exit_title']}</h2>
      <p class="ent-exit-sub reveal">{c['ent_exit_sub']}</p>
    </div>
    <a href="{CONTACT[lang]}" class="btn-light reveal">{c['ent_exit_cta']}</a>
  </section>
{quote_faq}
  <section class="ent-close" id="erstgespraech">
    <h2 class="ent-close-title reveal">{c['ent_close_title']}</h2>
    <p class="ent-close-sub reveal">{c['ent_close_sub']}</p>
    <a href="{BOOKING_URL}" class="btn-primary reveal" target="_blank" rel="noopener noreferrer">{c['ent_close_cta']}</a>
  </section>

{footer_html(lang)}
{scripts()}
"""


def inv_page_html(lang: str, c: dict) -> str:
    work_items = []
    for i, (title, body) in enumerate(c["inv_steps"], start=1):
        delay = "" if i == 1 else f" reveal-delay-{min(i - 1, 3)}"
        work_items.append(
            f"""      <div class="inv-work-item reveal{delay}">
        <div class="inv-work-num">0{i}</div>
        <div class="inv-work-item-title">{title}</div>
        <p class="inv-work-item-body">{body}</p>
      </div>"""
        )
    collab_items = []
    for i, (title, body) in enumerate(c["inv_collab"]):
        delay = "" if i == 0 else f" reveal-delay-{i}"
        collab_items.append(
            f"""      <div class="inv-collab-item reveal{delay}">
        <div class="inv-collab-item-title">{title}</div>
        <p class="inv-collab-item-body">{body}</p>
      </div>"""
        )
    stats = []
    for num, label in c["inv_case_stats"]:
        stats.append(
            f"""      <div class="inv-case-stat reveal">
        <div class="inv-case-stat-num">{num}</div>
        <div class="inv-case-stat-label">{label}</div>
      </div>"""
        )
    return f"""  <section class="hero hero--inv">
{nav_html(lang, "inv")}
    <div class="inv-hero-copy">
      <div class="label reveal">{c['inv_label']}</div>
      <h1 class="hero-title reveal reveal-delay-1">{c['inv_h1']}</h1>
      <p class="hero-sub reveal reveal-delay-2">{c['inv_sub']}</p>
      <div class="hero-actions reveal reveal-delay-3">
        <a href="{BOOKING_URL}" class="btn-primary" target="_blank" rel="noopener noreferrer">{c['inv_cta']}</a>
      </div>
    </div>
  </section>

  <section class="inv-work" id="arbeitsweise">
    <div class="inv-work-label reveal">{c['inv_work_label']}</div>
    <h2 class="inv-work-title reveal">{c['inv_work_title']}</h2>
    <div class="inv-work-grid">
{chr(10).join(work_items)}
    </div>
  </section>

  <section class="inv-collab" id="zusammenarbeit">
    <div class="inv-collab-label reveal">{c['inv_collab_label']}</div>
    <h2 class="inv-collab-title reveal">{c['inv_collab_title']}</h2>
    <div class="inv-collab-grid">
{chr(10).join(collab_items)}
    </div>
  </section>

  <section class="inv-case" id="fallbeispiel">
    <div class="inv-case-label reveal">{c['inv_case_label']}</div>
    <div class="inv-case-grid">
      <h2 class="inv-case-title reveal">{c['inv_case_title']}</h2>
      <div class="inv-case-main">
        <div class="inv-case-stats">
{chr(10).join(stats)}
        </div>
        <blockquote class="inv-case-quote reveal">{c['inv_case_quote']}</blockquote>
        <div class="inv-case-attr reveal">{c['inv_case_attr']}</div>
      </div>
    </div>
  </section>

  <section class="inv-close" id="pipeline-gespraech">
    <h2 class="inv-close-title reveal">{c['inv_page_cta_title']}</h2>
    <p class="inv-close-sub reveal">{c['inv_page_cta_sub']}</p>
    <a href="{BOOKING_URL}" class="btn-light reveal" target="_blank" rel="noopener noreferrer">{c['inv_page_cta']}</a>
  </section>

{footer_html(lang)}
{scripts()}
"""


def scripts() -> str:
    return """  <script>

    (function() {
      const nav = document.querySelector('nav');
      const afterHero = document.querySelector('.succession, .engine, .market, .ent-why, .inv-work');
      if (!nav) return;
      function updateNav() {
        const navHeight = nav.getBoundingClientRect().height;
        const atWhite = afterHero ? afterHero.getBoundingClientRect().top <= navHeight : window.scrollY > 80;
        nav.classList.toggle('is-scrolled', atWhite);
        nav.classList.toggle('is-blurred', window.scrollY > 24 && !atWhite);
      }
      updateNav();
      window.addEventListener('scroll', updateNav, { passive: true });
      window.addEventListener('resize', updateNav);
    })();
  </script>
"""


def write_rel(rel: str, text: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("wrote", rel)


def build_pages() -> None:
    home = (ROOT / "de" / "index.html").read_text(encoding="utf-8")
    css = re.search(r"<style>([\s\S]*?)</style>", home).group(1)

    for lang, p in PATHS.items():
        c = COPY[lang]
        ent_body = ent_page_html(lang, c)
        write_rel(
            p["ent"].strip("/") + "/index.html",
            page_shell(lang, c["ent_title"], c["ent_desc"], f"https://www.finstantadvisory.com{p['ent']}", p["lang_ent"], ent_body, css),
        )
        inv_body = inv_page_html(lang, c)
        write_rel(
            p["inv"].strip("/") + "/index.html",
            page_shell(lang, c["inv_title"], c["inv_desc"], f"https://www.finstantadvisory.com{p['inv']}", p["lang_inv"], inv_body, css),
        )


def patch_homepage(lang: str) -> None:
    path = ROOT / lang / "index.html"
    html = path.read_text(encoding="utf-8")
    p = PATHS[lang]
    for old, new in (
        (f'href="{p["home"]}#investoren"', f'href="{p["inv"]}"'),
        (f'href="{p["home"]}#unternehmer"', f'href="{p["ent"]}"'),
        (f'href="{p["home"]}#investors"', f'href="{p["inv"]}"'),
        (f'href="{p["home"]}#entrepreneurs"', f'href="{p["ent"]}"'),
        (f'href="{p["home"]}#investitori"', f'href="{p["inv"]}"'),
        (f'href="{p["home"]}#imprenditori"', f'href="{p["ent"]}"'),
    ):
        html = html.replace(old, new)

    if "services-grid--split" not in html:
        html = html.replace(
            "    .services-grid {",
            "    a.service { text-decoration: none; color: inherit; }\n    a.service:hover { background: var(--off-white); }\n    .services-grid--split { grid-template-columns: 1fr 1fr; }\n    .services-grid {",
            1,
        )
        html = html.replace(
            "      .services-grid { grid-template-columns: 1fr 1fr; }",
            "      .services-grid.services-grid--split { grid-template-columns: 1fr; }",
            1,
        )

    html = re.sub(
        r"  <!-- LEISTUNGEN -->\s*<section class=\"section\" id=\"leistungen\">[\s\S]*?</section>\s*",
        "",
        html,
        count=1,
    )
    html = re.sub(
        r"  <!-- (UNSERE LEISTUNGEN|OUR SERVICES|I NOSTRI SERVIZI) -->\s*<section class=\"offer\"[\s\S]*?</section>\s*",
        "",
        html,
        count=1,
    )
    succ_start = next(s for s in ("<!-- NACHFOLGE -->", "<!-- SUCCESSION -->", "<!-- SUCCESSIONE -->") if s in html)
    fokus = "<!-- FOKUS -->" if "<!-- FOKUS -->" in html else "<!-- FOCUS -->"
    html = html[: html.find(succ_start)] + html[html.find(fokus) :]
    html = re.sub(
        r"\n    \(function \(\) \{\n      var tabs = Array\.from[\s\S]*?\n    \}\)\(\);\n",
        "\n",
        html,
        count=1,
    )
    path.write_text(html, encoding="utf-8")
    print("patched home", lang)


def patch_navs() -> None:
    mapping = [
        ('href="/de/#investoren"', 'href="/de/fuer-investoren/"'),
        ('href="/de/#unternehmer"', 'href="/de/fuer-unternehmer/"'),
        ('href="/en/#investors"', 'href="/en/for-investors/"'),
        ('href="/en/#entrepreneurs"', 'href="/en/for-entrepreneurs/"'),
        ('href="/it/#investitori"', 'href="/it/per-investitori/"'),
        ('href="/it/#imprenditori"', 'href="/it/per-imprenditori/"'),
    ]
    for path in ROOT.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        orig = text
        for a, b in mapping:
            text = text.replace(a, b)
        if text != orig:
            path.write_text(text, encoding="utf-8")
            print("nav", path.relative_to(ROOT))

    py_nav = (
        '      <li><a href="{home}#investoren">Für Investoren</a></li>\n'
        '      <li><a href="{home}#unternehmer">Für Unternehmer</a></li>'
    )
    py_new = (
        '      <li><a href="{inv_url}">{inv_label}</a></li>\n'
        '      <li><a href="{ent_url}">{ent_label}</a></li>'
    )
    unpack = (
        '    inv_url = AUDIENCE[lang]["inv_url"]\n'
        '    ent_url = AUDIENCE[lang]["ent_url"]\n'
        '    inv_label = AUDIENCE[lang]["inv_label"]\n'
        '    ent_label = AUDIENCE[lang]["ent_label"]\n'
    )
    for name in (
        "build_about_pages.py",
        "build_contact_pages.py",
        "build_impressum_pages.py",
        "build_service_pages.py",
    ):
        p = ROOT / name
        t = p.read_text(encoding="utf-8")
        if "AUDIENCE =" not in t:
            t = t.replace("ROOT = Path(__file__).parent\n", "ROOT = Path(__file__).parent\n" + AUDIENCE_SNIPPET, 1)
        t = t.replace(py_nav, py_new)
        if 'inv_url = AUDIENCE[lang]' not in t:
            if 'n = cfg["nav"]' in t:
                t = t.replace('    n = cfg["nav"]\n', '    n = cfg["nav"]\n' + unpack, 1)
            if "n = NAV[lang]" in t and "inv_url = AUDIENCE[lang]" not in t:
                t = t.replace("    n = NAV[lang]\n", "    n = NAV[lang]\n" + unpack, 1)
        p.write_text(t, encoding="utf-8")
        print("py", name)


if __name__ == "__main__":
    build_pages()
