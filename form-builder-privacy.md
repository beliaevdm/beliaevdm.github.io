---
layout: privacy
title: "Privacy Policy — Form Builder & Contact Forms"
app: "Form Builder & Contact Forms"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "24 December 2026 — the app is named as on the App Market (its brand is still Formwise); the dashboard remembers in the owner's browser which first steps are done. Visitors' information is not affected."
  - "18 December 2026 — campaign tags (when the site owner turns them on) now also come from the page of this site where the visitor arrived, when the form's own page has none (section 3). Announced 15 days ahead: from 2 January 2027 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps). Visitors' data is not otherwise affected."
  - "2 December 2026 — first version."
---
## 3. Information the app processes

**Forms (entered by the site owner):** form names, questions, options, rules, texts, design settings, the addresses
that receive notification emails and the text of the confirmation email to visitors. Stored in the site's Wix
collections; notification addresses and the confirmation text are never sent to visitors' browsers.

**Submissions (sent by visitors):** the answers the visitor gives to the site owner's questions — which may include a
name, email address, phone number, message, dates, numbers and choices, only as the site owner asks for them — the
address of the page the form was sent from and, if the site owner turns it on, the campaign tags (`utm_source`,
`utm_medium`, `utm_campaign`, `utm_term`, `utm_content`) of that page address — or, when it has none, of the address of
the page of this same site where the visitor arrived (never another website's address). Stored in the site's Wix collection and
shown only to the site owner in the app dashboard.

**Files (only if the site owner adds a file question):** photos, PDF and Word files the visitor attaches (up to 10 MB
each) are uploaded from the visitor's browser straight to the site's Wix Media Manager, into a private folder
"Form uploads". Private files can be opened only by the site owner, through short-lived links in the app dashboard.
The submission stores each file's name, type, size and Media Manager id; a record of which submission a file belongs
to is kept so one file can never be attached to two submissions.

**Spam protection:** for each submission and each file upload the app keeps a keyed one-way digest (HMAC-SHA-256 with
a secret key held only on the app's server) of the visitor's network address, the time and the form, to count how
often one network sends a form. The network address itself is never stored, and the digest cannot be turned back into
it without the key. The app also records how many seconds the form was open before sending.

**Emails:** each submission — all answers, the page address and the names of attached files (the files themselves stay in the Media Manager) — is emailed
through Wix's email service to the site owner's account email or the addresses the site owner entered, with replies
going to the visitor's email address. If the site owner turns on the confirmation email, the visitor's email address
and name are passed to Wix's email service to send the visitor the site owner's own message (the visitor's answers are
not repeated in it); replies go to the site owner.

**Contacts (if the site owner turns it on):** the visitor's name, email address and phone number are added to the site
owner's Wix Contacts.

**Notifications:** a notification with the form's name and the visitor's name is sent to the site owner's Wix
dashboard and Wix Owner app.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the form (its
questions and design, no answers) for faster loading; it is cleared when the tab is closed. In the site owner's
dashboard, `localStorage` remembers whether a short review request was already shown and which of the first steps the owner has done (a test email sent, the steps closed). From 2 January 2027 the
dashboard and the editor's settings panel also keep in `localStorage` which anonymous counts were already sent today
(event names and a date; section 7).

## 5. Third-party services

**Our own server (from 2 January 2027):** the site owner's dashboard and the settings panel in the editor send anonymous
counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent
and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

The app uses **no analytics, tracking or advertising services** and, apart from that server, contacts no outside service
of its own: forms,
submissions, files, emails, contacts and notifications all stay with Wix's own services described above. A
"Made with Formwise" link on the free plan leads to the app's page on the Wix App Market. If the site owner chooses
to open a page after sending, the visitor is taken to that page.

## 6. How long data is kept, and how to delete it

Forms and submissions stay in the site's Wix collections until the site owner deletes them. Submissions can be deleted
one by one in the Submissions tab of the app dashboard; this also deletes their attached files from the Media Manager
for good. Deleting a form keeps its submissions (they stay listed and exportable under the form's name). Files
uploaded for a form that was never sent stay in the "Form uploads" folder until the site owner deletes them. Network
digests of file uploads are removed by the app after their day (with a later upload); the digest stored with a submission is deleted with it. Contacts
added to Wix Contacts are managed there by the site owner. Visitors who want their submission removed can ask the
site owner, who can delete it in the dashboard.
