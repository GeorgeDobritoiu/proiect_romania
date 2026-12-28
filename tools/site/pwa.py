"""Add the installable-app tags to every public page. Safe to run repeatedly.

Run last, after any other generator: python tools/site/pwa.py
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
SKIP = {"offline.html", "frf2030.html", "google576eaa0361bee0b8.html"}
HEAD = ('<!--pwa--><link crossorigin="use-credentials" href="/manifest.webmanifest" rel="manifest"/>'
        '<meta content="#faf9f5" name="theme-color"/>'
        '<link href="/assets/img/app/apple-touch-icon.png" rel="apple-touch-icon"/>'
        '<meta content="Proiect RO" name="apple-mobile-web-app-title"/>'
        '{css}<script defer="" src="/assets/pwa.js?v=1"></script><!--/pwa-->')
CSS = '<link href="/assets/pwa.css?v=1" rel="stylesheet"/>'
TEXT = {
    "index.html": ("Ține Proiect România pe telefon",
        "Se deschide direct de pe ecranul principal. Paginile citite rămân disponibile și fără internet.",
        "Adaugă pe telefon",
        "Pe iPhone: apasă butonul Distribuie din browser, apoi „Adaugă la ecranul principal”.",
        "Pe Android: deschide meniul browserului (⋮), apoi „Adaugă pe ecranul de pornire” sau „Instalează aplicația”."),
    "en.html": ("Keep Proiect România on your phone",
        "Open it straight from your home screen. Pages you have read stay available offline.",
        "Add to phone",
        "On iPhone: tap the browser's Share button, then “Add to Home Screen”.",
        "On Android: open the browser menu (⋮), then “Add to Home screen” or “Install app”."),
}
PRIVACY = {
    "confidentialitate.html": "Pentru citirea fără internet, browserul păstrează pe dispozitivul tău copii ale unor pagini vizitate. Copiile nu ne sunt trimise și dispar când ștergi datele site-ului din browser.",
    "en/privacy.html": "For offline reading, your browser keeps copies of some pages you visit on your own device. These copies are not sent to us and are removed when you clear the site's data in your browser.",
}


def strip(html):
    return re.sub(r"<!--pwa(?:-\w+)?-->.*?<!--/pwa(?:-\w+)?-->", "", html, flags=re.S)


def block(t):
    return ('<!--pwa-box--><section aria-labelledby="app-install-title" class="wrap app-install" hidden="" id="app-install">'
            '<img alt="" height="64" src="/assets/img/app/icon-192.png" width="64"/>'
            f'<div><h2 id="app-install-title">{t[0]}</h2><p>{t[1]}</p></div>'
            f'<button aria-expanded="false" type="button">{t[2]}</button>'
            f'<p data-steps="ios" hidden="" role="status">{t[3]}</p><p data-steps="android" hidden="" role="status">{t[4]}</p>'
            '</section><!--/pwa-box-->')


def main():
    changed = 0
    for path in sorted(ROOT.rglob("*.html")):
        rel = path.relative_to(ROOT).as_posix()
        if rel in SKIP or rel.split("/")[0] in {"tools", "docs", ".git", "downloads", "documente"}:
            continue
        with path.open(encoding="utf-8", newline="") as f:
            old = f.read()
        html = strip(old)
        if "</head>" not in html:
            continue
        html = html.replace("</head>", HEAD.format(css=CSS if rel in TEXT else "") + "</head>", 1)
        if rel in TEXT:
            assert "</main>" in html, rel
            html = html.replace("</main>", block(TEXT[rel]) + "</main>", 1)
        if rel in PRIVACY:
            marker = re.search(r"(<p>[^<]*(?:nu setează cookie-uri|does not set cookies|sets no cookies)[^<]*</p>)", html)
            assert marker, f"privacy marker missing in {rel}"
            html = html.replace(marker[1], marker[1] + f"<!--pwa-privacy--><p>{PRIVACY[rel]}</p><!--/pwa-privacy-->", 1)
        if html != old:
            with path.open("w", encoding="utf-8", newline="") as f:
                f.write(html)
            changed += 1
    print(f"{changed} pages updated")


if __name__ == "__main__":
    main()
