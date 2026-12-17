"""PR 3: sweep Lyniro product claims out of blog posts, fix CTAs and anchors, add orphaned articles to the blog index.
Run from repo root. Prints every change so the PR can list them."""
import re, glob, sys, collections

COMP = {'dock-alternatives', 'rocketlane-alternatives', 'onramp-alternatives', 'arrows-alternatives',
        'guidecx-alternatives', 'client-collaboration-tools-comparison'}
log = collections.defaultdict(list)

NEW_CTA_P = ("Lyniro is an AI onboarding manager for small B2B SaaS teams. It follows up with every new customer, "
             "reads their replies and escalates blockers, alongside the CRM you already use. In development, "
             "with early access planned for 2027.")
NEW_CTA_BTN = '<a href="/#early-access" class="btn-white">Get early access</a>'

def sub(s, pat, rep, f, label, flags=re.S, count=0):
    new, n = pat.subn(rep, s) if isinstance(pat, re.Pattern) else re.subn(pat, rep, s, count=count, flags=flags)
    if n: log[f].append(f"{label} ×{n}")
    return new

def fix_cta(s, f):
    def repl(m):
        inner = m.group(2)
        h3 = re.search(r'<h3>(.*?)</h3>', inner, re.S)
        h = h3.group(1).strip() if h3 else "Get new customers live without chasing them."
        if 'flying blind' in h: h = "Get new customers live without chasing them."
        h = h.replace("Looking for a Arrows", "Looking for an Arrows").replace("Looking for a OnRamp", "Looking for an OnRamp")
        h = re.sub(r' that gives CS leaders real visibility\?', '?', h)
        return f'{m.group(1)}\n    <h3>{h}</h3>\n    <p>{NEW_CTA_P}</p>\n    {NEW_CTA_BTN}\n  </div>'
    return sub(s, r'(<div class="post-cta">)(.*?)</div>', repl, f, "end-of-post CTA rewritten")

# Lyniro-specific sentences outside the comparison articles: (file, old, new)
EDITS = [
 ('client-portal-software-agencies',
  re.compile(r'<h3>Lyniro — Best for CS-Centric Agencies and Onboarding-Heavy Services</h3>.*?<p><strong>Pricing:</strong>[^<]*</p>', re.S),
  '<p><em>A note on Lyniro:</em> Lyniro, which publishes this guide, is not an agency client portal. It is an AI onboarding manager for B2B software companies, still in development, so it is not included in the options below.</p>'),
 ('client-portal-software-agencies',
  'Lyniro has a free tier for up to 3 active projects. Basecamp',
  'Basecamp'),
 ('client-portal-software-agencies',
  'but Lyniro is specifically built for B2B SaaS CS teams.',
  'but Lyniro itself is built for B2B software companies, not agencies.'),
 ('how-to-reduce-saas-churn-first-90-days',
  '📧 Task from Lyniro',
  '📧 Task from your onboarding team'),
 ('customer-health-score-formula',
  'Most CS tools — including Gainsight, ChurnZero, and Lyniro — calculate health scores automatically',
  'Most customer success platforms, including Gainsight and ChurnZero, calculate health scores automatically'),
]

# Unsourced statistics presented as fact: soften to qualitative statements.
STATS = [
 (r'consistently produces 40[–-]60% higher completion rates?', 'consistently improves completion'),
 (r'consistently achieve 40[–-]60% higher completion rates', 'tend to achieve noticeably higher completion rates'),
 (r'Email-first task completion rates are typically 40-60% higher than portal-based completion rates for the same tasks\.',
  'Tasks that can be completed straight from the inbox tend to get done faster than tasks that require a portal login.'),
 (r'40[–-]60% higher completion rates? than portal-based tools', 'higher completion than portal-based tools'),
 (r'CS teams that have switched to email-first task delivery consistently report 40-60% higher client task completion rates for the same tasks\.',
  'Teams that switch to inbox-first task delivery generally find clients complete tasks with less chasing.'),
 (r'and most CS teams see 15[–-]25% improvement in onboarding completion rate within 60 days', 'and most CS teams see completion improve within a couple of months'),
 (r'These three changes typically produce 15[–-]25% improvement in completion rate within 60 days\.', 'These three changes usually improve completion within a couple of months.'),
 (r'CSM-reported completion rates are typically 15[–-]25% higher than client-verified rates(?! for the same accounts)', 'CSM-reported completion rates often run higher than client-verified rates'),
 (r"onboarding alone can consume 40[–-]60% of a CSM's available capacity", "onboarding alone can consume a large share of a CSM's available capacity"),
 (r'CSM-reported completion rates are typically 15[–-]25% higher than client-verified rates for the same accounts',
  'CSM-reported completion rates often run higher than client-verified rates for the same accounts'),
]

def run():
    for f in sorted(glob.glob('blog/*/index.html')) + ['blog/index.html']:
        slug = f.split('/')[1]
        s0 = s = open(f, encoding='utf-8').read()
        # nav button + anchors (all blog pages)
        s = sub(s, r'class="btn-blue">(?:Become a Design Partner|Get Early Access) (?:&rarr;|→)<', 'class="btn-blue">Get early access &rarr;<', f, "nav button text")
        s = sub(s, r'href="/#waitlist"', 'href="/#early-access"', f, "broken /#waitlist anchor → /#early-access")
        s = fix_cta(s, f)
        for fslug, old, new in EDITS:
            if fslug == slug:
                s = sub(s, old if isinstance(old, re.Pattern) else re.escape(old), new.replace('\\', '\\\\'), f, "Lyniro product claim rewritten")
        for pat, new in STATS:
            s = sub(s, pat, new, f, "unsourced statistic softened")
        if s != s0:
            open(f, 'w', encoding='utf-8').write(s)

run()
for f, items in log.items():
    print(f, '|', '; '.join(items))
