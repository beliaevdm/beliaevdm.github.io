---
layout: privacy
title: "Privacy Policy — Quiz Maker: Trivia Quizzes"
app: "Quiz Maker: Trivia Quizzes"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "19 December 2026 — announced 14 days ahead: from 3 January 2027 each new lead also keeps how the visitor reached the quiz: the page address (without its query), campaign tags (UTM), the referring site's name and whether the visit came from an ad click. The site owner sees it on the Business plan."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "9 December 2026 — the site owner's dashboard also keeps in `localStorage` the dates when a note about the Premium plan was last shown or closed, so it is not shown too often (no visitor data, nothing is sent to us)."
  - "4 December 2026 — the number of lead forms one visitor can send in a short time is now limited; for this the visitor's network address is used in the server's memory for a short time and is not stored."
  - "3 December 2026 — the anonymous usage counts now also record how far into a quiz visitors get and how often each answer is chosen."
  - "31 October 2026 — rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**Quizzes (entered by the site owner):** questions, answers, results, images, texts, appearance settings and,
optionally, a webhook address. Stored in the site's Wix collections.

**Playing a quiz:** the visitor's answers are processed in their browser to show the result. When a new question
is shown, the app's server is told only its position in the play (for example "question 3"), and when the visitor
finishes, the answers are sent; both only update anonymous counters and are not stored with any identifier.

**Leads (only if the site owner turns on the lead form):** the name and email address the visitor typed (only the
fields the site owner asks for), the visitor's answers and result, which the app's server calculates from the quiz.
From 3 January 2027 a lead also keeps how the visitor reached the quiz: the address of the page the quiz is on
(without its query part), campaign tags in that address (`utm_source`, `utm_medium`, `utm_campaign`, `utm_term`,
`utm_content`), the host name of the site that sent the visitor, and whether the address carried an ad click ID
(only which network — Google, Meta, Microsoft or TikTok — never the ID itself). It is shown to the site owner on
the Business plan. The visitor's network address is used only in the server's
memory for a short time to limit repeated submissions; it is not stored.

**Contacts:** the app adds the visitor's name and email address to the site owner's Wix Contacts so the lead
appears with the owner's other customers.

**Webhooks (only if the site owner enters a webhook address):** each lead is also sent to that address; the site
owner chooses that service and is responsible for it.

**Usage counts:** anonymous counters per quiz and day (views, starts, completions, how many plays reached each question, how often each result was
reached, how often each answer was chosen and how often each question was answered correctly). They contain no
personal data.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the quiz for faster loading and to
count a view only once per session; it is cleared when the tab is closed. In the site owner's dashboard, `localStorage` remembers whether the sample content was already added and whether a short review request was already shown and when a note about the Premium plan was last shown or closed (dates only). From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. Images in a quiz load from the addresses the site owner chose. Share buttons are plain links to
Facebook, X and WhatsApp that open only when a visitor clicks them. If the site itself already uses Google Tag
Manager, Google Analytics or a Meta Pixel, the quiz passes them events about its own use inside the visitor's
browser; it loads none of these services itself.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Quizzes, leads and counters stay in the site's Wix collections until the site owner deletes them. Leads can be
deleted in the Leads tab of the app dashboard or in the site's CMS; deleting a quiz does not delete the leads it collected.
Contacts added to Wix Contacts are managed there by the site owner.
