# ANVEON website

Static site. Upload the contents of `site/` to any web host. Open `site/index.html` to preview.
Edit copy in `tools/build.py`, then run `python3 tools/build.py`.

## Before launch
1. Set `SITE` in `tools/build.py` to the real domain and rebuild (canonical, Open Graph, sitemap, robots).
2. Set `formEndpoint` and `email` in `site/assets/config.js`. Until then the form tells visitors nothing was sent.
   The endpoint must handle: lead inbox/CRM, lead owner, acknowledgement email, server-side spam check, failure alerts.
3. Confirm the budget ranges in the form (currently proposed, not approved).
4. Add email, phone and social links to the footer.
5. Have the Privacy Policy and Terms reviewed.
6. Confirm what is delivered directly and through partners.
7. Replace the PNG logo (extracted from the supplied image) with the vector SVG.
8. Connect analytics with consent handling. Events are already pushed to `window.dataLayer`:
   cta_click, form_start, form_submit_success, form_submit_error, contact_click, case_study_view.

## Not included
CMS, hosting, domain email (SPF/DKIM/DMARC), Search Console, backups.
