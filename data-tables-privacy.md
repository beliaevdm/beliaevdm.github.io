---
layout: privacy
title: "Privacy Policy — Size Charts & Data Tables"
app: "Size Charts & Data Tables"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "24 December 2026 — the app's new name; \"Find your size\": measurements a visitor types into a size chart are compared with the chart in the visitor's own browser, never sent and never stored."
  - "20 December 2026 — a table can show a CMS collection of the site: with the site owner's choice, the app reads that collection's items (inside Wix) and keeps a copy in the site's own app collections to show the columns the owner leaves visible. New Wix permissions: read the site's data items and list its collections. Nothing leaves Wix and nothing is collected from visitors. The dashboard also reads a public file on our own website to tell the owner when a newer version of the app is ready; nothing about the site, the owner or visitors is sent with it."
  - "15 December 2026 — size guide on store product pages: the page asks the app's server for the size chart of the product shown (the product's ID only); a visitor's choice of centimetres or inches is remembered in their browser. No personal data."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "31 October 2026 — rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**Tables added by the site owner:** the rows and columns the site owner types, pastes, imports from a file or links
from a shared online sheet, and the table's settings (column types, layout, theme, colours and texts).

**Linked sheets:** if the site owner links a sheet or CSV file by its address, the app's server downloads that file
to refresh the table. The address is stored with the table and is **never sent to visitors**; columns the site owner
hides are not sent to visitors either.

**CMS collections of the site:** if the site owner chooses one of the site's own CMS collections as a table's source,
the app reads that collection's fields and items inside Wix (Wix permissions "Read Data Items" and "Manage Data
Collections" — the app only reads, it never changes, adds or deletes collections or items) and keeps a copy of the
items in the table, refreshed on the schedule the owner sets. Collections created by Wix apps (for example members,
stores or forms) cannot be chosen. Whatever the chosen collection holds — which may include personal data the site
owner collected — is shown to every visitor of the page in the columns the owner leaves visible; the dashboard warns
when the collection is readable only by members or admins on the site, and fields added to it later arrive hidden.
The collection's ID is stored with the table and is **never sent to visitors**. The site owner is the controller of
that data; the app processes it only to show the table the owner set up.

**Visitors:** the app has no forms and collects **no personal data from visitors**. Searching, filtering and sorting
happen in the visitor's browser and are not recorded.

**"Find your size" in a size chart:** if the site owner turns it on, a visitor can type their own measurements and see
which size of the chart fits. The numbers are compared with the chart in the visitor's browser: they are **never sent**
to the app, to the site owner or to anyone else, and they are gone when the page is closed.

**Size guide on store product pages:** to show the right size chart, the product page sends the app's server the ID of
the product being viewed (a catalogue ID set by the site owner, not information about the visitor). It is used to pick
the table and is not stored.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the table for faster loading; it is
cleared when the tab is closed. If a size chart offers a centimetres / inches switch, `localStorage` remembers the
visitor's choice ("metric" or "imperial") so other size charts on the site start in the same unit. In the site owner's dashboard, `localStorage` remembers whether a short review request was already shown. From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. From visitors' browsers it loads only images the site owner puts in image columns and the "How to measure" image the site owner picks from their Wix Media. Links in a table
open only when a visitor clicks them. A linked sheet is fetched by the app's server from the address the site owner
gave; that provider's own terms apply to the sheet.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Tables stay in the site's Wix collections until the site owner deletes them in the app dashboard or in the site's CMS. A copy
made from a CMS collection follows that collection at each refresh (an item deleted there disappears from the table at
the next refresh) and is deleted with the table. Removing
the widget from a page does not delete the table.
