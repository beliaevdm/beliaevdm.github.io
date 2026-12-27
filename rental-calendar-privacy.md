---
layout: privacy
title: "Privacy Policy — Vacation Rental Booking"
app: "Vacation Rental Booking"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "26 December 2026 — first version."
---
## 3. Information the app processes

**Properties (entered by the site owner):** each property's name, prices, seasons, rules of stay, check-in and check-out
times, house rules, extras and questions for guests, the nights the owner closes, and the texts and settings of the form
and the emails. Stored in the site's Wix collections. A visitor's browser receives what the calendar shows; the owner's
names for seasons, private notes, email settings and the words of the confirmation email are never sent to it.

**Booking requests (sent by guests):** the property and the dates, the number of adults and children, the chosen extras,
the price that was shown, the guest's **name and email address**, the **phone number** and the **message** if the form asks for them,
the answers to the site owner's own questions, the language of the form, the address of the page the request was sent from,
the time and, if the owner asks for consent, the words the guest agreed to. Stored in the site's Wix collection and shown
only to the site owner. The site owner can also type in bookings made by phone or email, with the guest's name, email
address, phone number and a private note.

**Emails:** each request is emailed through Wix's email service to the site owner's account address or the address the owner
entered, with everything listed above. That email holds a link that opens this one request on the owner's own site, so
that it can be answered from a phone; it works for 14 days, and whoever has the link can see and answer the request. If the
owner uses the emails to guests (Premium), the guest's email address is passed to the same service to send the answers:
that the request has arrived, was confirmed or declined, or that the booking was cancelled, with the property, the dates, the
price, the owner's own words and, if the owner adds one, a payment link. Replies go to the address the owner entered in
the settings.

**Connected calendars (iCal links the site owner pastes):** the app's server downloads the calendar from the service the owner chose
(for example a booking site) while visitors open the calendar and while the owner works in the dashboard, and stores **only
the taken dates** in the site's Wix collections. Names, descriptions and other details in that file are not stored.

**The calendar link of a property (Premium):** the owner can give a booking service a private link to the taken dates of a
property. It holds dates and the words "Booked" or "Not available", **never a guest's name or details**. The app remembers when the link
was last read and by which kind of service (as named in the request). The owner can replace the link at any time; the
old one then stops working.

**Network address:** to stop abuse, the app's server keeps a sender's network address (an IPv6 address shortened to its
network) **in memory only, for at most one hour**, to count how many requests it sent. It is not stored.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses:

- `sessionStorage`: a copy of the calendar (prices, taken dates and texts, nothing about the visitor) for faster loading. It is cleared
  when the tab is closed. When the site owner opens a request from the email, the key of that link stays there too, until the
  owner closes the request or the tab.
- `localStorage`: the language and up to three texts the site owner chose for "loading" and "could not be loaded", so that they
  show before the calendar has loaded. Nothing about the visitor. It is written only when the owner changed them.

What a guest types into the form is kept on the open page only, until it is sent.

In the site owner's dashboard and in the settings panel of the editor, `localStorage` remembers which notices were closed, whether
a short review request or an offer was already shown and which anonymous counts were already sent today (event names and a
date; section 7).

## 5. Third-party services

**Booking services the site owner connects:** the app's server contacts the address of each calendar link the owner pastes, and
answers the services to which the owner gave the calendar link of a property. Those services work under their own privacy
policies. No guest data is sent to them.

**Payment links:** a payment link the owner adds to a confirmation leads to a page of the owner's choice. The app takes
no payments and sends no guest data to that page.

**Our own server:** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the
dashboard's help form sends the message the owner types, to a server we run on Cloudflare. What is sent and what is kept
is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

The app uses **no analytics, tracking or advertising services** of its own.

## 6. How long data is kept, and how to delete it

Requests and bookings stay in the site's Wix collections until the site owner deletes them, one by one in the Requests tab of the
app dashboard or in the site's CMS. Deleting a request also deletes its link from the email and the record of the emails sent about it.
Deleting a property deletes its settings, its connected calendars and the nights the owner had closed; requests and bookings for it are kept
until they are deleted, and a calendar link given to a booking service goes on answering with the dates of those bookings until the owner stops it. Disconnecting a calendar deletes the dates read from it. Changing plans never deletes anything.

Guests who want their request removed can ask the site owner, who can delete it in the dashboard. Emails that were already sent stay in
the mailboxes that received them.
