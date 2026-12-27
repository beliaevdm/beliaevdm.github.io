---
layout: privacy
title: "Privacy Policy — Popup Builder & Exit Intent"
app: "Popup Builder & Exit Intent"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "27 December 2026 — the page address kept with a sign-up no longer includes a site member's name or an order or booking number (section 3). Less is stored than before."
  - "25 December 2026 — the app is now called Popup Builder & Exit Intent (before: Popwise: Popup Builder & Email). The dashboard remembers in the owner's browser which first steps are done (section 4), and reads the site's address and main language to show links and ready-made texts (section 3). Visitors' data is not affected."
  - "18 December 2026 — announced 15 days ahead: from 2 January 2027 the site owner's dashboard sends anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps). Visitors' data is not affected."
  - "2 December 2026 — first version."
---
## 3. Information the app processes

**Popups (entered by the site owner):** popup names, texts, coupon codes, links, images from the site's Wix media,
design settings, triggers, page and device rules, dates and countdowns. Stored in the site's Wix collection.
The published copy the site shows to visitors leaves out the popup's name; for a popup with a sign-up form, its
coupon code, the link after the sign-up and the thank-you texts reach a visitor's browser only after that visitor
signs up.

**The site itself:** the dashboard reads the site's address and main language from Wix, to show the address that opens
a popup from a button or link and to offer ready-made texts in that language. Neither is stored.

**Sign-ups (sent by visitors):** the email address, the name (only if the popup asks for it), whether the consent box
was ticked, the address of the page the visitor signed up on (without a site member's name or an order or booking number: such an
address is cut before it is stored), the popup and the time. Stored in the site's Wix
collection and shown only to the site owner in the app dashboard, where they can be exported as CSV. One email signs
up to one popup once; a repeat sign-up is not stored again.

**Statistics:** for each popup and day, the number of times it was shown and the number of sign-ups or button clicks.
These are totals only, with no visitor data.

**Abuse protection:** to limit how many sign-ups and events one network can send in a minute, the app's server keeps
the visitor's network address in memory for about a minute. It is never written to storage.

**Notifications:** for each new sign-up a notification with the visitor's email address and the popup's name is sent
to the site owner's Wix dashboard and Wix Owner app.

**Contacts (Premium):** on a Premium plan, the visitor's email address and name are added to the site owner's Wix
Contacts.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `localStorage` (keys starting with `pw:`) to
remember, for each popup, when it was last shown and whether the visitor already signed up, so the popup follows the
site owner's "how often" setting and stops asking after a sign-up; and `sessionStorage` (keys starting with `pw-s:` and
`pw-ping`) for "once per visit" popups and for a daily check of the site's plan. These keys hold times and popup ids
only, never the email or name. In the site owner's dashboard, `localStorage` remembers whether a short review request
was already shown and which first steps were done for this site (the popup seen on the site, a test notification sent,
the steps hidden), together with the id of the app's installation. From 2 January 2027 the dashboard also keeps in `localStorage` which anonymous counts were already
sent today (event names and a date; section 7).

## 5. Third-party services

**Our own server (from 2 January 2027):** the site owner's dashboard sends anonymous counts, and the dashboard's help
form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described
in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

The app uses **no analytics, tracking or advertising services** and, apart from our own server described below, contacts
no outside service of its own:
popups, sign-ups, statistics, notifications and contacts all stay with Wix's own services described above. Popup
images are loaded from the site's Wix media. If a popup's button or the step after a sign-up opens a link, the visitor
is taken to the address the site owner chose. On the app's own demo pages only, a demo panel script is loaded from
this website (beliaevdm.github.io); it sends and stores nothing.

## 6. How long data is kept, and how to delete it

Popups, sign-ups and statistics stay in the site's Wix collections until the site owner deletes them. Sign-ups can be
deleted one by one in the Sign-ups tab of the app dashboard; deleting a popup keeps its sign-ups. Contacts added to Wix
Contacts are managed there by the site owner. A visitor can clear the browser storage above at any time through the
browser's site data settings; a cleared memory only means a popup may be shown again. Visitors who want their sign-up
removed can ask the site owner, who can delete it in the dashboard.
