---
layout: privacy
title: "Privacy Policy — Data Tables & Sheet Sync"
app: "Data Tables & Sheet Sync"
updated: 12 December 2026
changes:
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "31 October 2026 — rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**Tables added by the site owner:** the rows and columns the site owner types, pastes, imports from a file or links
from a shared online sheet, and the table's settings (column types, layout, theme, colours and texts).

**Linked sheets:** if the site owner links a sheet or CSV file by its address, the app's server downloads that file
to refresh the table. The address is stored with the table and is **never sent to visitors**; columns the site owner
hides are not sent to visitors either.

**Visitors:** the app has no forms and collects **no personal data from visitors**. Searching, filtering and sorting
happen in the visitor's browser and are not recorded.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the table for faster loading; it is
cleared when the tab is closed. In the site owner's dashboard, `localStorage` remembers whether a short review request was already shown. From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. From visitors' browsers it loads only images the site owner puts in image columns. Links in a table
open only when a visitor clicks them. A linked sheet is fetched by the app's server from the address the site owner
gave; that provider's own terms apply to the sheet.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. Nothing is sent from visitors' browsers.

## 6. How long data is kept, and how to delete it

Tables stay in the site's Wix collections until the site owner deletes them in the app dashboard or in the site's CMS. Removing
the widget from a page does not delete the table.
