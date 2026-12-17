"""Regenerate lyniro.com product, /vs/ and /alternatives/ pages for the new positioning.
Run from the repo root: python3 tools/page-generator/gen.py
Keeps every page's URL, <title>, canonical and OG image. Uses the existing pillar-page CSS."""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import P, LYNIRO, ALTS, ONBOARDING_TOOLS, BLOG_ALT, CHECKED

TODAY = "2026-12-17"
E = html.escape

def read(p): return open(p, encoding="utf-8").read()

HERE = os.path.dirname(os.path.abspath(__file__))
BASE_CSS = read(os.path.join(HERE, "base.css"))        # original pillar-page CSS (from main, May 2026)
alt_rules = read(os.path.join(HERE, "alt-cards.css"))  # original alternatives card CSS
EXTRA_CSS = alt_rules + """
.alt-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;}
.alt-card.ours{border:2px solid var(--blue);}
.alt-meta{font-size:13px;color:var(--mid);margin-top:10px;line-height:1.6;}
.alt-meta strong{color:var(--ink);}
.disclose{font-size:13px;color:var(--muted);text-align:center;margin-top:14px;}
.fit{display:grid;grid-template-columns:1fr 1fr;gap:20px;max-width:900px;margin:0 auto;}
.fit-box{background:white;border:1px solid var(--border);border-radius:16px;padding:26px;}
.fit-box.yes{border:2px solid var(--blue-mid);}
.fit-box h3{font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.5px;margin-bottom:12px;}
.fit-box ul{list-style:none;padding:0;}
.fit-box li{font-size:15px;color:var(--mid);padding:7px 0;border-bottom:1px solid var(--border);line-height:1.55;}
.fit-box li:last-child{border-bottom:none;}
.note-box{background:var(--amber-bg);border:1px solid #FDE68A;border-radius:12px;padding:14px 20px;font-size:14px;color:var(--amber);line-height:1.6;}
@media(max-width:900px){.alt-grid,.fit{grid-template-columns:1fr;}}
"""

def head(path, title, desc, schema):
    url = f"https://lyniro.com/{path}/"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://lyniro.com/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="https://lyniro.com/og-image.png">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{BASE_CSS}
{EXTRA_CSS}</style>
</head>
<body>
"""

NAV = """<nav>
  <div class="nav-inner">
    <a href="/" class="nav-logo">
      <div class="nav-logo-mark"><svg viewBox="0 0 14 14" fill="none" width="18" height="18"><path d="M2 2h4v10H2zM8 2h4v4H8zM8 9h4v3H8z" fill="white"/></svg></div>
      <span style="font-size:20px;font-weight:800;color:#0A0F1E;">Lyniro</span>
    </a>
    <div class="nav-links">
      <a href="/#how-it-works">How it works</a>
      <a href="/#features">What it does</a>
      <a href="/#pricing">Pricing</a>
      <a href="/#compare">Compare</a>
      <a href="/blog/">Blog</a>
      <a href="/help/">Help</a>
    </div>
    <a href="/#early-access" class="btn-blue">Get early access</a>
  </div>
</nav>
"""

FOOTER = """<footer>
  <div class="footer-inner">
    <div style="font-size:20px;font-weight:800;color:white;margin-bottom:10px;">Lyniro</div>
    <div class="footer-links">
      <a href="/">Home</a>
      <a href="/#pricing">Pricing</a>
      <a href="/customer-onboarding-software/">Customer Onboarding Software</a>
      <a href="/client-onboarding-software/">Client Onboarding Software</a>
      <a href="/saas-onboarding-software/">SaaS Onboarding Software</a>
      <a href="/customer-success-software/">Customer Success Software</a>
      <a href="/blog/">Blog</a>
      <a href="/help/">Help</a>
      <a href="/terms/">Terms</a>
      <a href="/privacy/">Privacy</a>
    </div>
    <span class="footer-copy">&copy; 2026 Lyniro. In development &middot; early access planned for 2027.</span>
  </div>
</footer>
</body></html>
"""

def hero(crumb, badge, h1, sub, note):
    return f"""<div style="background:linear-gradient(135deg,#0A0F1E,#152054);padding:80px 28px 64px;">
  <div style="max-width:1200px;margin:0 auto;">
    <div class="breadcrumb" style="margin-bottom:20px;"><a href="/" style="color:#93C5FD;">Lyniro</a> <span style="color:rgba(255,255,255,.4);">&rsaquo; {crumb}</span></div>
    <div class="icp-badge">{badge}</div>
    <h1 style="font-size:clamp(34px,5vw,58px);font-weight:800;color:white;letter-spacing:-2px;line-height:1.08;max-width:860px;margin-bottom:20px;">{h1}</h1>
    <p style="font-size:18px;color:rgba(255,255,255,.68);max-width:640px;line-height:1.7;margin-bottom:32px;">{sub}</p>
    <div style="display:flex;gap:16px;flex-wrap:wrap;margin-bottom:14px;">
      <a href="/#early-access" class="btn-white">Get early access</a>
      <a href="/#how-it-works" style="color:rgba(255,255,255,.75);font-size:16px;font-weight:600;padding:14px 0;">See how Lyniro works &rarr;</a>
    </div>
    <p style="font-size:13px;color:rgba(255,255,255,.4);">{note}</p>
  </div>
</div>
"""

def faq(items):
    rows = "".join(f'<div class="faq-item"><div class="faq-q">{E(q)}</div><div class="faq-a">{E(a)}</div></div>\n' for q, a in items)
    return f"""<section class="sec-bg"><div class="sec-inner">
  <div class="sec-hdr ctr"><h2 class="sec-title">Frequently asked questions</h2></div>
  <div class="faq-list">{rows}</div>
</div></section>
"""

def links(cards):
    c = "".join(f'<a href="{h}" class="link-card"><div class="link-card-tag">{t}</div><div class="link-card-title">{n}</div><span class="link-card-read">Read &rarr;</span></a>\n' for t, n, h in cards)
    return f"""<section><div class="sec-inner">
  <div class="sec-hdr"><h2 class="sec-title" style="font-size:28px;">Related guides</h2></div>
  <div class="links-grid">{c}</div>
</div></section>
"""

def cta(h, p):
    return f"""<section style="padding:32px 28px 80px;"><div class="sec-inner"><div class="cta-box">
  <h2>{h}</h2><p>{p}</p>
  <a href="/#early-access" class="btn-white">Get early access</a>
</div></div></section>
"""

def schema(path, headline, desc, faqs, crumbs):
    url = f"https://lyniro.com/{path}/"
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": headline, "description": desc, "url": url,
         "author": {"@type": "Organization", "name": "Lyniro", "url": "https://lyniro.com"},
         "publisher": {"@type": "Organization", "name": "Lyniro", "logo": {"@type": "ImageObject", "url": "https://lyniro.com/favicon.svg"}},
         "datePublished": "2026-05-14", "dateModified": TODAY},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]},
    ]}

def title_of(path): return re.search(r"<title>(.*?)</title>", read(f"{path}/index.html"), re.S).group(1)

FIT_TABLE_ROWS = [
    ("Who does the follow-up", "The AI, escalating to your team", None),
    ("Keeps your existing CRM", "Yes, starts from a CSV export", None),
    ("Reads customer replies and acts on them", "Yes (planned)", None),
    ("Buying", "Self-serve, no sales call", None),
    ("Planned price", "Level 1, AI Onboarding Coordinator: $49/month. Level 2, AI Onboarding Specialist: from $299/month", None),
]

# ---------------------------------------------------------------- /vs/<slug>/
def vs_page(slug):
    c = P[slug]; n = c["name"]; path = f"vs/{slug}"
    onboard = slug in ONBOARDING_TOOLS
    if slug == "dock":
        sub = "Dock now positions itself as an AI revenue enablement platform for sales teams. Lyniro is an AI onboarding specialist for the work after the deal closes. They solve different problems, and most teams comparing them want to know which one handles customer onboarding."
    elif onboard:
        sub = f"{n} is a {c['cat'].lower()} built around structured onboarding projects. Lyniro is an AI onboarding specialist for small teams: it does the follow-up work alongside your existing CRM, rather than becoming another platform to run."
    else:
        sub = f"{n} is a {c['cat'].lower()} for managing the whole customer lifecycle. Lyniro does one narrower job: it gets new customers from signed to live by doing the onboarding follow-up work for small teams."
    choose_them = ["It suits " + c["best"][0].lower() + c["best"][1:], f"You need {('a full customer portal and project plans' if onboard else 'health scoring, renewals and lifecycle management')} today, not in 2027.", "You're ready to adopt and set up a full platform."]
    if slug == "arrows":
        sub = "Arrows now leads with AI for running sales deals, and its HubSpot marketplace app still offers customer onboarding plans. Lyniro is an AI onboarding specialist for small teams: it does the follow-up work after the deal closes, alongside your existing CRM."
        choose_them = ["It suits " + c["best"][0].lower() + c["best"][1:], "HubSpot is your CRM and you want plans visible on its records.", "You need a product that's available today."]
    if slug == "dock": choose_them = ["It suits " + c["best"][0].lower() + c["best"][1:], "You want enablement and buyer collaboration more than post-sale onboarding.", "You need a product that's available today."]
    choose_us = ["Your team is small and onboarding more customers than it can personally chase.", "You want to keep your CRM and add an AI that does the follow-up, not adopt a new platform.", "You want to buy self-serve, start with a free trial and pay monthly from a planned $49."]
    rows = [
        ("What it is", LYNIRO["cat"], c["cat"]),
        ("Main job", "Following up with new customers until they're live", "Revenue enablement for sales teams" if slug == "dock" else "Running sales deals, plus onboarding plans for HubSpot" if slug == "arrows" else ("Running structured onboarding projects" if onboard else "Managing customer health, renewals and growth")),
        ("AI", "Plans, follow-ups, reply understanding, escalation (planned)", c["ai"]),
        ("Your CRM", "Works alongside it (CSV import first, sync planned)", "Works on top of it; onboarding plans need HubSpot" if slug == "arrows" else "Integrates with it (check the vendor for your CRM)"),
        ("Buying", "Self-serve, monthly", "See vendor"),
        ("Pricing", "Planned: Level 1 at $49/month, Level 2 from $299/month", c["price"]),
        ("Available", "Early access planned for 2027", "Available now"),
    ]
    trs = "".join(f'<tr><td>{E(a)}</td><td class="lyn">{E(b)}</td><td>{E(d)}</td></tr>' for a, b, d in rows)
    faqs = [
        (f"What is {n}?", c["what"]),
        (f"How is Lyniro different from {n}?", "Lyniro is narrower and built for small teams. Instead of a platform your team configures and runs, it's an AI onboarding specialist that builds plans, follows up with customers, reads their replies and escalates blockers, alongside the CRM you already use. It is in development, with early access planned for 2027." if onboard or slug == "dock" else f"{n} covers the whole customer lifecycle. Lyniro focuses only on onboarding, where many problems start, and does the follow-up work itself. Teams that need full health scoring and renewal management will want a customer success platform; teams whose gap is getting new customers live may only need Lyniro."),
        (f"Should I choose {n} or Lyniro?", f"{n} is the better fit for {c['best'][0].lower() + c['best'][1:]} Lyniro is the better fit if you're a small team that wants an AI to handle onboarding follow-up, bought self-serve at a low monthly price."),
    ]
    desc = f"Lyniro vs {n}, compared honestly: what each is built for, how they use AI, pricing and which suits small B2B SaaS onboarding teams. Checked {CHECKED}."
    crumbs = [("Lyniro", "https://lyniro.com/"), (f"Lyniro vs {n}", f"https://lyniro.com/{path}/")]
    rel = [("Comparison", f"{n} alternatives", f"/alternatives/{slug}/")]
    if slug in BLOG_ALT: rel.append(("Guide", f"Best {n} alternatives (blog)", BLOG_ALT[slug]))
    rel += [("Template", "SaaS customer onboarding checklist", "/blog/customer-onboarding-checklist-saas/"),
            ("Process", "Post-sales handoff process", "/blog/post-sales-handoff-process/"),
            ("Churn", "Why customers churn during onboarding", "/blog/why-saas-customers-churn-during-onboarding/"),
            ("Product", "Customer onboarding software overview", "/customer-onboarding-software/")]
    body = hero(f"Lyniro vs {n}", "For small B2B SaaS onboarding teams", f"Lyniro vs {n}", sub,
                f"We make Lyniro. {n} details come from public sources, checked {CHECKED}. Lyniro is in development; planned features shown.")
    body += f"""<section><div class="sec-inner">
  <div class="fit">
    <div class="fit-box"><h3 style="color:var(--mid);">Choose {E(n)} if</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in choose_them)}</ul></div>
    <div class="fit-box yes"><h3 style="color:var(--blue);">Choose Lyniro if</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in choose_us)}</ul></div>
  </div>
</div></section>
<section class="sec-bg"><div class="sec-inner">
  <div class="sec-hdr ctr"><h2 class="sec-title">Side by side</h2></div>
  <table class="comp-table"><thead><tr><th></th><th class="lyn">Lyniro</th><th>{E(n)}</th></tr></thead><tbody>{trs}</tbody></table>
  <p class="disclose">Vendor details change often. Check <a href="{c['vendor']}" rel="nofollow noopener" style="color:var(--blue);">{E(n)}'s website</a> for current features and pricing.</p>
  {src_line(c).replace('class="alt-meta"','class="disclose"')}
</div></section>
"""
    body += faq(faqs) + links(rel) + cta(f"Comparing {E(n)}?", "Join the early access list and we'll send you a recorded walkthrough when Lyniro opens. No sales call.")
    return path, head(path, title_of(path), desc, schema(path, f"Lyniro vs {n}", desc, faqs, crumbs)) + NAV + body + FOOTER

# ---------------------------------------------------------------- /alternatives/<slug>/
def src_line(prof):
    srcs = prof.get("sources") or ([prof["vendor"]] if prof.get("vendor") else [])
    if not srcs: return ""
    links = " &middot; ".join(f'<a href="{u}" rel="nofollow noopener" style="color:var(--blue);">{E(u.split("//")[1].rstrip("/"))}</a>' for u in srcs)
    return f'<p class="alt-meta" style="font-size:12px;color:var(--muted);">Source: {links} (checked {CHECKED})</p>'

def card(prof, ours=False, rank=None, vs_slug=None):
    tag = '<span class="alt-tag alt-tag-blue">Our product</span>' if ours else f'<span class="alt-tag alt-tag-green">{E(prof["cat"])}</span>'
    more = f'<p class="alt-meta"><a href="/vs/{vs_slug}/" style="color:var(--blue);font-weight:600;">Lyniro vs {E(prof["name"])} &rarr;</a></p>' if vs_slug and os.path.exists(f"vs/{vs_slug}/index.html") else ""
    return f"""<div class="alt-card{' ours' if ours else ''}"><div class="alt-card-rank">{rank}</div><h3>{E(prof['name'])}</h3>{tag}
<p style="margin-top:10px;">{E(prof['what'])}</p>
<p class="alt-meta"><strong>Best for:</strong> {E(prof['best'])}</p>
<p class="alt-meta"><strong>Pricing:</strong> {E(prof['price'])}</p>{src_line(prof)}{more}</div>
"""

def alt_page(slug):
    c = P[slug]; n = c["name"]; path = f"alternatives/{slug}"
    onboard = slug in ONBOARDING_TOOLS
    if slug == "dock":
        sub = "Dock now positions itself as an AI revenue enablement platform for sales teams. If you used it, or were considering it, for customer onboarding, these are the onboarding-focused alternatives worth a look."
        why = ["Dock's focus has moved to sales enablement: rep training, content and buyer collaboration.", "You need a tool built for the work after the deal closes.", "You want onboarding follow-up handled, not just a shared workspace."]
    elif onboard:
        sub = f"{n} is a capable {c['cat'].lower()}. Teams usually look elsewhere because of price, setup effort, how it fits their CRM, or because they want more of the follow-up work done for them. Here are the main options."
        why = ["Price and contract terms for a small team.", "More project structure and configuration than you need.", "Wanting to stay inside your existing CRM.", "Wanting AI to do the chasing, not just organise it."]
    else:
        sub = f"{n} is a full {c['cat'].lower()}. If your real gap is getting new customers live, or you need something lighter and cheaper, these are the alternatives worth considering."
        why = ["You need onboarding help more than a full lifecycle platform.", "Price and implementation effort for a small team.", "You want to keep working in your existing CRM."]
    alts = ALTS[slug]
    cards = card(LYNIRO, ours=True, rank="Lyniro &mdash; onboarding follow-up done by AI")
    for s in alts:
        cards += card(P[s], rank="Alternative", vs_slug=s if s != "crm" else None)
    faqs = [
        (f"Why do teams look for {n} alternatives?", " ".join(why)),
        (f"What is a good {n} alternative for a small team?", "For a small B2B SaaS team, the cheapest option is your CRM plus a shared checklist, at the cost of doing the follow-up yourself. Lyniro is being built for exactly this case: a self-serve AI onboarding specialist from a planned $49 a month that does the follow-up alongside your CRM."),
        ("Is Lyniro available yet?", "Not yet. Lyniro is in development, with early access planned for 2027. You can join the early access list on lyniro.com; there's no sales call."),
    ]
    desc = f"{n} alternatives for B2B SaaS teams: {', '.join(P[s]['name'] for s in alts if s != 'crm')} and Lyniro, compared on what they do, who they suit and pricing. Checked {CHECKED}."
    crumbs = [("Lyniro", "https://lyniro.com/"), (f"{n} Alternatives", f"https://lyniro.com/{path}/")]
    rel = [("Comparison", f"Lyniro vs {n}", f"/vs/{slug}/")]
    if slug in BLOG_ALT: rel.append(("Guide", f"Best {n} alternatives (blog)", BLOG_ALT[slug]))
    rel += [("Comparison", "Client collaboration tools compared", "/blog/client-collaboration-tools-comparison/"),
            ("Template", "SaaS customer onboarding checklist", "/blog/customer-onboarding-checklist-saas/"),
            ("Benchmarks", "CSM to customer ratio", "/blog/csm-to-customer-ratio/"),
            ("Product", "Customer onboarding software overview", "/customer-onboarding-software/")]
    note_html = ""
    if slug == "dock":
        note_html = '<div class="note-box" style="margin-bottom:28px;">&#9432;&#65039; <strong>Dock has repositioned.</strong> Its website now describes an AI revenue enablement platform for sales teams. Earlier comparisons of Dock as a client onboarding workspace may be out of date.</div>'
    body = hero(f"{n} Alternatives", "For small B2B SaaS onboarding teams", f"Best {n} alternatives for B2B SaaS teams", sub,
                f"We make Lyniro, so weigh our view accordingly. Other vendors' details come from public sources, checked {CHECKED}.")
    body += f"""<section class="sec-bg"><div class="sec-inner">
  {note_html}
  <div class="sec-hdr"><h2 class="sec-title">{len(alts) + 1} alternatives to {E(n)}</h2><p class="sec-sub">Not a ranking: each suits a different team. Start with the one that matches your problem.</p></div>
  <div class="alt-grid">{cards}</div>
</div></section>
"""
    body += faq(faqs) + links(rel) + cta(f"Looking beyond {E(n)}?", "Join the early access list and we'll send you a recorded walkthrough when Lyniro opens. No sales call.")
    return path, head(path, title_of(path), desc, schema(path, f"Best {n} alternatives for B2B SaaS teams", desc, faqs, crumbs)) + NAV + body + FOOTER

# ---------------------------------------------------------------- product pages
PRODUCT = {
 "customer-onboarding-software": dict(crumb="Customer Onboarding Software",
   h1="Customer onboarding software that does the follow-up for you",
   sub="Lyniro is AI customer onboarding software for small B2B SaaS teams, in development. It is being built to plan each customer's onboarding, follow up until they're live, read their replies and escalate blockers, alongside the CRM you already use.",
   q1=("What is customer onboarding software?", "Customer onboarding software helps a company get new customers from signed contract to live use of the product: planning the steps, collecting information, tracking progress and following up. Lyniro is AI customer onboarding software being built to do the follow-up work itself and escalate to your team when a person is needed.")),
 "saas-onboarding-software": dict(crumb="SaaS Onboarding Software",
   h1="SaaS onboarding software for teams onboarding more customers than they have people",
   sub="Lyniro handles the customer onboarding work after a SaaS deal closes: plans, follow-ups, replies and escalations. It's not an in-app product tour tool. It's an AI onboarding specialist working alongside your CRM.",
   q1=("Is Lyniro a product tour or in-app onboarding tool?", "No. Lyniro handles B2B customer onboarding after the sale: getting a new customer's team set up, data in and the product live. Tools such as product tour builders handle in-app user onboarding and can be used alongside Lyniro.")),
 "client-onboarding-software": dict(crumb="Client Onboarding Software",
   h1="Client onboarding software for B2B SaaS teams",
   sub="Lyniro is an AI onboarding specialist for software companies. It plans each new client's onboarding, follows up with the right people, understands their replies and hands blockers to your team, without replacing your CRM.",
   q1=("Who is Lyniro's client onboarding software for?", "B2B software companies with roughly 10 to 200 employees whose onboarding team (often one to ten people) handles more new clients than it can personally chase. It is not designed for agencies' project management or for large enterprise implementations.")),
 "customer-success-software": dict(crumb="Customer Success Software",
   h1="Customer success software that starts where churn starts: onboarding",
   sub="Lyniro isn't a full customer success platform. It is being built for one part of customer success: getting new customers live, with an AI that follows up, reads replies and escalates blockers, alongside your CRM.",
   q1=("Is Lyniro a customer success platform like Gainsight or ChurnZero?", "No. Full customer success platforms cover health scoring, renewals and the whole lifecycle. Lyniro focuses on onboarding, where many early problems start, and is built for small teams that need that work done rather than another platform to manage. Adoption and renewal features are planned for later.")),
}

def product_page(slug):
    d = PRODUCT[slug]; path = slug
    feats = [("&#128203;", "Personalised onboarding plans", "A plan for each customer built from your templates and the sales handoff notes, ready to review in minutes."),
             ("&#9993;&#65039;", "Follow-ups that fit the situation", "Messages written for where each customer is and what's outstanding, rather than the same reminder on a timer."),
             ("&#128172;", "Reply understanding", "Lyniro reads customer replies and recognises delays, questions, blockers and finished steps, then updates the plan."),
             ("&#128269;", "Blocker detection", "Stuck onboardings surface early, while they're still easy to fix, instead of when the go-live date has passed."),
             ("&#129309;", "Human escalation", "Anything technical, unclear or sensitive goes to the right person on your team with the full thread attached."),
             ("&#128274;", "You stay in control", "Routine reminders go out automatically; personalised or sensitive messages wait for your approval. Clear limits and an activity log of every action the AI takes.")]
    fg = "".join(f'<div class="feat-card"><div class="feat-icon">{i}</div><h3>{t}</h3><p>{p}</p></div>' for i, t, p in feats)
    yes = ["B2B SaaS companies with roughly 10 to 200 employees", "Onboarding teams of one to ten people", "Teams onboarding more customers than they can personally chase", "Founders, heads of customer success and onboarding leads", "Teams that want to keep their CRM"]
    no = ["Large enterprise implementations needing full project management", "Teams that need a full customer success platform today", "In-app product tours and user onboarding", "Agencies managing client projects"]
    faqs = [d["q1"],
            ("Do I need to replace my CRM?", "No. Lyniro is designed to work alongside the CRM you already use. At early access you start by importing customers from a CSV export; direct CRM sync is planned."),
            ("Will the AI email my customers without my approval?", "Only routine reminders. Lyniro is being designed to send routine reminders automatically, while personalised or sensitive messages wait for your approval. Every action is recorded in an activity log."),
            ("What will it cost?", "Planned pricing starts at $299 per month for Level 2, AI Onboarding Specialist, which holds onboarding conversations with your customers, guides them through setup and answers from your knowledge base, with AI onboarding calls and a monthly voice allowance in development. Level 1, AI Onboarding Coordinator, at $49 per month, plans, follows up, reads replies and escalates. Both have a planned 14-day free trial. Level 3, AI Implementation Engineer, from $799 per month, is a future idea and is not being built yet. Prices may change before launch."),
            ("When is it available?", "Lyniro is in development, with early access planned for 2027. You can join the early access list without a sales call.")]
    desc = d["sub"][:155].rsplit(" ", 1)[0] + "…" if len(d["sub"]) > 158 else d["sub"]
    crumbs = [("Lyniro", "https://lyniro.com/"), (d["crumb"], f"https://lyniro.com/{path}/")]
    rel = [("Template", "SaaS customer onboarding checklist", "/blog/customer-onboarding-checklist-saas/"),
           ("Template", "Onboarding kickoff agenda", "/blog/onboarding-kickoff-agenda/"),
           ("Process", "Post-sales handoff process", "/blog/post-sales-handoff-process/"),
           ("Churn", "Why customers churn during onboarding", "/blog/why-saas-customers-churn-during-onboarding/"),
           ("Comparison", "OnRamp alternatives", "/blog/onramp-alternatives/"),
           ("Comparison", "Rocketlane alternatives", "/alternatives/rocketlane/")]
    if slug == "customer-success-software":
        rel[4] = ("Comparison", "Gainsight alternatives", "/alternatives/gainsight/")
        rel[5] = ("Comparison", "ChurnZero alternatives", "/alternatives/churnzero/")
    trs = "".join(f'<tr><td>{E(a)}</td><td class="lyn">{E(b)}</td></tr>' for a, b, _ in FIT_TABLE_ROWS)
    body = hero(d["crumb"], "For small B2B SaaS onboarding teams", d["h1"], d["sub"],
                "In development &middot; early access planned for 2027 &middot; planned from $49/month with a 14-day free trial")
    body += f"""<section><div class="sec-inner">
  <div class="sec-hdr"><h2 class="sec-title">What Lyniro is being built to do</h2><p class="sec-sub">One job: get every new customer from signed to live, without your team chasing. All features below are planned; none is available yet.</p></div>
  <div class="feat-grid">{fg}</div>
</div></section>
<section class="sec-bg"><div class="sec-inner">
  <div class="sec-hdr ctr"><h2 class="sec-title">Who it's for</h2></div>
  <div class="fit">
    <div class="fit-box yes"><h3 style="color:var(--blue);">&#10003; Built for</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in yes)}</ul></div>
    <div class="fit-box"><h3 style="color:var(--muted);">Not the right fit</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in no)}</ul></div>
  </div>
</div></section>
<section><div class="sec-inner">
  <div class="sec-hdr ctr"><h2 class="sec-title">Lyniro at a glance</h2></div>
  <table class="comp-table" style="max-width:720px;margin:0 auto;"><thead><tr><th></th><th class="lyn">Lyniro (planned)</th></tr></thead><tbody>{trs}</tbody></table>
  <p class="disclose"><a href="/#compare" style="color:var(--blue);font-weight:600;">See where Lyniro fits against onboarding platforms &rarr;</a></p>
</div></section>
"""
    body += faq(faqs) + links(rel) + cta("Get early access to Lyniro", "Join the list and we'll email you when early access opens, with a recorded walkthrough you can watch in your own time. No sales call.")
    return path, head(path, title_of(path), desc, schema(path, d["h1"], desc, faqs, crumbs)) + NAV + body + FOOTER

if __name__ == "__main__":
    out = []
    for s in ["arrows", "churnzero", "dock", "gainsight", "guidecx", "planhat", "rocketlane", "vitally"]:
        out.append(vs_page(s)); out.append(alt_page(s))
    for s in PRODUCT: out.append(product_page(s))
    for path, page in out:
        open(f"{path}/index.html", "w", encoding="utf-8").write(page)
    print(len(out), "pages written")
    # Re-apply Google Analytics and Tag Manager, which the templates do not include.
    import importlib.util, pathlib
    spec = importlib.util.spec_from_file_location("add_gtm", pathlib.Path(__file__).resolve().parent.parent / "add-gtm.py")
    add_gtm = importlib.util.module_from_spec(spec); spec.loader.exec_module(add_gtm)
    for path, _ in out:
        add_gtm.add_to(pathlib.Path(f"{path}/index.html"))
