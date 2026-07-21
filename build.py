#!/usr/bin/env python3
"""Assembles final SRPI static pages from body fragments + shared header/footer.
Run from the srpi-site directory: python3 build.py
"""
import os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
FRAG = os.path.join(ROOT, "_fragments")
OUT = ROOT

NAV = [
    ("Research", "research.html", [
        ("Research Projects", "research.html"),
        ("Perceptions of CI", "research.html#perceptions-of-ci"),
        ("Policy & Strategic Recommendations", "policy-strategic-recommendations.html"),
        ("External Contributions", "external-contributions.html"),
    ]),
    ("Publications", "sentinel-journal.html", [
        ("Sentinel Journal", "sentinel-journal.html"),
        ("Sentinel Review", "sentinel-review.html"),
        ("Common Ground Podcast", "common-ground-podcast.html"),
    ]),
    ("Academia", "chapters.html", [
        ("Chapter Program", "chapters.html"),
        ("Ambassador Program", "ambassador-program.html"),
        ("Sentinel Research Assistant", "sentinel-policy-assistant.html"),
    ]),
    ("More", "#", [
        ("About SRPI", "about.html"),
        ("The Sentinel Team", "team.html"),
        ("FAQ", "faq.html"),
        ("Volunteers", "volunteers.html"),
        ("Contact Us", "contact.html"),
        ("Donate", "https://givebutter.com/sentinel-research-and-policy-institute"),
    ]),
]

def _ext_attrs(href):
    return ' target="_blank" rel="noopener noreferrer"' if href.startswith("http") else ""

def build_nav(current_file):
    items = []
    for label, href, sub in NAV:
        is_current = (href == current_file)
        cls = "srpi-nav-item current" if is_current else "srpi-nav-item"
        sub_html = ""
        if sub:
            lis = "".join(f'<li><a href="{h}"{_ext_attrs(h)}>{l}</a></li>' for l, h in sub)
            sub_html = f'<ul class="srpi-submenu">{lis}</ul>'
        items.append(f'<li class="{cls}"><a href="{href}"{_ext_attrs(href)}>{label}</a>{sub_html}</li>')
    return "".join(items)

SITE_URL = "https://sentinelresearch.org"

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#13294b">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:site_name" content="Sentinel Research &amp; Policy Institute">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site_url}/images/og-default.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site_url}/images/og-default.jpg">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<header class="srpi-header">
  <div class="srpi-header-inner">
    <a href="index.html" class="srpi-header-brand">
      <img src="images/cropped-Sentinel-Research_No-Background.png" alt="SRPI Seal">
      <span>Sentinel Research &amp; Policy Institute</span>
    </a>
    <ul class="srpi-nav">
      {nav}
    </ul>
    <div class="srpi-header-actions">
      <a href="https://givebutter.com/sentinel-research-and-policy-institute" target="_blank" rel="noopener noreferrer" class="srpi-donate-pill">Donate</a>
      <div class="srpi-social-icons">
        <a href="https://bsky.app/profile/sentinelresearch.bsky.social" target="_blank" rel="noopener noreferrer" aria-label="Bluesky">BSky</a>
        <a href="https://www.linkedin.com/company/sentinelresearchsociety/" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn">in</a>
      </div>
    </div>
    <button class="srpi-mobile-toggle" aria-label="Open menu">&#9776;</button>
  </div>
  <button class="srpi-mobile-close" aria-label="Close menu">&times; Close</button>
</header>
"""

FOOTER = """<footer class="srpi-footer">
  <div class="srpi-footer-rule-top"></div>
  <div class="srpi-footer-main">
    <img src="images/Sentinel-Research-Wordmark-1024x183.png" alt="Sentinel Research & Policy Institute" loading="lazy">
    <p class="srpi-footer-tagline">To study threats with rigor &middot; To confront them with wisdom &middot; To defend the idea of America</p>
    <ul class="srpi-footer-nav">
      <li><a href="research.html">Research</a></li>
      <li><a href="sentinel-journal.html">Sentinel Journal</a></li>
      <li><a href="sentinel-review.html">Sentinel Review</a></li>
      <li><a href="common-ground-podcast.html">Common Ground</a></li>
      <li><a href="chapters.html">Chapters</a></li>
      <li><a href="about.html">About</a></li>
      <li><a href="contact.html">Contact</a></li>
      <li><a href="https://givebutter.com/sentinel-research-and-policy-institute" target="_blank" rel="noopener noreferrer">Donate</a></li>
      <li><a href="privacy-policy.html">Privacy Policy</a></li>
    </ul>
    <div class="srpi-footer-social">
      <a href="https://www.linkedin.com/company/sentinelresearchsociety/" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn">LinkedIn</a>
      <a href="https://bsky.app/profile/sentinelresearch.bsky.social" target="_blank" rel="noopener noreferrer" aria-label="Bluesky">Bluesky</a>
    </div>
  </div>
  <div class="srpi-footer-rule"></div>
  <div class="srpi-footer-legal">
    <p>Sentinel Research &amp; Policy Institute is a nonprofit organization recognized as tax-exempt under Section 501(c)(3) of the Internal Revenue Code and classified as a public charity under Section 170(b)(1)(A)(vi). Contributions may be tax-deductible as permitted by law.</p>
    <p class="copyright">&copy; Sentinel Research &amp; Policy Institute &middot; All rights reserved &middot; EIN: 41-2853508 &middot; Incorporated in Delaware</p>
  </div>
</footer>
<script src="js/main.js"></script>
</body>
</html>
"""

PAGES = [
    # (fragment filename, output filename, current-nav-href, <title>, meta description)
    ("index", "index.html", "index.html", "Sentinel Research & Policy Institute", "The Nation's Nonprofit Institute for Counterintelligence Research."),
    ("research", "research.html", "research.html", "Research | Sentinel Research & Policy Institute", "Ongoing and planned Sentinel research projects."),
    ("about", "about.html", "about.html", "About SRPI | Sentinel Research & Policy Institute", "Independent research. Rigorous scholarship."),
    ("chapters", "chapters.html", "chapters.html", "Chapter Program | Sentinel Research & Policy Institute", "Build the next Sentinel Research Society chapter."),
    ("donate", "donate.html", "#", "Donate to SRPI | Sentinel Research & Policy Institute", "Defend the idea of America."),
    ("contact", "contact.html", "contact.html", "Contact Us | Sentinel Research & Policy Institute", "Get in touch with SRPI."),
    ("sentinel-review", "sentinel-review.html", "sentinel-review.html", "Sentinel Review | Sentinel Research & Policy Institute", "Policy analysis and commentary."),
    ("editorial-review", "editorial-review.html", "#", "Peer Review Form | Sentinel Research & Policy Institute", "Editorial operations for assigned reviewers."),
    ("external-contributions", "external-contributions.html", "external-contributions.html", "External Contributions | Sentinel Research & Policy Institute", "Research that resonates beyond our walls."),
    ("article-submission", "article-submission.html", "#", "Submit Your Research | Sentinel Research & Policy Institute", "Submit original research to SRPI."),
    ("sentinel-journal", "sentinel-journal.html", "sentinel-journal.html", "Sentinel Journal | Sentinel Research & Policy Institute", "Peer-reviewed academic publication."),
    ("ambassador-program", "ambassador-program.html", "ambassador-program.html", "Ambassador Program | Sentinel Research & Policy Institute", "SRPI Undergraduate Ambassador Program."),
    ("sentinel-policy-assistant", "sentinel-policy-assistant.html", "sentinel-policy-assistant.html", "Sentinel Policy Assistant | Sentinel Research & Policy Institute", "AI-powered research tool for national security policy."),
    ("common-ground-podcast", "common-ground-podcast.html", "common-ground-podcast.html", "Common Ground Podcast | Sentinel Research & Policy Institute", "Conversations on national security."),
    ("team", "team.html", "team.html", "The Sentinel Team | Sentinel Research & Policy Institute", "Meet SRPI's board of directors."),
    ("privacy-policy", "privacy-policy.html", "#", "Privacy Policy | Sentinel Research & Policy Institute", "SRPI privacy policy."),
    ("policy-strategic-recommendations", "policy-strategic-recommendations.html", "#", "Policy & Strategic Recommendations | Sentinel Research & Policy Institute", "SRPI policy memoranda and strategic briefings."),
    ("faq", "faq.html", "faq.html", "FAQ | Sentinel Research & Policy Institute", "Frequently asked questions about SRPI."),
    ("volunteers", "volunteers.html", "volunteers.html", "Volunteer with SRPI | Sentinel Research & Policy Institute", "Join SRPI as a volunteer researcher."),
    ("404", "404.html", "#", "Page Not Found | Sentinel Research & Policy Institute", "The page you're looking for doesn't exist or may have moved."),
]

def main():
    for frag_name, out_name, current, title, desc in PAGES:
        frag_path = os.path.join(FRAG, frag_name + ".body.html")
        if not os.path.exists(frag_path):
            print(f"MISSING fragment: {frag_path}")
            continue
        with open(frag_path, "r", encoding="utf-8") as f:
            body = f.read()
        page_url = f"{SITE_URL}/{out_name}" if out_name != "index.html" else f"{SITE_URL}/"
        head = HEAD.format(title=title, desc=desc, nav=build_nav(current), url=page_url, site_url=SITE_URL)
        full = head + body + FOOTER
        with open(os.path.join(OUT, out_name), "w", encoding="utf-8") as f:
            f.write(full)
        print(f"Built {out_name}")

if __name__ == "__main__":
    main()
