---
layout: privacy
title: "Privacy Policy — Product Reviews Star Rating"
app: "Product Reviews Star Rating"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "26 December 2026 — the app is now called Product Reviews Star Rating (before: Ratewell). A site owner can also ask people who bought in the last 14, 30 or 60 days for a review, and photos of imported reviews are copied to the owner's own site (section 3)."
  - "18 December 2026 — photos a visitor uploaded but never sent with a review are now deleted after about a day (section 6). Announced 15 days ahead: from 2 January 2027 the site owner's dashboard and the settings panels in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps). Visitors' data is not otherwise affected."
  - "2 December 2026 — first version."
---
## 3. Information the app processes

**What the site owner enters:** design and text settings, moderation choices, review-request email texts, public
replies to reviews, and reviews imported from a CSV file. Stored in the site's Wix collections. When the file has links
to review photos, Wix copies these photos from the addresses in the file into the site's Wix Media Manager.

**Visitors who write a review:** star rating, optional title, review text, name, email address and up to five
photos. The review, the name and the email are stored in the site's Wix collections; photos are stored in the site's
Wix Media Manager (folder "Product reviews") and are public once the review is shown. Visitors see the name shortened
to the first name and the first letter of the last name; **the email address is never shown publicly** — only the
site owner sees it in the dashboard and in a CSV export. The owner can be told about each new review through a Wix
dashboard notification (no review text or email in it beyond the name, product and rating).

**Network address:** to limit spam, the app stores a keyed one-way code (HMAC-SHA-256 with the site's own secret) of
the visitor's network address and the day, next to each review and each photo upload. The address itself is never
stored, and the code cannot be turned back into it or linked across days.

**Buyers (review-request emails, Premium):** when the site owner turns review requests on, the app reads the store's
orders placed after that moment (order number, buyer email and first name, the products bought, payment and delivery
status). If the owner chooses to ask past buyers too, it also reads the orders of the last 14, 30 or 60 days before that
choice; before the choice the dashboard only shows the owner how many buyers that would be. The app keeps a log of each request: order number, email, first name, products and what was sent. The email is
sent by Wix through the site's email service and counts toward the site's email quota; its links are signed so that
only that buyer's review gets the "Verified buyer" badge. A buyer who unsubscribes is kept on an opt-out list as a
keyed one-way code of the email address only.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser, `sessionStorage` keeps a copy of the product's review
summary and first page of reviews for the current browser session, so the page shows them at once on the next visit
in that session. In the site owner's dashboard, `localStorage` remembers whether a short review request for this app
was already shown. From 2 January 2027 the dashboard and the editor's settings panels also keep in `localStorage` which
anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

**Our own server (from 2 January 2027):** the site owner's dashboard and the settings panels in the editor send anonymous
counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent
and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

The app uses **no analytics, tracking or advertising services** of its own and sends no visitor data outside Wix. Photos are
uploaded from the visitor's browser straight to the site's Wix Media Manager and shown from Wix's image servers.
Review-request emails and owner notifications are sent by Wix.

## 6. How long data is kept, and how to delete it

Reviews, replies and photos stay until the site owner deletes them in the app's dashboard (Reviews tab); deleting a
review also deletes its photos for good, unless another review shows the same photo. A photo uploaded but never sent
with a review is deleted after about a day. Changing plans never deletes or
hides reviews. The review-request log and the opt-out list stay with the site's data until the app is removed; the
spam-limit codes of photo uploads are cleared the next day. A visitor who wants their review removed can ask the site
owner, who can delete it at once. The site owner can export every review to a CSV file at any time, for example
before removing the app.
