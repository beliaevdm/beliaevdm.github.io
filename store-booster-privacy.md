---
layout: privacy
title: "Privacy Policy — Shopwise: Upsell & Bundles"
app: "Shopwise: Upsell & Bundles"
updated: 3 December 2026
changes:
  - "3 December 2026 — version 2.0: the thank-you page offer (reads which products an order contains), the \"sold recently\" line, the delivery date settings."
  - "3 December 2026 — first version."
---
## 3. Information the app processes

**What the site owner enters:** which modules are on, their texts and colours, discount steps, bundles, picked
products, the promo messages, coupon codes and links, the delivery settings (time zone, shipping days, cutoff, closed
dates), the thank-you message and code, the look settings, and the store language. Stored in the site's Wix collections. The
app creates the store's automatic discounts (volume discounts, bundle discounts, the cart-goal discount) in the
site's own Wix discounts and records their ids with the settings.

**Store data the app reads:** products (name, price, picture, options, stock and visibility), the store's automatic
discounts (to show a sale timer only for a real running discount), the visitor's own current cart (to show the
free-shipping goal and offers), and — only when the site owner turns on recent-sales pop-ups or the "sold recently"
line — the store's recent paid orders.
From these orders the app uses only the products bought (for "sold recently": only how many of a product were sold),
the time (rounded down to 10 minutes), and, if the owner turns them on, the buyer's **first name** and **city**. These are shown to other visitors in the pop-up and kept
in the app's server memory for a few minutes; the app never stores orders and never shows a surname, email address,
street or order number. On the store's Thank You page, when the site owner turns on the thank-you offer, the app reads which products the just-placed order contains, only to recommend other products; nothing else of that order is used, and the product list is kept in server memory for a few minutes.

**Visitors:** the app collects **no personal data from visitors**. Adding a product to the cart through a Shopwise
button goes straight into the visitor's Wix cart.

**Usage counts:** to show the site owner a results page, the app stores anonymous rows of "added to cart through
module X (product id), day" and "this surface was shown, day". Requests to the counter are limited per network
address in server memory; the address is never stored.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser, `sessionStorage` keeps for the current browser session
a copy of the app's settings and of each product's offers (so pages show them at once), whether the visitor closed
the promo bar, and how many sale pop-ups were already shown or whether they were closed. `localStorage` keeps one
flag per surface and day ("shown today"), so each browser is counted at most once a day. In the site owner's
dashboard, `localStorage` remembers whether a short review request for this app was already shown.

## 5. Third-party services

The app uses **no analytics, tracking or advertising services** of its own and sends no data outside Wix. Product
pictures are shown from Wix's image servers. Discounts are applied by the store's own checkout.

## 6. How long data is kept, and how to delete it

Settings and the usage counts stay with the site's data until the app is removed. Turning a module off deletes the
store discounts Shopwise created for it. Discounts created by Shopwise are listed in the store's own Discounts page,
where the site owner can also delete or turn them off at any time; Shopwise then no longer offers them to shoppers. Recent-sales
data is never stored by the app. Browser storage is cleared when the visitor closes the tab (session copies) or clears
the site's data.
