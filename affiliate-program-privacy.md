---
layout: privacy
title: "Privacy Policy — Affiliate Program & Partners"
app: "Affiliate Program & Partners"
updated: 28 December 2026
changes:
  - "28 December 2026 — a click on a partner's link no longer stores the page it was made on."
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "22 December 2026 — first version."
---
## 3. Information the app processes

**What the site owner enters:** the rules of the program (commission rate, how long a click counts, waiting time), the
look and wording of the sign-up form and partner page, form questions, terms, images for partners, notes about partners
and payouts. Stored in the site's Wix collections.

**People who apply as partners:** name, email address and answers to the site owner's own questions (up to three), and
later the payment details the partner types for their payouts (for example a PayPal address or a bank account). Stored in
the site's Wix collections. The site owner sees them in the dashboard; other partners and visitors never do.

**Visitors who open a partner's link:** the partner the link belongs to, the time, and the visitor identifier Wix gives
to every visitor of a site. No page address, name, email address or network address is stored with a click (clicks recorded
before 28 December 2026 also hold the page, until they are deleted: section 6). **A click is
recorded only when the visitor's cookie choice on the site allows advertising**; after a refusal nothing is recorded.

**Buyers:** to decide which partner brought an order, the app reads the store's orders: order number and date, items'
prices, payments and refunds, coupon codes used, the visitor identifier, and the buyer's email address. The email address
is only compared with the partner's own address (so that partners do not earn on their own orders) and is not stored by the
app. For an order that a partner brought, the app stores the order number, date, amount, commission and status. Partners
see the date, amount and status of these orders, never who bought or what the buyer's details are.

**Network address:** to limit misuse, the app keeps the visitor's network address in memory for up to a day after a
sign-up or a request for the partner link, and up to an hour after other requests. It is not written to storage.

**Emails:** the app sends partners an email when they are accepted, when they ask for their link again, when a sale is
credited to them, when a payout is marked as paid and when the payment details on their page are changed (the email does not
contain the details); the site owner gets an email about a new partner. Emails are sent by
Wix and count toward the site's email quota.

## 4. Cookies and browser storage

The app **does not set any cookies**. After opening a partner's link, and only when the visitor's cookie choice allows
advertising, `localStorage` keeps the partner's code, the time of the click and its number (`ap-click`) for the number of
days the site owner chose (30 by default, a year at most). On the Thank You page this record tells the app which click
brought the order. A click that could not be sent (no network) waits in the same record for up to a day.

On the partner page, `sessionStorage` keeps, only until the browser tab is closed, a copy of the program's texts and look,
so that the page opens at once (`ap-program-v2`), and, for a partner who opened their private link, the key of their page
(`ap-partner`).

In the site owner's dashboard, `localStorage` remembers whether a short review request was already shown and which
anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

**Our own server:** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the
dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept
is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

The app uses **no analytics, tracking or advertising services** of its own and sends no visitor data outside Wix. The app
does not make payments: site owners pay their partners themselves, by the method they agree on.

## 6. How long data is kept, and how to delete it

Clicks are deleted after 400 days. Partners, their sales and payouts stay until the site owner removes the partner in the
app's dashboard: the name, email address, answers, payment details and notes are then deleted at once; the amounts of past
sales and payouts stay without a name, as the site owner's own records. Changing plans never deletes anything. A partner
can change or empty their payment details on their own page at any time, and can ask the site owner to remove them. A
visitor can delete the browser records described in section 4 by clearing the site's data in the browser. The site owner
can export partners, sales and payouts to CSV files (Premium) or read them in the site's collections.
