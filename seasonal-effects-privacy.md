---
layout: privacy
title: "Privacy Policy — Seasonal Effects & Snow"
app: "Seasonal Effects & Snow"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "27 December 2026 — the site owner's dashboard also remembers in `localStorage` that the first-steps card was closed, and reads the browser's time zone and language to suggest the holidays of the owner's country (nothing is sent). Visitors' information is not affected."
  - "16 December 2026 — the site owner's dashboard also keeps in `localStorage` the owner's \"Keep it as it is\" choice on the season card (which seasonal effects stay on after their season). Visitors' information is not affected."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard sends anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "3 December 2026 — treasure hunt (Premium): the visitor's finds are kept in their own browser (`localStorage`); the site owner's reward text and code are part of the settings."
  - "31 October 2026 — rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**Settings chosen by the site owner:** the effects, colours, dates, page addresses, campaign names (visible only to
the site owner), if chosen, emoji or images from the site's own media, and for a treasure hunt the hunt's title, the
reward message and the reward code the site owner enters (these are shown to visitors who find every item). They are stored in the parameters of the
app's script in the site's Wix settings. The app reads the site's address and plan from Wix to check where the effect
may show and which features are included.

**Visitors:** the app collects **no personal data from visitors**. The effect is drawn in the visitor's browser from
the settings delivered with the page; nothing about the visitor is sent to us or anyone else (if the app itself fails: section 5).

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to remember, for the current tab, that the visitor
stopped the animation and that a "once per visit" effect has already played; both are cleared when the tab is
closed. If the site runs a treasure hunt, `localStorage` keeps which hidden items this browser has found and a random
number that places the items, so progress survives a reload; it is never sent to us or anyone else, and the visitor
can remove it by clearing the site's data in the browser. In the site owner's dashboard, `localStorage` remembers whether a short review request was already shown and which effects the owner chose to keep after their season ("Keep it as it is" on the season card), and that the first-steps card was closed. To suggest the holidays of the owner's country the dashboard reads the time zone and language of the owner's browser; they are neither stored nor sent. From 27 December 2026 the dashboard also keeps in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. Images chosen for an effect load from the site's own Wix media.

**Our own server (from 27 December 2026):** the site owner's dashboard sends anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Settings stay until the site owner changes them. Turning the effect off removes the app's script from the site;
uninstalling the app removes the script and its settings.
