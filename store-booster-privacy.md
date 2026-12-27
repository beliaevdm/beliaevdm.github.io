---
layout: privacy
title: "Privacy Policy — Trust Badges BOGO & Bundles"
app: "Trust Badges BOGO & Bundles"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "26 December 2026 — the app is now called Trust Badges BOGO & Bundles (its dashboard still says Shopwise). What it reads, keeps and sends did not change."
  - "20 December 2026 — announced 14 days ahead: from 3 January 2027 the site owner's dashboard sends anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps). Visitors' data is not affected."
  - "5 December 2026 — version 1.28: the visitor's browser keeps a copy of the store's Shopwise settings and of the offers of the last 12 products the visitor opened, so a repeat view shows them at once; nothing new is sent to or stored by the app."
  - "4 December 2026 — version 2.3: Buy X get Y offers and the free gift for a cart amount (the ids of the products in a visitor's cart and how many of each go with the request for the cart's offers; they are not stored). Version 2.2: on multilingual sites the page's language code goes with the app's requests."
  - "3 December 2026 — version 2.1: recently viewed products (kept in the visitor's browser), the tab reminder, the results report of what Shopwise brought in (order totals and discounts), the store language for first-run texts."
  - "3 December 2026 — version 2.0: the thank-you page offer (reads which products an order contains), the \"sold recently\" line, the delivery date settings."
  - "3 December 2026 — first version."
---
## 3. Information the app processes

**What the site owner enters:** which modules are on, their texts and colours, discount steps, bundles, Buy X get Y
offers, the free gift for a cart amount, picked products, the promo messages, coupon codes and links, the delivery settings (time zone, shipping days, cutoff, closed
dates), the thank-you message and code, the look settings, and the store language. Stored in the site's Wix collections. The
app creates the store's automatic discounts (volume discounts, bundle discounts, Buy X get Y offers, the cart-goal discount and free gift) in the
site's own Wix discounts and records their ids with the settings.

**Store data the app reads:** products (name, price, picture, options, stock and visibility), the store's automatic
discounts (to show a sale timer only for a real running discount), the visitor's own current cart (to show the
free-shipping goal and offers, and — with the tab reminder on — how many items it holds; read in the visitor's
browser), the site's language (so first-run texts match the store; on a multilingual site the language code of the page being viewed goes with the app's requests, so fixed words match the page), and — only when the site owner turns on recent-sales pop-ups or the "sold recently"
line — the store's recent paid orders.
From these orders the app uses only the products bought (for "sold recently": only how many of a product were sold),
the time (rounded down to 10 minutes), and, if the owner turns them on, the buyer's **first name** and **city**. These are shown to other visitors in the pop-up and kept
in the app's server memory for a few minutes; the app never stores orders and never shows a surname, email address,
street or order number. On the store's Thank You page, when the site owner turns on the thank-you offer, the app reads which products the just-placed order contains, only to recommend other products; nothing else of that order is used, and the product list is kept in server memory for a few minutes.

**Results report:** for the site owner's results report, the app reads the store's paid orders of the last 30 days: only their totals,
currency, the automatic discounts and coupon codes applied, and the amounts saved. It counts them (orders that used a
Shopwise discount or the thank-you coupon) and shows the sums to the site owner; it does not store orders or any
buyer details.

**Visitors:** the app collects **no personal data from visitors**. Adding a product to the cart through a Shopwise
button goes straight into the visitor's Wix cart. With "Recently viewed" on, the ids of the last products a visitor
opened are kept in their own browser and sent with the product page request so the app can show those products; the
app does not store them or link them to anyone. When the side cart shows offers (cart upsell, an earned Buy X get
Y offer or the free gift), the ids of the products in the visitor's cart and how many of each go with that request,
only to pick the offers; the app does not store them or link them to anyone.

**Usage counts:** to show the site owner a results page, the app stores anonymous rows of "added to cart through
module X (product id), day" and "this surface was shown, day". Requests to the counter are limited per network
address in server memory; the address is never stored.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser, `sessionStorage` keeps for the current browser session
a copy of the app's settings and of each product's offers (so pages show them at once), whether the visitor closed
the promo bar, and how many sale pop-ups were already shown or whether they were closed. `localStorage` keeps one
flag per surface and day ("shown today"), so each browser is counted at most once a day, and — with "Recently viewed"
on — the ids of the last 12 products the visitor opened in this store. `localStorage` also keeps a copy of the app's
settings for this store and of the offers of the last 12 products the visitor opened: a repeat view shows them at
once, and each copy is used for at most an hour and is replaced by the store's fresh answer on every view. These
copies hold only what the store shows to every visitor. The tab reminder changes only the browser
tab's title while the visitor is on another tab and stores nothing. In the site owner's
dashboard, `localStorage` remembers whether a short review request for this app was already shown. From 3 January 2027 the dashboard also keeps in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

**Our own server (from 3 January 2027):** the site owner's dashboard sends anonymous counts, and the dashboard's help
form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described
in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

The app uses **no analytics, tracking or advertising services** of its own and sends no visitor or store data outside Wix. Product
pictures are shown from Wix's image servers. Discounts are applied by the store's own checkout.

## 6. How long data is kept, and how to delete it

Settings and the usage counts stay with the site's data until the app is removed. Turning a module off deletes the
store discounts Shopwise created for it. Discounts created by Shopwise are listed in the store's own Discounts page,
where the site owner can also delete or turn them off at any time; Shopwise then no longer offers them to shoppers.
Wix keeps an app's automatic discounts after the app is removed, so turn the discount modules off before uninstalling,
or delete any left over in the store's Discounts page. Recent-sales
data and order totals are never stored by the app. Browser storage is cleared when the visitor closes the tab (session copies) or clears
the site's data (recently viewed ids, daily flags, the copies of settings and offers).
