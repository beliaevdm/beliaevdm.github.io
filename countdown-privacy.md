---
layout: privacy
title: "Privacy Policy — Countdown Timer & Coming Soon"
app: "Countdown Timer & Coming Soon"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "23 December 2026 — the app is now called “Countdown Timer & Coming Soon” (before: “Countdown Timer & Coming Soon”). Named more exactly: the logo and social links of a countdown, the start time, and the small technical notes kept in the browser tab. What is collected about visitors has not changed."
  - "16 December 2026 — the number of waitlist sign-ups one visitor can send in a short time is now limited; for this the visitor's network address is used in the server's memory for up to an hour and is not stored. A visitor who closes the sticky countdown bar keeps it closed for the rest of that browser tab (`sessionStorage`)."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "11 November 2026 — the optional waitlist (“Notify me”) form: what it stores, who sees it and how it is deleted (sections 3, 4 and 6). The form is off unless the site owner turns it on."
  - "31 October 2026 — rewritten in the common format used for all our apps (roles, legal bases, rights, retention and how changes are announced)."
---
## 3. Information the app processes

**Countdowns (entered by the site owner):** names, launch dates and times, time zones, texts, button labels and
links, theme and colours, an optional start time, and optional links to a background image, a logo and your social
pages. Stored in the site's Wix collections.

**Visitors:** the browser reads the countdown from the app's server and calculates the remaining time itself; the
server's clock time is sent along so a wrong device clock can be corrected. Apart from the waitlist below, nothing
about the visitor is stored.

**Waitlist ("Notify me", optional):** only when the site owner turns the form on for a countdown. A visitor who
types an email and presses the button sends that email to the app's server, which stores it in the site's own Wix
collection together with the date, the countdown's name and id, and the countdown's language. The same email is
stored once per countdown. The list is visible only to the site owner and the site's collaborators (in the app's
dashboard and the site's CMS), who can export it as a CSV file to contact the visitors about the launch. We, the app
developer, do not use these emails, do not send messages to them and do not pass them to anyone; we act as a processor
for the site owner. The form shows the owner's own note on what visitors sign up for. An invisible "leave empty" field
in the form is used to stop automated sign-ups; it is not stored. To limit how many sign-ups one visitor can send in a short
time, the visitor's network address is used in the server's memory for up to an hour; it is not stored.

**Add to calendar:** if a visitor chooses it, the app either opens Google Calendar with the event's title and time,
the countdown's text and the address of the page filled in (the visitor decides whether to save it) or creates a standard `.ics` file on the visitor's device.
Nothing is sent to us.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the countdown for faster loading
(cleared when the tab is closed), and, only when the site owner opens the site with `?skip-countdown`, a flag that
shows a full-screen countdown as a normal block for the rest of that tab; and when the visitor closes a sticky
countdown bar, a flag (`lc-closed-…`) that keeps it closed for the rest of that tab. Two more notes of the same kind last until the tab is closed: how far the device's clock
is off, that the visitor has just been sent on to the owner's page (so that two pages cannot send them back and forth). For "personal" (evergreen) timers only, it keeps one number in `localStorage`: the
time the visitor first saw that countdown, so reloading the page does not restart it; it never leaves the browser.
In the site owner's dashboard, `localStorage` remembers whether a short review request was already shown and whether the setup steps were marked as done. From 27 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. From visitors' browsers it loads only the background image and the logo the site owner chose (normally from Wix
media); Google Calendar and the owner's social pages open only when a visitor clicks them.

**Our own server (from 27 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Countdowns stay in the site's Wix collections until the site owner deletes them in the app dashboard or in the site's CMS.
Waitlist emails stay until the site owner deletes them (one by one, all of one countdown, or all at once in the
app's Waitlist tab, or in the site's CMS); deleting a countdown keeps its sign-ups so they can still be exported. A
visitor who wants their email removed asks the site owner, who controls the list.
