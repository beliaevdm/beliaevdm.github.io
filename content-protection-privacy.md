---
layout: privacy
title: "Privacy Policy — Right Click Copy Protection"
app: "Right Click Copy Protection"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "24 December 2026 — the app is now called Right Click Copy Protection (before: No Copy: Disable Right Click); the new settings (place and look of the notice, the source line, pages in other websites' frames) are named in section 3. No new data is collected."
  - "18 December 2026 — announced 15 days ahead: from 2 January 2027 the site owner's dashboard sends anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps). Visitors' data is not affected."
  - "8 November 2026 — first version."
---
## 3. Information the app processes

**Settings chosen by the site owner:** which actions to block (right click, text copying, copy shortcuts, image
dragging, phone long-press, video downloads), whether text links keep their menu, the page rules (page addresses),
the notice text with its place and look, the source line added to copied text, and the options for printing,
developer tools and pages shown in another website's frame. They are stored in the parameters of the app's script in
the site's Wix settings. The app reads the site's address and plan from Wix to show the "Check my live site" link and
to know which features are included.

**Visitors:** the app collects **no personal data from visitors**. The script runs in the visitor's browser with the
settings delivered with the page. It stops actions, can add the owner's source line to the text a visitor copies, and can
show a link instead of the page inside another website's frame; it does not record any of this, and nothing about the
visitor is sent to us or anyone else.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it stores nothing — with one exception for the site
owner: when the owner opens the site through the dashboard's "Check my live site" link, `sessionStorage` remembers for
that browser tab that the small check badge should stay on while the owner moves between pages; it is cleared when the
tab is closed. In the site owner's dashboard, `localStorage` remembers whether a short review request was already shown and whether the first-steps card was closed. From 2 January 2027 the dashboard also keeps in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

**Our own server (from 2 January 2027):** the site owner's dashboard sends anonymous counts, and the dashboard's help
form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described
in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

The app uses **no analytics, tracking or advertising services** of its own and loads nothing from other servers on the
site.

## 6. How long data is kept, and how to delete it

Settings stay until the site owner changes them. Turning protection off removes the app's script from the site and
keeps the settings; uninstalling the app removes the script and its settings.
