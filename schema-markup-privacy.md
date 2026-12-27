---
layout: privacy
title: "Privacy Policy — Schema Markup Structured Data"
app: "Schema Markup Structured Data"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's dashboard can tell our own server that it failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies). Visitors' information is not affected."
  - "27 December 2026 — the app is now called Schema Markup Structured Data; changes the site owner has not published yet are kept in the owner's own browser (section 4); section 3 says that publishing also reads the site's own pages. Visitors' information is not affected."
  - "18 December 2026 — announced 15 days ahead: from 2 January 2027 the site owner's dashboard sends anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps). Visitors' information is not affected."
  - "23 November 2026 — first version."
---
## 3. Information the app processes

**What the site owner enters:** the business details for search engines (kind of business, name, description, logo
and photo links, phone, email, address, opening hours, social profile links, branches, return policy) and the blocks
added to pages (for example an FAQ, an event or a product). They are stored in the site's Wix collections, together
with a history of earlier versions. The form is first filled in from the site's business info in Wix; nothing is
written to the site until the owner presses Publish. The app reads the site's plan from Wix to know which features
are included.

**What the app writes to the site:** the published details become structured data (JSON-LD) in the SEO settings of
the site's pages, where search engines read them. These are public by design: the owner chooses what to publish. To
avoid duplicate data the app reads the site's page list and SEO settings, and reads the site's own published pages
the way a search engine sees them (when the owner publishes, and on the Check tab).

**Visitors:** the app collects **no data from visitors**. Nothing of the app runs in visitors' browsers; the markup is
part of the page as the site serves it.

## 4. Cookies and browser storage

The app **does not set any cookies** and stores nothing in visitors' browsers. In the site owner's dashboard,
`localStorage` remembers whether a short review request was already shown and which first steps the owner has done, and
keeps the changes the owner has not published yet (business details and page blocks), so they are not lost when the
page is closed. They stay in that browser until they are published or discarded, and are not sent anywhere before
the owner publishes. From 2 January 2027 the dashboard also keeps in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no analytics, tracking or advertising services** and loads no outside fonts; apart from our own server described below, it contacts no outside service of its own. The markup uses the
public schema.org vocabulary. Links in the dashboard open Google's Rich Results Test and the Schema.org validator in
a new window for the page the owner picks; the app itself sends nothing to them. Other links lead to the app's page
on the Wix App Market.

**Our own server (from 2 January 2027):** the site owner's dashboard sends anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's dashboard can also send this server an anonymous signal when it fails: the app's name, its version and the kind of error (section 7). Nothing is sent from visitors' browsers.

## 6. How long data is kept, and how to delete it

The details and blocks stay until the site owner changes or removes them in the app's dashboard. "Remove all markup"
takes everything the app added off the site's pages. Markup already published stays in the pages' SEO settings if the
app is uninstalled without removing it first, because the app then has no access to the site; the owner can remove
it in each page's SEO settings or by installing the app again and pressing "Remove all markup".
