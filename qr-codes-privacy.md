---
layout: privacy
title: "Privacy Policy — QR Code Generator & Dynamic QR"
app: "QR Code Generator & Dynamic QR"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "24 December 2026 — new functions of the dashboard described: the app opens the printed address of an editable code to check that it works, reads the site's list of redirects, and remembers in the owner's browser which first steps are done. Visitors' information is not affected."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "31 October 2026 — rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**Codes created by the site owner:** the content of each code (a link, a Wi-Fi network name and password, contact
card details, an email address, a phone number, a message or text), its name and design. The name is visible only
to the site owner.

**Editable codes:** for each editable code the app creates a redirect in the site's own SEO settings, from the site's
address `/qr/<short name>` to the link the site owner chose. The app reads the site's published address, its list of redirects and its plan from
Wix to do this. When the site owner opens the dashboard or a code, our app opens the printed address on the site owner's own site to check
that it leads to the chosen link. That request carries no information about the owner or visitors.

**Files and print sheets:** PNG, SVG and PDF files are made in the site owner's browser and are not sent anywhere. A logo tried on the
Free plan is kept with the code (its address in the site's own Wix media).

**Visitors:** the app collects **no personal data from visitors**. Scanning happens on the visitor's own phone, and
editable codes are answered by the site itself; the app does not count or record scans. When the widget shows a code of
the current page, that address is turned into a code in the visitor's browser.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser the widget uses `sessionStorage` to keep a copy of the code for faster loading;
it is cleared when the tab is closed. In the site owner's dashboard, `localStorage` remembers whether a short review request was already shown and which of the first steps (a code made, a file downloaded) are done. From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking, advertising or short-link services**. A logo in a code loads from the site's
own Wix media. Links inside codes open only when someone scans or taps them.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Codes stay in the site's Wix collections until the site owner deletes them in the app dashboard or in the site's CMS. When
deleting an editable code the site owner chooses whether its redirect stays (so printed copies keep working) or is
removed; redirects can also be removed in the site's SEO settings.
