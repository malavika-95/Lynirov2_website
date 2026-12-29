# Resource conversion events

This change uses the existing GTM container. It does not add a new analytics service, send requests itself or change the waitlist API.

| DataLayer event | Meaning | Event parameters |
| --- | --- | --- |
| `lyniro_template_download` | Click on an Excel or CSV download link (not proof of completed download) | resource_page, resource_action, resource_format, link_path |
| `lyniro_product_click` | Click from a resource box to the SaaS onboarding product page | resource_page, resource_action, resource_format, link_path |
| `lyniro_early_access_click` | Click on the resource box early-access link | resource_page, resource_action, resource_format, link_path |
| `waitlist_signup_success` | Existing confirmed signup event | signup_page plus optional resource_page, resource_action, resource_format |

The optional resource attribution is limited to the same tab, for 30 minutes after interacting with a resource box. It is kept in session storage and contains no email, name, identifier or arbitrary query string. A signup on the homepage or the two changed article pages includes this attribution when available. The waitlist payload and success criteria are unchanged. Do not count GA4 enhanced measurement's `file_download` as a second download.

## GTM / GA4 configuration

Create Custom Event triggers for the three new event names and forward them with a GA4 Event tag using the existing Google tag / measurement ID. Map the four named parameters with Data Layer Variables. Extend the existing signup event tag to map the three optional attribution parameters rather than creating a duplicate signup tag. Register event-scoped custom dimensions if needed for reporting. Respect the site's existing consent configuration.

In Tag Assistant preview, verify one event per action, then confirm receipt under GA4 DebugView. Test the links on a Vercel preview. Never submit a real email for automated testing. For a separately approved live signup test, use a designated test email and confirm the waitlist response before counting a signup. Actual trial attribution on app.getlyniro.com requires a separate post-launch setup; do not treat a product or early-access click as a trial signup.

## Measurement

Compare the same date windows and search types before/after release. Use Search Console query and page reports, the Generative AI Features report, and GA4 event counts. Use relevant onboarding queries only; don't count unrelated Dock brands as qualified visibility. Track confirmed signups from the waitlist and, once live, account creation from the app. Report unavailable metrics as unavailable, not zero.
