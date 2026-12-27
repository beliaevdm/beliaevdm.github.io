---
layout: privacy
title: "Privacy Policy — Quote Calculator & Estimates"
app: "Quote Calculator & Estimates"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "22 December 2026 (version 10.39) — a request now carries a random number made in the visitor's browser, so that a second try after a lost connection is not stored twice, and the request notes when the webhook or the email to the site owner did not go through, so that the owner can see it. The number says nothing about the visitor. Section 4 also names two small settings the dashboard remembers. No new personal data and no new recipient. The app is now called Quote Calculator & Estimates (it was Instant Quote Calculator)."
  - "20 December 2026 (version 10.34) — the site owner can add a \"Pay online\" button to the thank-you screen and the visitor's copy of the estimate, which opens the site owner's own payment page (their PayPal.me page or another link they enter) with the amount to pay. The request stores that amount. The app sends no personal data to that page (the address carries only the amount), takes no payments and sees none; the payment is between the visitor and the site owner. The dashboard's server also reads a public file on our website to tell the site owner when a newer version of the app exists (nothing about the site is sent). No new personal data and no new recipient."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "9 December 2026 — the site owner's dashboard also keeps in `localStorage` the dates when a note about the Premium plan was last shown or closed, so it is not shown too often (no visitor data, nothing is sent to us)."
  - "4 December 2026 (version 10.16) — the number of quote requests one visitor can send in a short time is now limited; for this the visitor's network address is used in the server's memory for a short time and is not stored."
  - "31 October 2026 (version 10) — the online deposit was removed: the app no longer creates payment links or reads payments, and Wix's checkout and the site owner's payment provider are no longer recipients (sections 3 and 5). Photo and PDF uploads stay as described."
  - "31 October 2026 (version 9) — the site owner can let visitors attach photos or PDFs to a request and ask for a deposit paid online. Section 3 describes the files (stored privately in the site's Media Manager) and the deposit (a Wix payment link); section 5 adds Wix's checkout and the payment provider the site owner connected as a new recipient; section 6 says the files are deleted with the request."
  - "31 October 2026 (version 8.14) — the site owner can have each request emailed to addresses they choose, send a branded quote, offer promo codes and ask for a date; these items are now described in section 3. The data goes to the same recipients as before (the site owner, through Wix's email service), so no new recipient was added."
  - "31 October 2026 — added the events the calculator passes to the site's own Google Tag Manager, Google Analytics or Meta Pixel, which the previous text did not describe. Rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**Calculators (entered by the site owner):** fields, options, prices, formulas, texts, appearance settings and,
optionally, a webhook address, email addresses for request notifications, promo codes, and the business details, logo
address and terms printed on a branded quote. Stored in the site's Wix collections; webhook, notification addresses
and promo codes are never sent to visitors' browsers.

**Quote requests (sent by visitors):** the name, email address, phone number and message the visitor typed (only the
fields the site owner asks for), the answers they chose and the price breakdown, which the app's server calculates
from the site owner's settings (including a date the visitor picked and a promo code they applied). The visitor's
browser also sends its calendar date, used only to price date-based options; it is not stored. The visitor's network address is used only in the server's
memory for a short time to limit repeated submissions; it is not stored. Each request also carries a random number made
in the browser for that one request (so a second try after a lost connection is not stored twice), and a note when the
webhook or the email to the site owner did not go through.

**Photos and PDFs (only if the site owner turns it on):** files the visitor chooses to attach (images or PDF, up to
10 MB each) are uploaded from the visitor's browser straight to the site's Wix Media Manager, into a private folder
"Quote requests". Private files can be opened only by the site owner (through short-lived links in the app dashboard);
Wix also creates a small preview image whose address is not listed anywhere and is shown only in the dashboard. The
request stores each file's name, type, size and Media Manager id.

**Contacts:** the app adds the visitor's name, email address and phone number to the site owner's Wix Contacts so the
request appears with the owner's other customers.

**Copy of the estimate (only if the site owner turns it on):** the visitor's email address, name and estimate are
passed to Wix's email service to send the visitor one copy of their own estimate; replies go to the site owner.

**Notifications and webhooks:** a notification with the visitor's name, the total and the calculator's name is sent
to the site owner's Wix dashboard and Wix Owner app. If the site owner enters notification email addresses (up to five,
their own), each request — contact details, answers and price breakdown — is emailed to those addresses through
Wix's email service, with replies going to the visitor. If the site owner enters a webhook address, each request is
also sent to that address; the site owner chooses that service and is responsible for it.

**Online payment (only if the site owner turns it on, Premium):** after a request is sent, the thank-you screen and the
visitor's copy of the estimate show a button to the site owner's own payment page (their PayPal.me page or another
link the site owner entered), with the amount the site owner chose (the full estimate, a percentage or a fixed sum).
The page opens only if the visitor clicks it; its address carries the amount and currency, nothing about the visitor.
The request stores the amount the visitor was asked to pay, and the webhook (if set) receives it. The app does not
take, process or see the payment.

**Usage counts:** anonymous counters per calculator and day (views, starts, prices shown, requests sent and the sum
of quoted totals). They contain no personal data.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the calculator for faster loading and
to count a visit only once per session; it is cleared when the tab is closed. In the site owner's dashboard, `localStorage` remembers the chosen "no reply after" number of days, whether the offer to translate a calculator was declined, whether the sample content was already added and whether a short review request was already shown and when a note about the Premium plan was last shown or closed (dates only). From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. If the site itself already uses Google Tag Manager, Google Analytics or a Meta Pixel, the calculator
passes them events about its own use (started, price shown, request sent) inside the visitor's browser; it loads
none of these services itself, and the site owner's settings for them apply. The optional webhook (section 3) sends
data to the service the site owner chose. The app takes no payments: the optional payment button (section 3) only opens the site owner's own payment page, whose provider the site owner chose and is responsible for. The dashboard's server reads one public file on our website (beliaevdm.github.io) to learn the newest version of the app; it sends nothing about the site or its owner.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Calculators, requests and counters stay in the site's Wix collections until the site owner deletes them. Requests
can be deleted in the Requests tab of the app dashboard (this also deletes their attached files from the Media
Manager for good) or in the site's CMS (files then stay in the "Quote requests" folder until the owner deletes them);
files attached to a request that was never sent stay in that folder until the site owner deletes them; deleting a calculator does not delete the
requests it collected. Contacts added to Wix Contacts are managed there by the site owner.
