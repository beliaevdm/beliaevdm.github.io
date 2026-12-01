---
layout: privacy
title: "Privacy Policy — Daywise: Event Calendar & iCal"
app: "Daywise: Event Calendar & iCal"
updated: 1 December 2026
changes:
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
site owner's dashboard, `localStorage` remembers whether a short review request was already shown.

## 5. Third-party services

The app uses **no analytics, tracking or advertising services** of its own. The calendar's code loads from the app's
own address on Wix, and event images from the site's own media. A map link opens a map search for the event's place,
and "add to calendar" either saves a calendar file made in the visitor's browser or opens the visitor's own calendar
service with the event filled in — only when the visitor clicks. An iCal feed is downloaded by the app's server from
the address the site owner entered.

## 6. How long data is kept, and how to delete it

Calendars and events stay in the site's Wix collections until the site owner deletes them in the app dashboard or the
site's CMS. Removing an iCal feed deletes the events imported from it; deleting a calendar deletes its events. Event
images stay in the site's media, managed by the site owner. A visitor can clear the stored copy and texts by clearing
the site's data in the browser.
