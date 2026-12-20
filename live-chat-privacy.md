---
layout: privacy
title: "Privacy Policy — Live Chat & Chatbot: Chatwell"
app: "Live Chat & Chatbot: Chatwell"
updated: 20 December 2026
changes:
  - "20 December 2026 — announced 14 days ahead: from 3 January 2027 the site owner's dashboard sends anonymous counts (which Premium or review prompt was shown or clicked — no site, owner or visitor data) to our own server, and the dashboard gets a help form that sends us the email address and message the owner types (sections 4 and 5 here; sections 7, 9 and 10, shared by all our apps). Visitors' data is not affected."
  - "8 December 2026 — first version."
---
## 3. Information the app processes

**Chat settings (entered by the site owner):** the business name, an optional avatar image address, colour, theme,
position, texts, suggested questions with their answers, office hours and time zone, the pages the chat shows on, the
address that receives new-chat emails and, for AI answers, the site owner's notes. Stored in the site's Wix
collections. The notification address and the AI notes are never sent to visitors' browsers.

**Chats (sent by visitors):** the messages a visitor types or the suggested questions they tap, the time of each
message, the address of the page the chat started on and the page language. If the visitor fills in the "Where can
we send our reply?" card, also the name and email address they give. Stored in the site's Wix collections and shown
only to the site owner in the app dashboard, together with the site owner's replies. A visitor's browser can read
only its own chat: it proves this with a random key kept in that browser, of which the server stores only a one-way
hash (SHA-256).

**Emails:** new messages (the last few, with the visitor's name and email if given) are emailed through Wix's email
service to the site owner's account email or the address the site owner entered, at most once per chat every
10 minutes. If the site owner turns on reply emails and the visitor left an email address and has left the site, the
site owner's replies are emailed to the visitor through the same service, with replies going to the site owner.

**Wix Inbox (if the site owner turns it on):** each chat and its messages are copied to the site's Wix Inbox, and
replies the site owner writes there are brought back into the chat.

**Contacts:** when a visitor leaves a name and email address in the chat, they are added to the site owner's Wix
Contacts.

**AI answers (Premium, only if the site owner turns them on):** to answer a visitor, the chat's recent messages, the
site owner's notes and suggested answers and the business name are sent to Wix's AI service, which
returns the answer; it uses the site's own AI credits. The answer is stored in the chat like any other message and
marked as automatic. The app does not keep the text anywhere else.

**Spam protection:** to limit how many messages one network can send per minute and hour, the app's server reads the
visitor's network address and keeps a short-lived count in memory only. The address is never written to a database
or a log.

## 4. Cookies and browser storage

The app **does not set any cookies**. In the visitor's browser it uses `localStorage` (key ending in `chatwell:v1`)
to keep the visitor's chat id, its key, when the chat was last active and read, and whether the email card was
answered, so the conversation continues on every page
and after a reload; and `sessionStorage` to remember, for the open tab, that the greeting bubble was closed. If the
browser blocks storage, the app keeps these in memory for the page only. In the site owner's dashboard,
`localStorage` remembers whether a short review request was already shown. From 3 January 2027 the dashboard also keeps in `localStorage` which anonymous counts were already sent today (event names and a date; section 7).

## 5. Third-party services

**Our own server (from 3 January 2027):** the site owner's dashboard sends anonymous counts, and the dashboard's help
form sends the message the owner types, to a server we run on Cloudflare — what is sent and what is kept is described
in sections 7, 9 and 10. Nothing is sent from visitors' browsers.

The app uses **no analytics, tracking or advertising services** and contacts no outside service of its own for visitors' data: chats,
emails, Inbox copies, contacts and AI answers all stay with Wix's own services described above. If the site owner
enters an avatar image address, visitors' browsers load the image from that address. Links the site owner or a
visitor writes in a message are shown as links and open only when clicked.

## 6. How long data is kept, and how to delete it

Chats stay in the site's Wix collections until the site owner deletes them, one by one, with the Delete button in the
Chats tab of the app dashboard (this deletes all of the chat's messages). Chats with no new message for 365 days are
deleted by the app automatically. The site owner can also download all chats as a CSV file. Copies in Wix Inbox,
contacts in Wix Contacts and emails already sent are managed there by the site owner and are not deleted with the
chat. Visitors who want their chat removed can ask the site owner, who can delete it in the dashboard. A visitor can
clear the chat id from their own browser by clearing the site's data.
