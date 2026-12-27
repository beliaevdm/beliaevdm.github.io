---
layout: privacy
title: "Privacy Policy — Accessibility Widget"
app: "Accessibility Widget"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's dashboard can tell our own server that it failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies). Visitors' information is not affected."
  - "23 December 2026 — version 1.42: the dyslexia-friendly font now comes with the app instead of fonts.cdnfonts.com; the site owner can write an accessibility statement that visitors read in the toolbar (sections 3 and 5); the site check can go through the pages of the owner's own site and keeps its last result in the owner's browser (section 4). Nothing new is sent to us. The note about two events sent to Wix was removed: the app has not sent them since November 2026."
  - "15 December 2026 — version 1.36: the new Read Aloud tool uses the speech built into the visitor's browser (some browsers send the text to their maker's online voices — section 5); the site owner's page check keeps its open state and report link in that browser tab's sessionStorage (section 4). Nothing new is sent to us."
  - "12 December 2026 — announced 14 days ahead: from 27 December 2026 the site owner's dashboard sends anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types. Visitors' information is not affected."
  - "31 October 2026 — the toolbar no longer sends usage events (\"toolbar loaded\", \"panel opened\", \"tool turned on\") to our server; until version 1.20 they were sent without personal details, but with the visitor's network address visible to the receiving server. Rewritten in the common format used for all our apps."
---
## 3. Information the app processes

**Settings chosen by the site owner:** whether the toolbar is on, its colour and position, which tools it offers
an optional feedback email address shown to visitors,
and an optional accessibility statement: the organization's name, a contact person, a phone number, known limitations
and a date, or the address of the owner's own statement page. What the owner writes there is shown to every visitor of
the site, so it should name only a person who agreed to it. The settings are stored as the parameters of the app's script
in the site's Wix settings.

**Visitors:** the app collects **no personal data from visitors**. The choices a visitor makes in the toolbar (text
size, contrast, spacing and the other tools) are saved only in that visitor's browser and are never sent to us, to
the site owner or to anyone else — they can say something about a visitor's needs, so they stay on the device.

**Feedback:** if the site owner shows a feedback email address, the "Open email client" button opens the visitor's
own email program addressed to the site owner. We are not part of that message and never receive it.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it keeps the visitor's toolbar choices in `localStorage` so they apply on every
page and the next visit. In the site owner's dashboard, `localStorage` remembers whether a short review request was already shown and whether the settings were saved at least once. From 27 December 2026 the dashboard also keeps in `localStorage` which anonymous counts were already sent today (event names and a date; section 7). When the site owner opens the accessibility check of their own site from the dashboard, that browser tab keeps in `sessionStorage` that the check is open and the link that shows the full report (a signed site address and an expiry date); and, after a check of the whole site, its report (page addresses and what was found on them); all of it is gone when the tab is closed. The check opens the pages of the owner's own site inside that tab and sends nothing to us. The dashboard keeps in `localStorage` the result of the last check: the date, the counts and the addresses of the pages with the most problems.

## 5. Third-party services

The app uses **no third-party analytics, tracking or advertising services**. The dyslexia-friendly font (OpenDyslexic) is
part of the app and is loaded from Wix together with it, only when a visitor turns it on. On a site whose toolbar has not
been updated to version 1.42 yet (it updates when the site owner opens the app's dashboard), the browser still loads that
font from `fonts.cdnfonts.com`, under [cdnfonts.com's privacy policy](https://www.cdnfonts.com/privacy-policy).
Only when a visitor turns on **Read Aloud** and clicks a text, the app hands that text to the speech feature built
into the visitor's own browser. Some browsers produce the voice on their maker's servers (for example Google's online
voices in Chrome, Microsoft's in Edge), so the text read out goes to that company under the browser's own privacy
terms; we never receive it.

**Our own server (from 27 December 2026):** the site owner's dashboard sends anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's dashboard can also send this server an anonymous signal when it fails: the app's name, its version and the kind of error (section 7). Nothing is sent from visitors' browsers.

## 6. How long data is kept, and how to delete it

Settings stay until the site owner changes them or uninstalls the app; uninstalling removes the toolbar from the
site. A visitor's toolbar choices stay in their browser until they press "Reset" in the toolbar or clear the site's
data in their browser.
