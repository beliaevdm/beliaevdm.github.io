---
layout: privacy
title: "Privacy Policy — Number Counter &#124; Stats Up"
app: "Number Counter &#124; Stats Up"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "23 December 2026 — version 1.25: a number that updates itself keeps its start date, its step and the time zone of the browser it was set up in; the site's plan and main language kept by the app are named; the dashboard remembers in the site owner's own browser that the first steps are done. Visitors' information is not affected."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "9 November 2026 — first version."
---
## 3. Information the app processes

**What the site owner enters:** counter blocks — a name only the owner sees, the numbers with their signs, labels,
descriptions, start values, goals and icons, for a number that updates itself the start date, how much it grows, how
often, and the time zone of the browser it was set up in (so that a new day begins at the owner's midnight), the design and animation settings, and whether a block is live or a
draft. They are stored in the site's Wix collections. On the page, each counter element keeps which block it shows
and its optional heading and short text in the element's settings. The app reads the site's plan from Wix to know
which features are included. It keeps in its collections the plan, the site's main language (for the way numbers are
written) and that the first-run sample block was already created.

**Visitors:** the app collects **no personal data from visitors**. Visitors only see the numbers; nothing a visitor
does is counted, stored or sent to us or anyone else. The app does not count visits.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it keeps a copy of the live counter block in
`sessionStorage` (keys starting with `nc-block-v1-`), so the numbers appear at once on the next page of the same
visit; the browser deletes it when the tab is closed. In the site owner's dashboard, `localStorage` remembers whether
a short review request was already shown, that the first steps are done and since when a block has been live. From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services** and loads no outside fonts or files: the
number fonts are fonts already installed on the visitor's device, and the icons are drawn by the app itself. Links in
the dashboard lead to the app's page on the Wix App Market.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Counter blocks stay until the site owner deletes them in the app's dashboard (or in the site's CMS). Deleting a block
removes its numbers from every page that showed it; removing a counter element from a page keeps the block in the
dashboard. Uninstalling the app stops the counters from showing; a site owner who wants the blocks gone first deletes them in
the dashboard. A visitor can delete the stored copy at any
time by closing the tab or clearing the site's data in their browser.
