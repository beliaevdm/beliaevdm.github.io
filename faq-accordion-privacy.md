---
layout: privacy
title: "Privacy Policy — FAQ Accordion & Help Center"
app: "FAQ Accordion & Help Center"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "22 December 2026 — the site owner can put a YouTube or Vimeo video in an answer. Nothing is loaded from YouTube or Vimeo until the visitor presses Play. The dashboard also writes a request the site owner can copy into an AI chat of their choice; the app itself sends nothing to any AI service."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "9 December 2026 — the site owner's dashboard also keeps in `localStorage` the dates when a note about the Premium plan was last shown or closed, so it is not shown too often (no visitor data, nothing is sent to us)."
  - "3 December 2026 — two features the site owner can switch on (both off by default): an “Ask us” form, where a visitor can send a question the FAQ does not answer and, if they wish, an email address for the reply (kept in the site's own collection, shown only to the site owner, removed when the owner deletes it or 120 days after it is handled); and “Was this helpful? Yes / No” under answers, counted anonymously like the other FAQ Insights."
  - "2 December 2026 — FAQ Insights: the app counts which questions visitors open and which searches find no answer, stored in the site's own collection without any visitor identifier and removed after 120 days; search words that look like an email address, a phone or other long number, or a web address are never stored."
  - "13 November 2026 — the visitor's browser also keeps the site owner's two error-message texts in `localStorage` (no visitor data)."
  - "31 October 2026 — rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**FAQs added by the site owner:** questions, answers and categories typed, pasted or imported, and the FAQ's
settings (layout, theme, colours and texts). The FAQ's name is visible only to the site owner.

**Visitors:** unless the site owner switches on the “Ask us” form (below), the app collects **no personal data from
visitors**. To show the site owner which questions are useful (FAQ Insights), the widget records anonymous events in the
site's own Wix collection: a question was opened (which FAQ, which question, when), a search in the FAQ found no answer
(which FAQ, the search words, when) and — only if the site owner switches on “Was this helpful?” — a visitor answered
Yes or No under an answer (which FAQ, which question, the answer, when). No name, account, IP address, device, location, page address or other identifier of the visitor is
stored, so an event cannot be traced back to a person. Search words are lower-cased and cut to 60
characters; words that look like an email address, a phone, order or card number (5 or more digits) or a web address
are dropped and never stored. Visits by the site owner in the Editor or Preview are not recorded.

**Visitor questions (only if the site owner switches on the “Ask us” form, Premium; off by default):** the question
the visitor types, the email address they may add so the site owner can reply (optional), which FAQ it was sent from,
when, and whether the site owner has answered or dismissed it. Stored in the site's own Wix collection and shown only to
the site owner in the app's dashboard; the site owner may reply by email from their own mail program and may add the
question, without the email, to the FAQ. The visitor's network address is used only in the server's memory for a short
time to limit repeated submissions; it is not stored. No notification or message is sent by the app.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the FAQ for faster loading; it is
cleared when the tab is closed. `localStorage` keeps the site owner's own "could not be loaded" and "Try again" texts, so a
visitor sees them in the site's language if the FAQ ever fails to load; it holds no information about the visitor. "Copy link" writes a link to the clipboard only when the visitor clicks it.
In the site owner's dashboard, `localStorage` remembers whether a short review request was already shown and when a note about the Premium plan was last shown or closed (dates only). From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services** — FAQ Insights are counted by the app itself and stored
only in the site's own collection; they are shown only to the site owner. From visitors' browsers it loads only images the site owner puts in answers; links open only when a
visitor clicks them.

**Videos in answers (only if the site owner adds one):** the visitor first sees a plain Play button, and until they press it
nothing is requested from the video service. After Play, the visitor's browser loads the player directly from YouTube
(its `youtube-nocookie.com` address) or Vimeo (with its "do not track" setting), and that service receives the visitor's network address and
may use its own cookies or storage under its own privacy policy ([Google](https://policies.google.com/privacy),
[Vimeo](https://vimeo.com/privacy)).

**AI chat (dashboard only):** the app writes a request from what the site owner typed about their business. The site
owner copies it into an AI chat of their choice and pastes the answer back. The app sends nothing to an AI service.

The widget adds FAQ structured data (schema.org) so that search engines can read the questions
and answers already shown on the page.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

FAQs stay in the site's Wix collections until the site owner deletes them in the app dashboard or in the site's CMS. Removing
the widget from a page does not delete the FAQ. FAQ Insights events (including Yes / No answers) are removed automatically after 120 days; the site
owner can delete them at any time in the site's CMS (collection "FAQ insights"). Visitor questions (with the email, if
one was given) stay until the site owner deletes them in the app's dashboard or the site's CMS (collection "FAQ visitor questions"), and are removed
automatically 120 days after the site owner answers or dismisses them. A visitor who wants their question or email
removed can ask the site owner.
