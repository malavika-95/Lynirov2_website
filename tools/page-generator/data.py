# Competitor profiles for lyniro.com comparison pages.
# Facts come from each vendor's own site or listing. Dock, Rocketlane, GUIDEcx, Arrows and OnRamp re-checked 18 Dec 2026; the rest checked 16 Dec 2026.
# Keep claims neutral; prices only where the vendor (or its G2 listing) publishes them.

CHECKED = "December 2026"

LYNIRO = dict(
    name="Lyniro", slug=None, cat="AI onboarding specialist (in development)",
    what="Lyniro is an AI onboarding specialist for small B2B SaaS teams, in development. It is being built to hold onboarding conversations with each customer by email and portal chat, guide them through setup from your own documentation, follow up on open tasks and hand anything that needs a person to your team, alongside the CRM you already use. AI onboarding calls are in development.",
    best="Teams of one to ten people onboarding more customers each month than they can personally chase, who want something self-serve and low-cost rather than another platform to run.",
    price="Planned: Level 2, AI Onboarding Specialist, from $299/month with an included voice allowance, and Level 1, AI Onboarding Coordinator, $49/month, each with a 14-day free trial. Level 3, AI Implementation Engineer, from $799/month, is a future idea. Early access planned for 2027.",
    url="/",
)

P = {
 "dock": dict(sources=["https://www.dock.us/", "https://www.dock.us/pricing"], name="Dock", cat="Revenue enablement platform", vendor="https://www.dock.us/",
   what="Dock now describes itself as an AI revenue enablement platform for training sales reps, organising sales content and collaborating with buyers in one place. Many teams first came across it for shared client workspaces, which it still offers.",
   best="Sales teams that want rep training, content management and buyer collaboration in one tool.",
   price="Free plan with 10 workspaces, then Standard at $350 per month with 5 users and Premium at $1,000 per month, billed annually, with 10 users. Enterprise is custom. Dock's homepage has also shown per-user prices, so confirm with Dock.",
   ai="AI roleplay, AI tutors, AI content tagging and AI agents for sales teams."),
 "rocketlane": dict(sources=["https://www.rocketlane.com/agentic-psa", "https://www.rocketlane.com/pricing"], name="Rocketlane", cat="Professional services and onboarding platform", vendor="https://www.rocketlane.com/",
   what="Rocketlane is a professional services automation (PSA) and customer onboarding platform: project plans, a branded customer portal, time tracking, resourcing and billing for implementation teams. Its AI workflows turn sales calls and scopes into a handoff brief and draft plan, and draft follow-ups after calls for a person to review.",
   best="Implementation and professional services teams running structured, multi-week customer projects.",
   price="Standard $49 and Premium $69 per team member per month, billed annually, with a five-person minimum. Enterprise is custom, and AI Fills is a $29 per user per month add-on.",
   ai="AI workflows for handoff briefs, draft plans, call follow-ups and overdue task nudges."),
 "guidecx": dict(sources=["https://www.guidecx.com/products/pricing/", "https://www.guidecx.com/products/features/ai-customer-onboarding/"], name="GUIDEcx", cat="Customer onboarding platform", vendor="https://www.guidecx.com/",
   what="GUIDEcx is a customer onboarding and implementation platform with a customer portal that opens from a secure link, task and email automation, end-date forecasting and several project views. Higher packages add AI risk guidance, integrations and resource management.",
   best="Onboarding and implementation teams that want project-style structure and a consistent process across many customers.",
   price="Starter, Premium and Advanced packages, each with unlimited projects and customers. Prices are through sales, and there is no free trial.",
   ai="AI forecasting, project warnings and risk guidance; some features need the Premium or Advanced package."),
 "arrows": dict(sources=["https://arrows.to/resources/meet-the-new-arrows/", "https://arrows.to/pricing", "https://ecosystem.hubspot.com/marketplace/apps/digital-sales-rooms-by-arrows"], name="Arrows", cat="Sales execution and HubSpot onboarding plans", vendor="https://arrows.to/",
   what="Arrows relaunched in August 2026 as an agent-native platform for sales teams that builds a gameplan for every deal on top of your CRM. Its earlier onboarding plans, which sync with HubSpot, are still supported for existing customers, but Arrows says new feature work goes into the new product.",
   best="Teams that run sales and onboarding in HubSpot and want both connected to their CRM records.",
   price="Arrows says its pricing is not public and is scoped with each buyer. Its HubSpot marketplace listing has shown an Onboarding Plans Growth tier at $500 per month, for display only, so confirm with Arrows.",
   ai="AI that reads CRM activity, suggests content and drafts follow-up emails for review."),
 "onramp": dict(sources=["https://onramp.ai/pricing", "https://onramp.ai/product/customer-portal"], name="OnRamp", cat="Customer onboarding platform", vendor="https://onramp.ai/",
   what="OnRamp is a customer onboarding platform with a branded customer portal opened by magic link, playbooks, automated reminders, and Salesforce and HubSpot integrations. Its Aero AI layer generates playbooks from plain-language input, detects stalled onboardings and re-engages customers.",
   best="B2B companies with enough onboarding volume to justify an annual platform budget.",
   price="Starts at $15,000, scaling with onboarding volume, team size, playbooks and integrations. No self-serve free trial.",
   ai="Aero AI, included in all plans: playbook generation, stall detection and automated customer re-engagement."),
 "gainsight": dict(sources=["https://www.gainsight.com/", "https://www.gainsight.com/blog/retention-is-a-team-sport-new-value-based-pricing-for-gainsight-cs-updated-capabilities-across-the-gainsight-platform/"], name="Gainsight", cat="Customer success platform", vendor="https://www.gainsight.com/",
   what="Gainsight is a customer success and retention platform covering health scoring, success plans, digital customer journeys and AI agents, with MCP access so other AI tools can work with its customer data.",
   best="Larger customer success organisations that need a full retention platform across the whole customer lifecycle.",
   price="Priced through sales. Gainsight announced value-based pricing in October 2026.",
   ai="Agent Studio (in beta), pre-built AI agents and MCP access for AI tools."),
 "churnzero": dict(sources=["https://churnzero.com/", "https://churnzero.com/features/customer-success-AI/", "https://www.capterra.com/p/157980/ChurnZero/pricing/"], name="ChurnZero", cat="Customer success platform", vendor="https://churnzero.com/",
   what="ChurnZero is a customer success platform for subscription businesses, with health scores, customer journeys, plays and more than fifteen AI agents built into CS workflows.",
   best="Customer success teams that need health scoring, renewal visibility and automated engagement across their whole customer base.",
   price="ChurnZero does not publish pricing; Capterra lists a Basic plan starting at $12,000 per year.",
   ai="15+ AI agents and account summaries."),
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
