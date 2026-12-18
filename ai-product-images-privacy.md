---
layout: privacy
title: "Privacy Policy — AI Product Images & Photos"
app: "AI Product Images & Photos"
updated: 18 December 2026
changes:
  - "18 December 2026 — the anonymous counts and the help form start on 28 December 2026 (not 27 December), so that they come a full 14 days after they were announced here on 14 December."
  - "14 December 2026 — from 27 December 2026 the site owner's dashboard sends anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps, announced this on 12 December 2026). Visitors' information is not affected."
  - "12 December 2026 — first version."
---
## 3. Information the app processes

**Store data the app reads:** the store's products (name, photos, categories, whether a product is hidden), only so
the site owner can pick a product and a photo in the dashboard.

**What the app changes in the store:** when the site owner clicks "Add to product" (or runs a bulk run), the finished
image is uploaded to the site's own Media Manager (folder "AI Product Photos") and added to that product as its last
photo; the product's existing photos are never replaced. "Remove from product" in History takes that photo off the
product again.

**Photos:** the background of a product photo is removed **on the site owner's own computer**, in the browser. The
photo is not sent to us or to any AI service for that. Only the finished image is uploaded, to the site's Media
Manager, when the owner adds it to a product (a download stays on the owner's computer).

**AI backdrops:** when the site owner makes an AI scene backdrop, the scene description — the chosen scene preset and
any words the owner typed — is sent through Wix's AI models API and billed to the site's own Wix AI credits; the
image model behind it is run by Runware, and the backdrop image is loaded from Runware's image server into the
owner's browser. Product photos are never sent with it: the backdrop is made empty, and the product is placed on it
in the browser.

**Stored by the app** (in the site's Wix collections): the site owner's settings (the last look and saved styles);
a history row for every finished image of the month (product id and name, the look, the Media Manager file id, the
time, and whether it is added, downloaded or removed), which also counts the Free plan's monthly images; and, for each
AI backdrop request, its time and how many backdrops it asked for (an hourly limit that protects the site's AI
credits).

**Visitors:** the app has no part on the live site and processes **no data about site visitors**.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the site owner's browser, the dashboard keeps: in Cache Storage, the
background-removal model and its runtime files (so they are downloaded once); in `sessionStorage`, the list of a bulk
run in progress (so a reload can resume it); in `localStorage`, whether a review request and an upgrade note were
already shown. A browser setting `shotwise-debug` only turns on timing lines in the console, for support. From 28 December 2026 the dashboard also keeps in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no analytics, tracking or advertising services**. The site owner's browser downloads the
background-removal model (BiRefNet, open source) from **Hugging Face** and the ONNX Runtime files from **jsDelivr**,
each checked against a fixed checksum; these downloads carry no store data. AI backdrops are made through **Wix's AI
models API** (run by **Runware**) as described above. Everything else stays inside Wix.

**Our own server (from 28 December 2026):** the site owner's dashboard sends anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. Nothing is sent from visitors' browsers.

## 6. How long data is kept, and how to delete it

Settings, saved styles, history rows and the AI request rows stay with the site's data until the app is removed
(only the last hour of AI request rows is counted). Images the app added stay in the site's Media Manager and on the products until the site owner
removes them (History → "Remove from product", or the product page and the Media Manager). The model files in the
browser stay until the owner clears the site's browser data.
