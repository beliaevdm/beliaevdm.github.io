---
layout: privacy
title: "Privacy Policy — Job Board & Careers: Hirewise"
app: "Job Board & Careers: Hirewise"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "25 December 2026 — new functions that only the site owner uses: a job description written with AI (the job's title, facts and the owner's notes go to Wix's AI service, nothing about candidates) and answers to a candidate sent from the dashboard (sections 3, 5 and 6)."
  - "18 December 2026 — the anonymous counts and the help form start on 28 December 2026 (not 27 December), so that they come a full 14 days after they were announced here on 14 December."
  - "14 December 2026 — from 27 December 2026 the site owner's dashboard and the settings panel in the editor send anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps, announced this on 12 December 2026). Visitors' information is not affected."
  - "13 December 2026 — described the answers the app gives Wix's AI assistant in the site owner's dashboard when the owner asks it about their applications or jobs (section 5). This is the owner's own data, already stored with Wix, shown to the owner at their request — no new data, recipient or purpose."
  - "10 December 2026 — first version."
---
## 3. Information the app processes

**Jobs and settings (entered by the site owner):** job titles, departments, locations, job types, workplaces, salaries,
descriptions, links for applying elsewhere, the questions of each job's apply form, closing dates, the address that
receives notification emails, the text of the confirmation email to candidates and the consent text and link. Stored in
the site's Wix collections; the notification address and the confirmation text are never sent to visitors' browsers.

**Applications (sent by visitors):** the name, email address, phone number, message and link (for example to a
portfolio or a profile) the candidate enters, the answers to the site owner's own questions for that job, whether the
consent box was ticked, the address of the page the application was sent from, and the job's title and id. Stored in
the site's Wix collection and shown only to the site owner in the app dashboard, together with the status and private
note the site owner gives each application. Visitors never see other people's applications.

**CV files (only on the paid plan, if the site owner adds a CV field):** the PDF, Word, text or image file the candidate
attaches (one file, up to 10 MB) is uploaded from the candidate's browser straight to the site's Wix Media Manager, into
a private folder "Job applications". Private files can be opened only by the site owner, through short-lived links in
the app dashboard. The application stores the file's name, type, size and Media Manager id. To cap the number of
uploads per job and day, the app keeps one row per upload with only the job id and the date.

**Spam protection:** the number of applications (per minute and hour) and CV uploads (per day) from one network is
limited. The network address is held only in the app server's memory, is never written to any storage and is not used
after a day. The form also contains a hidden
field that people do not fill in.

**Emails:** if the site owner keeps notifications on, each application — all answers, the link, the page address and
the name of an attached CV (the file itself stays in the Media Manager) — is emailed through Wix's email service to the
site owner's account email or the address the site owner entered, with replies going to the candidate's email address.
If the site owner turns on the confirmation email (paid plan), the candidate's email address, name and the job's title
are passed to Wix's email service to send the candidate the site owner's own message; the candidate's answers are not
repeated in it, and replies go to the site owner.

**Answers to a candidate (paid plan):** when the site owner presses Send on an answer in the dashboard, the candidate's
email address and the subject and text the owner wrote are passed to Wix's email service; the candidate's reply goes to
the site owner's address. The app stores the subject, the kind of answer, the time and whether it was sent next to the
application, not the text.

If an email about an application could not be sent, the app keeps the application's id and the visitor's language in the
site's Wix collection and tries again for up to three days.

**Job descriptions written with AI (only when the site owner asks for one):** the job's title, department, location, job
type, workplace, salary and the notes the site owner types for it are sent to **Wix's AI models service**, which returns
the text and uses the site's own Wix AI credits. The text goes into the job editor and is stored only when the site
owner saves the job. Nothing about candidates or applications is ever sent. On the Free plan the app counts the texts of
the month (a random id and the time of each).

The app adds **nothing to Wix Contacts** and sends no dashboard notifications.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `sessionStorage` to keep a copy of the list of
open jobs (no applications and nothing the visitor typed) so the page shows at once on the next view; it is cleared
when the tab is closed. In the site owner's dashboard, `localStorage` remembers whether a short review request and a
plan offer were already shown, and that the first steps of the setup are done. From 28 December 2026 the dashboard and the settings panel in the editor also keep in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no analytics, tracking or advertising services** and, apart from our own server described below, contacts no outside service of its own: jobs,
applications, files and emails all stay with Wix's own services described above. Each job page offers share buttons
for LinkedIn, X and Facebook: only when the visitor presses one, that site opens in a new tab with the job's link. If
the site owner sets a job to be applied for on another website, the Apply button opens that website, which has its own
privacy policy.

**Wix's AI assistant in the dashboard:** when the site owner asks Wix's assistant about their applications or jobs (for example "who applied for the driver job this week?"), the app answers it with the matching applications — name, email address, phone number, link, message, status, the owner's private note and date — or a summary, or the list of jobs. The app answers only the site owner's own questions inside their dashboard, reads nothing it does not already show in the app's dashboard, sends no CV files and changes nothing. Wix's handling of what its assistant receives is covered by Wix's own terms with the site owner.

**Our own server (from 28 December 2026):** the site owner's dashboard and the settings panel in the editor send anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Jobs, settings and applications stay in the site's Wix collections until the site owner deletes them. Applications can
be deleted one by one in the Applications tab of the app dashboard; this also deletes their CV file from the Media
Manager for good and the list of answers sent to that candidate. Deleting or closing a job keeps its applications (they stay listed and exportable under the job's
title). CV files uploaded for an application that was never sent stay in the "Job applications" folder until the site
owner deletes them. Upload counting rows are removed by the app after their day. Candidates who want their application
removed can ask the site owner, who can delete it in the dashboard.
