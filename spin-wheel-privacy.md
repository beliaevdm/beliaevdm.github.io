---
layout: privacy
title: "Privacy Policy — Spin Wheel & Spin to Win Popup"
app: "Spin Wheel & Spin to Win Popup"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "25 December 2026 — the app has a new name (it was Spin Wheel & Coupons: Spinwise); section 3 now says that the site owner can create the wheel's coupon codes with one press and that the app checks typed codes in the site's Wix coupons. No visitor information is involved."
  - "18 December 2026 — announced 15 days ahead: from 2 January 2027 the site owner's dashboard sends anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps). Visitors' information is not affected."
  - "8 December 2026 — first version."
---
## 3. Information the app processes

**Wheels (entered by the site owner):** wheel names, slice labels and chances, prizes, coupon codes, texts, design
settings, page, device and date rules. Stored in the site's Wix collection. The copy the site shows to visitors leaves
out the wheel's name, the chances and the codes: the server picks the prize and sends a visitor only their own result.

**Spins (sent by visitors):** the email address, the name (only if the wheel asks for it), whether the consent box was
ticked, the prize and its code, the code's end date, the address of the page and the language of the spin, the
visitor's time zone offset (so a code's end date is shown in their local time), a random token of the page view (so a
retried request is not stored twice) and the time. Stored in the site's Wix collection and shown only to the site
owner in the app dashboard, where they can be exported as CSV. One email spins a wheel once per round.

**Unique codes (Premium):** for a winner of a slice set to "a unique code", the app creates a single-use coupon in the
site's own Wix coupons, named after the slice; it holds no visitor data.

**Coupon codes of the wheel:** when the site owner presses the button for it, the app creates coupons in the site's own Wix
coupons, and it looks up there whether a code typed by the owner exists and is still active. No visitor data is involved.

**Statistics:** one row per wheel opening with the wheel and the time, used for totals in the dashboard and deleted
after 120 days. These rows hold no visitor data.

**Abuse protection:** to limit how many spins one network can send in a minute and an hour, the app's server keeps the
visitor's network address in memory for up to an hour. It is never written to storage.

**Emails:** depending on the site owner's setting, the owner receives an email for each new spin or a daily summary
with the visitors' email addresses, names, prizes and codes. On a Premium plan, a winner whose prize has a code
receives an email with the prize and the code. All emails are sent through Wix's email service.

**Contacts (Premium):** on a Premium plan, the email address and name of a visitor who ticked the consent box (or of
every visitor when the wheel shows no consent box) are added to the site owner's Wix Contacts.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `localStorage` (keys starting with `sw:`) to
remember, for each wheel, its round, when it last opened by itself and the visitor's result (the prize, its code and
end date), so the wheel follows the owner's "how often" setting and the gift button can show the prize again; and
`sessionStorage` (keys starting with `sw-s:`) to open a wheel by itself at most once per visit. These keys never hold
the email or name. In the site owner's dashboard, `localStorage` remembers whether a short review request was already
shown. From 2 January 2027 the dashboard also keeps in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no analytics, tracking or advertising services** and, apart from our own server described below, contacts no outside service of its own: wheels,
spins, coupons, statistics, emails and contacts all stay with Wix's own services described above. On the app's own
demo pages only, a demo panel script is loaded from this website (beliaevdm.github.io); it sends and stores nothing.

**Our own server (from 2 January 2027):** the site owner's dashboard sends anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Wheels and spins stay in the site's Wix collections until the site owner deletes them; opening statistics are deleted
after 120 days. Spins can be deleted in the Leads tab of the app dashboard; deleting a wheel keeps its spins. Coupons
created for winners and contacts added to Wix Contacts are managed there by the site owner. A visitor can clear the
browser storage above at any time through the browser's site data settings; a cleared memory only means a wheel may
open again, while one spin per email still holds. Visitors who want their spin removed can ask the site owner, who can
delete it in the dashboard.
