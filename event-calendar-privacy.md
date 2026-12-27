---
layout: privacy
title: "Privacy Policy — Daywise: Event Calendar & iCal"
app: "Daywise: Event Calendar & iCal"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "24 December 2026 — version 2.5: an iCal link is read about every hour while visitors open the calendar (every six hours before), and again when the site owner changes the calendar's time zone. Events marked private in the source calendar are not imported. What is stored about visitors does not change."
  - "16 December 2026 — version 2.0: when a visitor suggests an event, the site owner gets a notification in the Wix dashboard and the Wix app (through Wix's own notification service) with the visitor's name, the event title and the calendar name. Links in what the visitor typed are cut out. Nothing else is sent; the visitor's email address is not in the notification."
  - "15 December 2026 — a feature the site owner can switch on (off by default, Premium): a “Suggest an event” form, where a visitor sends an event together with their name and email address. It is kept in the site's own collection, shown only to the site owner, and the name and email are removed when the owner approves or rejects the suggestion, or 30 days after the suggested date at the latest. To limit abuse, the app's server keeps the sender's network address (IPv6 shortened to its network) in memory for at most an hour. A search box and a print button work only in the visitor's browser."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "1 December 2026 — first version."
---
## 3. Information the app processes

**Calendars and events (entered by the site owner):** the calendar's name, time zone, categories, view, design and
text settings; for each event its title, date and time, repeat rule, place, description, an image from the site's
media and a link with its button label. Stored in the site's Wix collections.

**Imported events (Premium):** the address of an iCal feed the site owner pastes, and the events read from it (title,
time, place, description, link). The app's server downloads that address from the website the site owner chose,
about every hour while visitors open the calendar, and stores the events in the site's Wix collections (events marked
private there are left out). Events
from a CSV file the site owner imports are stored the same way; the file itself is read in the owner's browser and
not kept.

**Visitors:** the calendar only shows the site owner's events and does not record who views which event. The app's
server is asked which calendar to show. Searching the calendar and printing it happen in the visitor's browser; nothing
about them is sent.

**Event suggestions (Premium, only when the site owner switches them on — off by default):** a visitor can send an
event (title, date, times, place, details, a link) with **their name and email address**. The suggestion is stored in
the site's own Wix collection, is not shown on the site, and is seen only by the site owner in the app dashboard, who
can write to the visitor at that address. Approving it makes it one of the owner's events without the name and email;
rejecting it deletes it. From version 2.0 the site owner is told about each new suggestion by a Wix notification (dashboard and Wix app) that shows the visitor's name, the event title and the calendar name — not the email address. To stop abuse, the app's server keeps the sender's network address (an IPv6 address shortened
to its network) **in memory only, for at most one hour**, to count how many suggestions it sent; it is not stored.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the
calendar's events and settings for faster loading (cleared when the tab is closed), and `localStorage` to remember the
calendar's three loading and error texts in the site owner's language, so they show before the calendar loads. In the
site owner's dashboard, `localStorage` remembers whether a short review request was already shown, the calendar view the owner looked at last and which first steps are done. From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. The calendar's code loads from the app's
own address on Wix, and event images from the site's own media. A map link opens a map search for the event's place,
and "add to calendar" either saves a calendar file made in the visitor's browser or opens the visitor's own calendar
service with the event filled in — only when the visitor clicks. An iCal feed is downloaded by the app's server from
the address the site owner entered.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Calendars and events stay in the site's Wix collections until the site owner deletes them in the app dashboard or the
site's CMS. A visitor's suggestion, with their name and email, stays until the site owner approves it (the name and
email are then removed) or rejects it (deleted), and at most 30 days after the date it suggests — a suggestion nobody
approved or rejected is then deleted automatically; deleting the calendar deletes its suggestions. A visitor who wants
their suggestion removed can ask the site owner. Removing an iCal feed deletes the events imported from it; deleting a calendar deletes its events. Event
images stay in the site's media, managed by the site owner. A visitor can clear the stored copy and texts by clearing
the site's data in the browser.
