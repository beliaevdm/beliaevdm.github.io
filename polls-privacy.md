---
layout: privacy
title: "Privacy Policy — Poll Maker: Voting & Ratings"
app: "Poll Maker: Voting & Ratings"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "23 December 2026 — described the choice \"one vote per browser\" (for people who share one network), what the visitor's browser keeps for the visit when the answer to a vote was lost, and what the dashboard remembers for the presenter screen. No new information is collected or sent."
  - "19 December 2026 — announced 14 days ahead: from 3 January 2027, on sites with the Business plan, (1) a members-only poll can keep the member who voted with each vote, if the site owner turns on \"Record who voted\" — members are told so above the vote form; (2) each vote is reported as an event to the Google Analytics, Meta Pixel or Google Tag Manager the site owner connected in Wix. Other plans and other polls are not affected."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "9 December 2026 — the site owner's dashboard also keeps in `localStorage` the dates when a note about the Premium plan was last shown or closed, so it is not shown too often (no visitor data, nothing is sent to us)."
  - "4 December 2026 — the number of email addresses one visitor can send in a short time is now limited; for this the visitor's network address is used in the server's memory for a short time and is not stored."
  - "31 October 2026 — the vote hash is now made with a server-side secret key; before, it was an unkeyed hash of the network address and the poll's ID, which someone with access to the site's votes collection could match by trying every possible address."
  - "31 October 2026 — added members-only voting, webhooks and dashboard storage, which the previous text did not describe. Rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**Polls (entered by the site owner):** questions, options, images, thank-you messages, redirect links, voting
settings, appearance settings, saved themes, custom styles and, optionally, a webhook address. Stored in the site's
Wix collections.

**Votes (sent by visitors):** the chosen option(s) or ranking, a random token created in the visitor's browser and a
**keyed one-way hash** of the visitor's network (IP) address and the poll's ID, made with a secret key that exists
only on the app's server. It is used only to stop the same person voting twice in the same poll; without the key it
cannot be recomputed or turned back into an address, and it cannot be matched across polls. **The network address
itself is never stored.** Votes cast before 31 October 2026 carry the earlier unkeyed hash of the address and the
poll's ID. If the site owner chooses "one vote per browser" (for people who share one network), a repeat vote is recognised
by the token only; the hash is still stored and is used again only if the owner changes the setting back.

**Members-only polls (if the site owner chooses this):** the app asks Wix whether the visitor is logged in as a
site member and, if the site owner limits a poll to members with certain badges, which badges the member holds. To
allow one vote per member it stores a keyed one-way hash of the member's ID and the poll's ID; the ballot itself
contains no member information.

**Record who voted (from 3 January 2027; Business plan, only if the site owner turns it on for a members-only
poll):** each vote is stored with the member's Wix member ID, and the name and login email that the member's own
browser reports for the logged-in member. The poll tells members "Your name is recorded with your vote" above the
vote form, before they vote. Only the site owner sees this, in the app's dashboard and in the vote log they can
download (CSV). Votes cast while the setting is off, without the notice on screen, or after the site leaves the Business plan stay anonymous.

**Email addresses (only if the site owner turns on email collection):** a visitor may enter an email address with
their vote. It is stored in the site's Wix collection and shown only to the site owner, who can export it. To limit
repeated submissions, the visitor's network address is also kept in the server's memory for a short time; the
address itself is not stored.

**Webhooks (only if the site owner enters a webhook address):** each vote (poll, question, chosen options and
current results) and each email address left with a vote is also sent to that address. The site owner chooses
that service and is responsible for it.

**Results:** vote totals and a count of votes over time, shown to the site owner and — as the owner chooses — to
visitors.

## 4. Cookies and browser storage

The app **does not set any cookies**. It keeps the random vote token in the visitor's `localStorage` so a visitor is not asked to vote again on
a device where they already voted; the token leaves the device only as part of a vote. If a vote was sent and no answer came back, the visitor's choice is kept in `sessionStorage` until the vote is settled or the tab is closed, so that voting again is not counted twice. In the site owner's dashboard, `localStorage` remembers whether the sample content was already added and whether a short review request was already shown and when a note about the Premium plan was last shown or closed (dates only), and, for the presenter screen, the page address last used for the QR code of a poll and the poll's earlier results setting. From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services** of its own.

**The site's own analytics (from 3 January 2027; Business plan):** when a vote is counted, the poll reports an event
(category "Poll", action "Vote", the poll's question) through Wix's analytics interface to the analytics and
advertising tools the site owner connected in Wix Marketing Integrations — Google Analytics, Meta Pixel or Google
Tag Manager. The event contains no name, email or answer; those tools work under the site owner's account and
cookie consent settings and their own privacy policies. If no such tool is connected, nothing is sent.

If the site owner picks a Google font for a poll, visitors' browsers (and the site owner's, in the dashboard preview) load it from Google Fonts
(`fonts.googleapis.com`, `fonts.gstatic.com`), which receives the visitor's network address as with any web request
([Google Privacy Policy](https://policies.google.com/privacy)). Without a Google font, no request goes to Google.
The optional webhook (section 3) sends data to the service the site owner chose.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Polls, votes (with the recorded member, where "Record who voted" was on) and email addresses stay in the site's Wix
collections until the site owner deletes them. Deleting a
poll in the dashboard also deletes its votes and email addresses; the site owner can also delete rows in the site's
CMS.
