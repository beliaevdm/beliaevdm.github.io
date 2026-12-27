---
layout: privacy
title: "Privacy Policy — Country Blocker & IP Blocker"
app: "Country Blocker & IP Blocker"
updated: 27 December 2026
changes:
  - "27 December 2026 — announced 14 days ahead: from 11 January 2027 the app's part on the site and its dashboard can tell our own server that they failed (the app's name, its version and the kind of error — no site, owner or visitor data, no cookies)."
  - "24 December 2026 — the ready block page text can be shown in the visitor's own language, chosen inside their browser and sent nowhere; the owner can put their own network address on a list with one press; the dashboard remembers that the first steps are finished (sections 3 and 4)."
  - "18 December 2026 — the anonymous counts and the help form start on 28 December 2026 (not 27 December), so that they come a full 14 days after they were announced here on 14 December."
  - "16 December 2026 — the owner's devices keep up to four pass tokens (`cb-passes`) so links opened one after another all keep working; the dashboard shows the owner their own network address (not stored) to warn before an IP list would block them (sections 3 and 4)."
  - "14 December 2026 — from 27 December 2026 the site owner's dashboard sends anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps, announced this on 12 December 2026). Visitors' information is not affected."
  - "12 December 2026 — first version."
---
## 3. Information the app processes

**Settings chosen by the site owner:** whether blocking is on, the rules (countries, whether they are blocked or the
only ones allowed, the pages each rule covers, a block page or an address to send visitors to), the block page texts
and design, and whether visits from cloud servers are blocked. They are stored in the parameters of the app's script
in the site's Wix settings. The app reads the site's address and plan from Wix to show the "open my site" links and to
know which features are included.

**IP address lists entered by the site owner (Premium):** the addresses and ranges to block or always allow, with the
owner's optional notes, and the owner's private pass link. They are stored in the app's own collection on the site
(readable only by the site's owner and editors). The page that visitors load never contains these addresses: it holds
only keyed one-way codes made from them with a secret key that only the app's server has.

**Visitors:** to decide whether a visit is allowed, the visitor's browser asks the app's server, which runs on Wix. The
server reads the visitor's country from the country header Wix's network adds to the request and, only when the owner
uses IP lists or the cloud-server block, works out from the visitor's network address keyed one-way codes and whether
the address belongs to a cloud provider's published server ranges. The answer (country, codes, yes or no) goes back to
the visitor's browser. **The network address itself is not stored and not sent anywhere.** To stop one network from
flooding the list of blocked page views, the server keeps the address of a network that reports a blocked visit in its memory
for up to one hour, then forgets it. When the owner uses the app's ready text on the block page, the page is shown in the
language the visitor's browser asks for; the choice is made inside the browser, and the language is not sent or stored.

**The site owner's own address:** in the dashboard, the app's server tells the signed-in site owner the network address
it sees for them, so the dashboard can warn when an IP list would block the owner too. It goes back only to the owner and
is not stored or logged, unless the owner presses the button that adds it to an IP list: then it is kept like any other
entry of that list.

**Blocked visits:** when a visitor is blocked or sent away, the app stores one row: the time, the visitor's country,
the page path (without any query or fragment), the reason (country, IP list or cloud server) and the rule number. It
holds no address, no name and no identifier of the visitor. The site owner sees totals of these rows in the dashboard
and, on Premium, can download them as a CSV file. Visits in the owner's test view are not recorded.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it stores, for the current browser session only
(`sessionStorage`):

- `cb-l` — the answer described in section 3 (country, keyed codes, cloud yes or no), so the server is asked once per
  visit and not on every page;
- `cb-test` — only in the site owner's test view: the country being previewed.

On the site owner's own devices, `localStorage` key `cb-pass` holds the owner's pass token after they open their
private pass link, so their own visits are never blocked (`cb-pass2` and `cb-passes` keep up to four earlier tokens,
so several links opened one after another all keep working); making a new link in the dashboard makes the old tokens
useless. On a shared free-site address the keys start with the site's folder name. In the site owner's dashboard,
`localStorage` remembers whether a short review request and a plan offer were already shown and whether the first steps
are finished. From 28 December 2026 the dashboard also keeps in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

The app uses **no analytics, tracking or advertising services** of its own and buys no IP data from anyone: the
country comes from Wix's network, and the cloud-server ranges are the lists the cloud providers publish, included in
the app itself. If the site owner sets an address to send visitors to, those visitors go to that address, which is
chosen by the owner and not controlled by us.

**Our own server (from 28 December 2026):** the site owner's dashboard sends anonymous counts, and the dashboard's help form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described in sections 7, 9 and 10. From 11 January 2027 the app's part on the site and its dashboard can also send this server an anonymous signal when they fail: the app's name, its version and the kind of error (section 7). Nothing else is sent to it from visitors' browsers — no site or page address, nothing about the visitor, no cookie.

## 6. How long data is kept, and how to delete it

Blocked-visit rows are deleted automatically 90 days after the visit while the app is installed (the Free plan shows
the last 7 days). Settings and IP lists stay until the site owner changes them; turning blocking off keeps them.
Uninstalling the app removes its script from the site, so nobody is blocked any more. Wix keeps the app's collections
(IP lists and blocked-visit rows) out of sight and gives them back if the app is installed again; to remove the IP lists, the
site owner clears them in the dashboard before uninstalling. A visitor can delete the stored session answer at any time by closing the browser
session or clearing the site's data in their browser.
