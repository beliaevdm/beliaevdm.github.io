---
layout: privacy
title: "Privacy Policy — Property Listings & Search"
app: "Property Listings & Search"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "23 December 2026 — a property page can have a “Show map” button (only for properties the site owner gave a position on the map): the map comes from OpenStreetMap and is loaded only when a visitor presses the button. In the dashboard, “Find on the map” sends the typed property address to OpenStreetMap's search, only when the site owner presses it. A link to the site owner's own booking page can be added. Nothing else changes for visitors."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "31 October 2026 — the spam-limit hash is now made with a server-side secret key; before, it was an unkeyed hash of the network address, the board and the date, which could be matched by trying every possible address."
  - "31 October 2026 — rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**Properties added by the site owner:** title, reference, status, type, price, address, location, position on the map, rooms, areas,
features, description, photo links, video and tour links, tags and facts, typed in or imported by the site owner.

**Board settings:** layout, theme, colours, filters, texts, and the phone, WhatsApp number, email address and
booking-page link the site owner chooses to show.

**Enquiries sent by visitors (only if the site owner keeps the enquiry form on):** the visitor's name, email address,
message, the property it is about and, if the site owner asks for it, a phone number. Enquiries are **never shown on
the site**; only the site owner sees them in the dashboard. The site owner is notified of each new enquiry through
Wix notifications.

**Spam protection:** to limit how many enquiries one network can send per day, the app stores a keyed one-way hash
of the sender's network address, the board and the date, made with a secret key that exists only on the app's
server. The address itself is not stored; the hash cannot be recomputed without the key or linked across days or
boards. Submissions made before 31 October 2026 carry the earlier unkeyed hash.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the board's published properties for
faster loading; it is cleared when the tab is closed. In the site owner's dashboard, `localStorage` remembers whether a short review request was already shown. From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. When a board opens, visitors' browsers load only the photos the site owner chose
(normally from Wix media). Google Maps, WhatsApp, video, virtual-tour and booking pages open only when a visitor clicks the
matching link and are then governed by those services' own policies.

**OpenStreetMap (only on request):** when a visitor presses “Show map” on a property page, the visitor's browser loads a map
from openstreetmap.org, which then receives the visitor's network address and the position of the property, as any website
opened in a browser does ([OpenStreetMap Foundation privacy policy](https://osmfoundation.org/wiki/Privacy_Policy)). Without that press nothing is loaded from
OpenStreetMap. In the dashboard, when the site owner presses “Find on the map”, the owner's browser sends the address and town typed for that property to
OpenStreetMap's search service (nominatim.openstreetmap.org).

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Properties, boards and enquiries stay in the site's Wix collections until the site owner deletes them in the app
dashboard or in the site's CMS. Removing a board or the widget does not delete properties or enquiries.
