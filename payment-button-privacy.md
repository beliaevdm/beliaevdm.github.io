---
layout: privacy
title: "Privacy Policy — Payment Button PayPal & Stripe"
app: "Payment Button PayPal & Stripe"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "26 December 2026 — a payment link can belong to one price; a click row has a random number, so one press is counted once; the app's new name."
  - "21 December 2026 — first version."
---
## 3. Information the app processes

**Buttons and settings (entered by the site owner):** the names of the button blocks, titles, prices and price cards,
descriptions, amount buttons, the donation goal and the amount raised, the messages shown after a click, the look and
the texts, and the payment services of each block: public usernames or links (for example a PayPal.Me name, a Venmo or
Cash App username, a Stripe, Square or PayPal payment link, or a link of the owner's choice; one for the whole block or one for each price) and, if the site owner adds
them, payment details such as bank or transfer details. Stored in the site's Wix collections and shown on the site as
the site owner sets them. The app never asks for passwords, API keys or access to any payment account, and it never
sees, handles or stores a payment: the payment happens on the payment service's own page.

**Visitors:** the app collects **no personal data from visitors**. When a visitor presses a payment button, the app
stores one click row: which block, price and service was pressed, the time and a random number made for that press (so a repeated request is counted once) — no name, address, network address,
member id or device id. The site owner sees the click counts in the dashboard. To limit repeated clicks, the app's
server keeps the visitor's network address (IPv6 shortened to its network) in its memory for up to one hour; it is
never written to storage. An amount the visitor types or picks is used only to build the payment link in the
visitor's browser and is not sent to the app.

**Usage counts:** from 27 December 2026, anonymous counts from the site owner's dashboard and the settings panel in
the editor (section 5); none from visitors.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the button
block shown (the same public block and texts the page displays) so the page shows it at once on the next view; it is
cleared when the tab is closed. In the site owner's dashboard, `localStorage` remembers whether a short review request
and a plan offer were already shown. From 27 December 2026 the dashboard and the settings panel in the editor also keep
in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no analytics, tracking or advertising services**. Its data is stored in and served from Wix's own
services, and QR codes are drawn in the visitor's browser. When a visitor presses a payment button, the payment
service the site owner chose (such as PayPal, Venmo, Cash App, Stripe or Square, or another address the site owner
entered) opens in a new tab with the amount in its address where the service supports it. From that moment the
visitor deals with that service directly, under its own terms and privacy policy; the app receives nothing back from
it and never learns whether a payment was made.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send
anonymous counts, and the dashboard's help form sends the email address and message the owner types, to a server we
run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Button blocks and settings stay in the site's Wix collections until the site owner deletes them in the app dashboard.
Click rows (no personal data, section 3) older than 120 days are removed in the background as new clicks arrive;
the clicks of a deleted block stay until then.
