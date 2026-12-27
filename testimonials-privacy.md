---
layout: privacy
title: "Privacy Policy — Testimonials Wall & Slider"
app: "Testimonials Wall & Slider"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "23 December 2026 — named what the new version keeps for the site owner: a video link and a highlighted phrase of a testimonial, and a note in the dashboard that the first-steps card was closed. Said how “Copy reviews with an AI chat” works: the app sends nothing to any AI service. Visitors' information is not affected."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "31 October 2026 — the spam-limit hash is now made with a server-side secret key; before, it was an unkeyed hash of the network address, the wall and the date, which could be matched by trying every possible address."
  - "31 October 2026 — rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**Testimonials added by the site owner:** customer name, role, company, text, rating, date, source and link, photo
link, video link, a highlighted phrase and tags, typed in or imported by the site owner. The site owner is responsible for having each customer's
permission to publish them.

**“Copy reviews with an AI chat”:** the app writes a request text that the site owner copies, by hand, into an AI chat of
their own choice, and reads the answer the site owner pastes back. The app itself sends nothing to any AI service; what the
site owner puts into a chat is covered by that chat's own policy.

**Wall settings:** layout, theme, colours, filters, texts and collect-form options.

**Testimonials sent by visitors (only if the site owner turns on the collect form):** the name, the text and, if the
site owner asks for them, a star rating, a role or company and an email address. A submission is shown on the site
only after the site owner approves it. The **email address is never shown on the site**; only the site owner sees it
in the dashboard. The site owner is notified of new submissions through Wix notifications.

**Spam protection:** to limit how many testimonials one network can send per day, the app stores a keyed one-way hash
of the sender's network address, the wall and the date, made with a secret key that exists only on the app's
server. The address itself is not stored; the hash cannot be recomputed without the key or linked across days or
walls. Submissions made before 31 October 2026 carry the earlier unkeyed hash.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the wall's published testimonials for
faster loading; it is cleared when the tab is closed. In the site owner's dashboard, `localStorage` remembers whether the sample content was already added, whether the first-steps card was closed and whether a short review request was already shown. From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. From visitors' browsers it loads only the photos the site owner chose (normally from Wix media); a
review link opens only when a visitor clicks it.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Testimonials, submissions and walls stay in the site's Wix collections until the site owner deletes them in the app
dashboard or in the site's CMS. Removing a wall or the widget does not delete testimonials.
