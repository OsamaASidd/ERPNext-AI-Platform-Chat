# AI Platform Chat (ERPNext / Frappe app)

Puts the AI Platform assistant in the ERPNext desk and proves to the platform who is asking.

- For ERPNext / Frappe **15 and 16**. Needs nothing besides Frappe.
- Only people who work in the desk, and only the roles you choose. Customer and supplier portal accounts never.
- Adds no background jobs and stores nothing about the chat. For each question ERPNext answers one small
  request (it signs a pass); the answer itself goes from the platform straight to the browser.

## Install

On the ERPNext server, as the bench user, in the bench folder (back up first, e.g.
`bench --site <your site> backup`):

```bash
bench get-app https://github.com/Deliverydevs-ME/ERPNext-AI-Platform-Chat
bench --site <your site> install-app ai_platform_chat
bench restart
```

**Updates:** your normal `bench update` takes new versions of this app with everything else. Only tested
versions are put on the `main` branch.

### ERPNext in Docker containers

Put the app in the image. An app installed inside a running container is gone after the next update.
With frappe_docker's `apps.json`, add:

```json
{"url": "https://github.com/Deliverydevs-ME/ERPNext-AI-Platform-Chat", "branch": "main"}
```

Or in your own `Dockerfile`:

```dockerfile
FROM frappe/erpnext:<your version>
RUN cd /home/frappe/frappe-bench \
 && bench get-app https://github.com/Deliverydevs-ME/ERPNext-AI-Platform-Chat \
 && if [ -d assets ]; then ln -sfn /home/frappe/frappe-bench/apps/ai_platform_chat/ai_platform_chat/public assets/ai_platform_chat; fi
```

Use this image for **every** ERPNext container (web, backend, workers), then run
`bench --site <your site> install-app ai_platform_chat` once in the backend container. The last line of the
`Dockerfile` matters: newer ERPNext images serve page files from their own `assets` folder, and without it the
chat button never appears. Check: `https://<your site>/assets/ai_platform_chat/js/ai_platform_chat.js` must open.

### A server without internet access

Get the file `ai_platform_chat-<version>.tar.gz` from the platform's portal (**Apps -> your app -> Install in
ERPNext**: a Download button, and a link for the server that works 24 hours, with the file's SHA-256 to check).
Then, as the bench user, in the bench folder:

```bash
tar xzf ~/ai_platform_chat-<version>.tar.gz -C ~
bench get-app ~/ai_platform_chat
git -C apps/ai_platform_chat remote remove upstream
bench --site <your site> install-app ai_platform_chat
bench restart
```

The third line matters: without it the app keeps `~/ai_platform_chat` as its Git link, and a later
`bench update` stops when that folder is gone or replaced. With it, `bench update` skips this app.

A new version is a new file. In the bench folder:

```bash
rm -rf ~/ai_platform_chat && tar xzf ~/ai_platform_chat-<new version>.tar.gz -C ~
git -C apps/ai_platform_chat fetch ~/ai_platform_chat main
git -C apps/ai_platform_chat reset --hard FETCH_HEAD
bench build --app ai_platform_chat
bench --site <your site> migrate
bench restart
```

The app stays installed the whole time; settings and keys are kept. To go back, run the same lines with the
previous file. Do not use `bench get-app --overwrite` with a folder: bench 5 then moves the installed app to
`archived/apps` and looks for it on GitHub.

## Set up (about five minutes)

Have two tabs open: ERPNext (**AI Platform Chat Settings**, as System Manager) and the platform's portal
(**Apps -> your app -> Verified sign-in**).

1. Portal -> ERPNext: copy **Platform address**, **Site key** and **App**.
2. ERPNext: **Create keys**. The private key stays in this ERPNext, encrypted, and is never shown.
3. ERPNext -> portal: copy **This site's address** and **Public key**, then save in the portal.
4. ERPNext: **Make a test pass**, paste it in the portal and press **Check** (within one minute).
   The portal shows the person it names: you.
5. ERPNext: choose the roles (empty = everyone in the desk), tick **Show the chat**, save and reload the page.

## What a pass holds

The person's ERPNext user name, this site's address, the platform app, a random number, and the time it was made.
No password, no role, no business data. It is valid for 60 seconds and for one question.

## Good to know

- **New keys:** "Create new keys" stops the chat until the new public key is saved in the portal.
- **Someone leaves:** disable the user in ERPNext. Without a session there are no more passes.
- **Server clock:** must be right to within 30 seconds (NTP), otherwise passes are refused.
- **A strict Content-Security-Policy** on your proxy must allow the platform's address for `script-src`,
  `connect-src` and `img-src`.
- **Hide the chat for a while:** untick **Show the chat** here, or switch the app off in the platform's portal
  (Apps → Switch off). Either way the button is gone after a page reload and nothing else changes.
- **Remove it:** `bench --site <your site> uninstall-app ai_platform_chat`.

Licence: MIT.
