---
layout: privacy
title: "Privacy Policy — Pie Chart, Bar Chart & Graphs"
app: "Pie Chart, Bar Chart & Graphs"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "22 December 2026 — first version."
---
## 3. Information the app processes

**What the site owner enters:** charts — a name only the owner sees, the table of numbers with its headings and labels,
the chart type, titles, texts, colours and other design settings, and whether a chart is live or a draft. They are
stored in the site's Wix collections. On the page, each chart element keeps which chart it shows in the element's
settings. The app reads the site's plan from Wix to know which features are included, and remembers in its collections
that the first-run example chart was already created.

**CMS collections of the site:** if the site owner connects a chart to one of the site's collections, the app reads
the names of the site's collections and their fields, and then the items of the chosen collection. It only reads:
nothing in the collection is changed. It stores, and visitors receive, the labels and numbers of the chart that come
out of the fields the owner chose, and nothing else of the items. If the chosen fields hold personal data
(for example names as labels), these become visible on the page: the owner decides whether they may be public, and the
dashboard says so when visitors cannot open the collection themselves. With automatic updates the app reads the
collection again every hour or every day, when a visitor opens a page with the chart.

**Visitors:** the app collects **no personal data from visitors**. Visitors only see the chart; nothing a visitor
does — pointing at a value, opening the table of numbers or downloading the chart — is counted, stored or sent to us
or anyone else. The downloaded image and data file are made in the visitor's own browser.

**Usage counts:** from 27 December 2026, anonymous counts from the site owner's dashboard and the settings panel in
the editor (section 5); none from visitors.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it keeps a copy of the live chart in `sessionStorage`
(keys starting with `cgc-chart-v1-`), so the chart appears at once on the next page of the same visit; the browser
deletes it when the tab is closed. In the site owner's dashboard and in the settings panel in the editor,
`localStorage` remembers whether a short review request was already shown. From 27 December 2026 they also keep in
`localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services** and loads no outside fonts, pictures or
chart libraries from other servers. Links in the dashboard lead to the app's page on the Wix App Market.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send
anonymous counts, and the dashboard's help form sends the email address and message the owner types, to a server we
run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Charts, with the numbers read from a collection, stay until the site owner deletes them in the app's dashboard (or in
the site's CMS). Deleting a chart removes it from every page that showed it; removing a chart element from a page
keeps the chart in the dashboard. The connected collection itself is never changed or deleted by the app. When an item
is deleted from the collection, its number leaves the chart with the next update. Uninstalling the app stops the
charts from showing; a site owner who wants the charts gone first deletes them in the dashboard. A visitor can delete
the stored copy at any time by closing the tab or clearing the site's data in their browser.
