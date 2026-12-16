# Competitor profiles for lyniro.com comparison pages.
# Facts come from each vendor's own site or listing, checked 16 Dec 2026.
# Keep claims neutral; prices only where the vendor (or its G2 listing) publishes them.

CHECKED = "December 2026"

LYNIRO = dict(
    name="Lyniro", slug=None, cat="AI onboarding manager (in development)",
    what="Lyniro is an AI onboarding manager for small B2B SaaS teams. It builds each customer's onboarding plan, sends follow-ups that fit where they are, reads replies, detects blockers and hands anything that needs a person to your team, alongside the CRM you already use.",
    best="Teams of one to ten people onboarding more customers each month than they can personally chase, who want something self-serve and low-cost rather than another platform to run.",
    price="Planned from $49/month (Starter, 15 active onboardings) and $149/month (Team, 50), each with a 14-day free trial. Early access planned for 2027.",
    url="/",
)

P = {
 "dock": dict(sources=["https://www.dock.us/"], name="Dock", cat="Revenue enablement platform", vendor="https://www.dock.us/",
   what="Dock now describes itself as an AI revenue enablement platform for training sales reps, organising sales content and collaborating with buyers in one place. Many teams first came across it for shared client workspaces.",
   best="Sales teams that want rep training, content management and buyer collaboration in one tool.",
   price="Published plans: Starter $49 and Growth $99 per user per month, billed annually, plus a custom Enterprise plan (dock.us).",
   ai="AI roleplay, AI tutors, AI content tagging and AI agents for sales teams."),
 "rocketlane": dict(name="Rocketlane", cat="Professional services and onboarding platform", vendor="https://www.rocketlane.com/",
   what="Rocketlane is a professional services automation (PSA) and customer onboarding platform: project plans, a customer portal, time tracking, resourcing and billing for implementation teams. Its AI agents turn sales handoffs into onboarding plans and handle follow-ups and coordination.",
   best="Implementation and professional services teams running structured, multi-week customer projects.",
   price="Per-seat Professional, Premium and Enterprise plans. Check rocketlane.com/pricing for current rates.",
   ai="AI agents for handoff-to-plan, follow-ups, updates and coordination."),
 "guidecx": dict(sources=["https://www.guidecx.com/"], name="GUIDEcx", cat="Customer onboarding platform", vendor="https://www.guidecx.com/",
   what="GUIDEcx is a customer onboarding and implementation platform for teams that onboard many customers through a repeatable process, with reusable templates, timelines, visibility into delays and customer-facing progress updates.",
   best="Onboarding and implementation teams that want project-style structure and a consistent process across many customers.",
   price="Starter, Premium and Advanced packages, priced through sales (guidecx.com).",
   ai="Check guidecx.com for current AI capabilities."),
 "arrows": dict(name="Arrows", cat="HubSpot onboarding app", vendor="https://arrows.to/",
   what="Arrows builds onboarding plans and digital sales rooms that run inside HubSpot, syncing customer activity and progress to deals, tickets and custom objects. Its AI suggests content and one-click follow-ups from HubSpot calls, emails and notes.",
   best="Teams that run sales and customer success entirely in HubSpot.",
   price="Check arrows.to for current plans.",
   ai="AI suggestions and follow-up drafts from HubSpot data."),
 "onramp": dict(sources=["https://onramp.us/", "https://onramp.us/pricing"], name="OnRamp", cat="Customer onboarding platform", vendor="https://onramp.us/",
   what="OnRamp is a customer onboarding platform with a branded customer portal, personalised onboarding paths, playbooks and CRM integrations. Its Aero AI layer generates playbooks from plain-language input, detects stalled onboardings and re-engages customers.",
   best="Mid-size and larger B2B companies with high-touch, multi-stakeholder onboarding.",
   price="Starts at $15,000, scaling with onboarding volume, team size, playbooks and integrations (onramp.us/pricing).",
   ai="Aero AI: playbook generation, stall detection and automated customer re-engagement."),
 "gainsight": dict(name="Gainsight", cat="Customer success platform", vendor="https://www.gainsight.com/",
   what="Gainsight is a customer success and retention platform covering health scoring, success plans, digital customer journeys and AI agents, with MCP access so other AI tools can work with its customer data.",
   best="Larger customer success organisations that need a full retention platform across the whole customer lifecycle.",
   price="Priced through sales. Gainsight announced value-based pricing in October 2026.",
   ai="Agent Studio, pre-built AI agents and MCP access for AI tools."),
 "churnzero": dict(sources=["https://churnzero.com/", "https://www.capterra.com/p/157980/ChurnZero/pricing/"], name="ChurnZero", cat="Customer success platform", vendor="https://churnzero.com/",
   what="ChurnZero is a customer success platform for subscription businesses, with health and relationship scores, customer journeys, plays and more than fifteen AI agents built into CS workflows.",
   best="Customer success teams that need health scoring, renewal visibility and automated engagement across their whole customer base.",
   price="ChurnZero does not publish pricing; Capterra lists a Basic plan starting at $12,000 per year.",
   ai="15+ AI agents, account summaries and relationship scoring."),
 "planhat": dict(name="Planhat", cat="Customer platform (CRM, CS and services)", vendor="https://www.planhat.com/",
   what="Planhat positions itself as an agentic customer platform that combines CRM, customer success and professional services, with an AI agent called Pi working across the customer lifecycle.",
   best="Companies that want one platform for commercial teams from deal through delivery, renewal and expansion.",
   price="Tiered subscription. Check planhat.com for current pricing.",
   ai="Pi, a customer agent working across the platform."),
 "vitally": dict(name="Vitally", cat="Customer success platform", vendor="https://www.vitally.io/",
   what="Vitally is an AI-powered customer success platform that brings customer, product and sales data together with health tracking, collaborative docs, tasks and reporting.",
   best="Customer success teams that want a modern CS platform with strong data, collaboration and reporting.",
   price="Check vitally.io for current pricing.",
   ai="AI features across the CS platform."),
 "crm": dict(name="Your CRM plus a project tool", cat="Do it yourself", vendor=None,
   what="Many small teams run onboarding with what they already pay for: deal and ticket records in HubSpot, Salesforce or Zoho, plus a shared checklist in a spreadsheet, Asana, Monday or ClickUp.",
   best="Teams with a handful of onboardings a month and time to chase customers themselves.",
   price="No extra cost beyond tools you already have, but the follow-up work stays with your team.",
   ai="Depends on your CRM's own AI features."),
}

# Which alternatives appear on each /alternatives/<slug>/ page (Lyniro is always shown first, labelled as ours).
ALTS = {
 "dock":       ["arrows", "rocketlane", "guidecx", "onramp"],
 "rocketlane": ["guidecx", "onramp", "arrows", "crm"],
 "guidecx":    ["rocketlane", "onramp", "arrows", "crm"],
 "arrows":     ["onramp", "guidecx", "rocketlane", "crm"],
 "gainsight":  ["churnzero", "planhat", "vitally", "crm"],
 "churnzero":  ["gainsight", "planhat", "vitally", "crm"],
 "planhat":    ["gainsight", "churnzero", "vitally", "crm"],
 "vitally":    ["churnzero", "planhat", "gainsight", "crm"],
}
ONBOARDING_TOOLS = {"dock", "rocketlane", "guidecx", "arrows", "onramp"}

# Existing blog comparisons to link (only ones that exist in the repo).
BLOG_ALT = {
 "dock": "/blog/dock-alternatives/", "rocketlane": "/blog/rocketlane-alternatives/",
 "guidecx": "/blog/guidecx-alternatives/", "arrows": "/blog/arrows-alternatives/",
 "onramp": "/blog/onramp-alternatives/",
}
