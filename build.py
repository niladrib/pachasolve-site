#!/usr/bin/env python3
"""Build the static site for pachasolve.com.

Edit the page bodies in src/pages/*.html (and shared styles in src/assets),
then run:  python3 build.py
The finished pages are written to the top level of the repository, which
GitHub Pages serves (main branch, / root). Never edit those generated files
directly — edit src/ and rebuild.

Inside page bodies, write {{root}} in front of internal links and asset paths
(e.g. href="{{root}}contact/") so pages work at any folder depth.
"""
from pathlib import Path
import shutil

ROOT = Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT  # GitHub Pages serves the repository root

SITE_URL = "https://www.pachasolve.com"
# Logos are served from the Wix media CDN until local copies are added to src/assets/img/.
LOGO_DARK = "https://static.wixstatic.com/media/e57377_bee36db6fc0d4a55aabd98d1b23ba1e1~mv2.png"
LOGO_WHITE = "https://static.wixstatic.com/media/e57377_d98bd60373534b16b83a66138162065a~mv2.png"

# slug, nav key, <title>, meta description
PAGES = [
    ("", "home", "Pacha Environmental Solutions | Carbon Project Development",
     "High-integrity carbon project development, AI-powered digital MRV and climate finance — engineered end to end."),
    ("about", "about", "About Pacha | High-Integrity Carbon Market Consultancy",
     "Pacha Environmental Solutions is an environmental consultancy that works like an engineering team — built to make climate impact measurable, financeable and impossible to fake."),
    ("services", "services", "Carbon Project & MRV Services | Pacha Environmental",
     "Carbon project development, AI-powered digital MRV, pre-financing, credit tracking, net-zero strategy and marine advisory — six capabilities that work as one."),
    ("approach", "approach", "Our Approach & Technology | Pacha Environmental Solutions",
     "How a Pacha project gets built: a six-stage lifecycle, a five-layer evidence stack and an integrity framework applied before we take a project on."),
    ("insights", "insights", "Insights | Carbon Market Integrity, MRV & Regulation",
     "Analysis, method notes and regulatory tracking on carbon market integrity, MRV and regulation."),
    ("contact", "contact", "Contact Pacha Environmental Solutions",
     "Tell us about your project. Describe what you're working on and we'll tell you honestly whether we can help."),
    ("privacy-policy", "", "Privacy policy | Pacha Environmental Solutions",
     "How Pacha Environmental Solutions handles personal information collected through pachasolve.com."),
    ("terms-and-conditions", "", "Terms | Pacha Environmental Solutions",
     "Terms of use for pachasolve.com."),
    ("404", "", "Page not found | Pacha Environmental Solutions",
     "The page you were looking for could not be found."),
]

NAV = [
    ("home", "", "Home"),
    ("about", "about/", "About"),
    ("services", "services/", "Services"),
    ("approach", "approach/", "Approach &amp; Technology"),
    ("insights", "insights/", "Insights"),
]


def header(current):
    items = []
    for key, href, label in NAV:
        cur = ' aria-current="page"' if key == current else ""
        items.append(f'<li><a href="{{{{root}}}}{href}"{cur}>{label}</a></li>')
    items.append('<li class="nav-cta-mobile"><a class="btn btn-primary" href="{{root}}contact/">Start a conversation</a></li>')
    links = "\n          ".join(items)
    return f"""<header class="site-header">
  <div class="container">
    <a class="brand" href="{{{{root}}}}" aria-label="Pacha Environmental Solutions — home"><img src="{LOGO_DARK}" alt="Pacha Environmental Solutions" width="93" height="38"></a>
    <nav class="nav" aria-label="Main">
      <ul class="nav-links" id="nav-links">
          {links}
      </ul>
      <a class="btn btn-primary btn-sm" href="{{{{root}}}}contact/">Start a conversation</a>
      <button class="nav-toggle" type="button" aria-controls="nav-links" aria-expanded="false" aria-label="Menu">
        <svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
      </button>
    </nav>
  </div>
</header>"""


FOOTER = f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <img src="{LOGO_WHITE}" alt="Pacha Environmental Solutions" width="98" height="40">
        <p>High-integrity carbon project development, digital MRV and climate finance — engineered end to end.</p>
      </div>
      <div class="footer-col">
        <h4>Company</h4>
        <ul>
          <li><a href="{{{{root}}}}about/">About us</a></li>
          <li><a href="{{{{root}}}}approach/">Approach &amp; technology</a></li>
          <li><a href="{{{{root}}}}insights/">Insights</a></li>
          <li><a href="{{{{root}}}}contact/">Contact</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Services</h4>
        <ul>
          <li><a href="{{{{root}}}}services/#project-development">Carbon project development</a></li>
          <li><a href="{{{{root}}}}services/#digital-mrv">AI-powered digital MRV</a></li>
          <li><a href="{{{{root}}}}services/#pre-financing">Pre-financing</a></li>
          <li><a href="{{{{root}}}}services/#credit-tracking">Credit tracking</a></li>
          <li><a href="{{{{root}}}}services/#net-zero-esg">Net-zero &amp; ESG strategy</a></li>
          <li><a href="{{{{root}}}}services/#marine">Marine advisory</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Get in touch</h4>
        <address>Pacha Environmental Solutions LLC<br>732 S 6th St<br>Las Vegas, NV 89101</address>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2026 Pacha Environmental Solutions. All rights reserved.</span>
      <nav aria-label="Legal"><a href="{{{{root}}}}privacy-policy/">Privacy policy</a><a href="{{{{root}}}}terms-and-conditions/">Terms</a></nav>
    </div>
  </div>
</footer>"""


def page(slug, nav_key, title, desc, body):
    canonical = f"{SITE_URL}/{slug + '/' if slug and slug != '404' else ''}"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Serif:ital,wght@0,400;0,500;1,400&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{{{{root}}}}assets/css/site.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
{header(nav_key)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="{{{{root}}}}assets/js/site.js"></script>
</body>
</html>
"""
    return html


def main():
    # Remove previously generated output (only paths this script owns).
    generated = ["assets", "index.html", "404.html", "robots.txt", "sitemap.xml", "CNAME"]
    generated += [slug for slug, *_ in PAGES if slug and slug != "404"]
    for name in generated:
        path = OUT / name
        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()
    shutil.copytree(SRC / "assets", OUT / "assets")
    for slug, nav_key, title, desc in PAGES:
        name = slug or "index"
        body = (SRC / "pages" / f"{name}.html").read_text(encoding="utf-8")
        html = page(slug, nav_key, title, desc, body)
        if slug == "404":
            # 404 is served from any depth, so use absolute paths from the site root.
            target, root = OUT / "404.html", "/"
        elif slug:
            target, root = OUT / slug / "index.html", "../"
        else:
            target, root = OUT / "index.html", ""
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html.replace("{{root}}", root), encoding="utf-8")
    for extra in ("CNAME", "robots.txt", "sitemap.xml"):
        p = SRC / extra
        if p.exists():
            shutil.copy(p, OUT / extra)
    (OUT / ".nojekyll").write_text("")
    print(f"Built {len(PAGES)} pages into {OUT}")


if __name__ == "__main__":
    main()
