---
layout: privacy
title: "Privacy Policy — Daywise: Event Calendar & iCal"
app: "Daywise: Event Calendar & iCal"
updated: 12 December 2026
changes:
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "1 December 2026 — first version."
---
## 3. Information the app processes

**Calendars and events (entered by the site owner):** the calendar's name, time zone, categories, view, design and
text settings; for each event its title, date and time, repeat rule, place, description, an image from the site's
media and a link with its button label. Stored in the site's Wix collections.

**Imported events (Premium):** the address of an iCal feed the site owner pastes, and the events read from it (title,
time, place, description, link). The app's server downloads that address from the website the site owner chose,
about every six hours while visitors open the calendar, and stores the events in the site's Wix collections. Events
from a CSV file the site owner imports are stored the same way; the file itself is read in the owner's browser and
not kept.

**Visitors:** the calendar only shows the site owner's events. The app does not ask visitors for any information and
does not record who views which event. The app's server is asked which calendar to show, nothing more.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the
calendar's events and settings for faster loading (cleared when the tab is closed), and `localStorage` to remember the
calendar's three loading and error texts in the site owner's language, so they show before the calendar loads. In the
site owner's dashboard, `localStorage` remembers whether a short review request was already shown. From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. The calendar's code loads from the app's
own address on Wix, and event images from the site's own media. A map link opens a map search for the event's place,
and "add to calendar" either saves a calendar file made in the visitor's browser or opens the visitor's own calendar
service with the event filled in — only when the visitor clicks. An iCal feed is downloaded by the app's server from
the address the site owner entered.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. Nothing is sent from visitors' browsers.

## 6. How long data is kept, and how to delete it

Calendars and events stay in the site's Wix collections until the site owner deletes them in the app dashboard or the
site's CMS. Removing an iCal feed deletes the events imported from it; deleting a calendar deletes its events. Event
images stay in the site's media, managed by the site owner. A visitor can clear the stored copy and texts by clearing
the site's data in the browser.
