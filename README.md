# 2FA Auth: Two Factor Authenticator

A two-factor authenticator that runs entirely in your browser. Add your accounts, and 2FA Auth generates their one-time codes locally with the Web Crypto API. Secrets are never sent to a server, because there is no server side to send them to: the page is served as static files by a Cloudflare Worker and every computation happens on your device.

**Live:** https://2fa.bravoduck.tech

## Privacy model

- Codes are computed in the browser (HMAC SHA-1, SHA-256 or SHA-512 through Web Crypto). Nothing is uploaded, synced or logged.
- Accounts are stored only in the browser's `localStorage` on the device you use. Clearing site data removes them.
- The page is served with a strict Content Security Policy (`default-src 'none'` with narrow allowances for its own scripts, styles and fonts), so the app itself cannot phone home even if it wanted to.
- The Worker serves two static assets and a health check. It keeps no state and stores nothing.

## Features

- **TOTP and generator modes**: rolling 30 or 60 second codes (6 or 8 digits) for saved accounts, plus a one-off generator for a secret you do not want to save.
- **Add accounts your way**: type a secret manually, paste an `otpauth://` link (single or multi-line import), scan a QR code with the camera, or decode a QR image file. QR decoding uses jsQR and runs locally.
- **Everyday handling**: search, one-tap copy, edit and delete with confirmation, and a per-code countdown ring so you can see how long a code stays valid.
- **Backup and restore**: export your accounts to a JSON file and import them back. The export contains raw secrets, and the app says so plainly before you download it. Treat that file like the keys it is.
- **Two languages**: Indonesian and English interface, switchable in place.
- **Responsive and considerate**: layouts for phone, tablet and desktop, large touch targets, and motion that stops when the system asks for reduced motion.

## How it works

```
dist/index.html   the whole app: markup, styles and logic in one file
dist/jsqr.js      the jsQR library, served as /jsqr.js for QR decoding
build_worker.py   embeds both files into a single Worker script
deploy_worker.py  uploads the built Worker through the Cloudflare API
worker.js         build output (generated, not committed)
```

The Worker answers `/healthz` with `ok`, serves `/jsqr.js` with a day-long cache, and returns the app for every other path, always with the security headers defined in `build_worker.py`.

## Build and deploy

```bash
python3 build_worker.py     # writes worker.js
```

Deploy with Wrangler, or with the included API script:

```bash
export CLOUDFLARE_ACCOUNT_ID=your-account-id
export CLOUDFLARE_API_TOKEN=your-api-token   # Workers Scripts edit permission
python3 deploy_worker.py
```

Set `WORKER_NAME` if your Worker is not named `bravoduck-2fa`.

To try the app without deploying anything, open `dist/index.html` in a browser. Camera scanning needs a secure context (HTTPS or localhost); everything else, including QR image upload, works from the file.

## Design

The visual language (cream background, ink borders, rotating pastel account cards, Nunito and Space Mono type) and the reasoning behind each choice are documented in [DESIGN.md](DESIGN.md).

## Security notes

- The authenticator is only as safe as the browser profile it runs in. Anyone with access to your unlocked browser can read the codes and the stored secrets, exactly like any software authenticator on an unlocked device.
- Exported backup files are plaintext JSON containing your secrets. Store them somewhere encrypted, or do not export at all.
- See [SECURITY.md](SECURITY.md) for the reporting policy.

## License

Released under the MIT License. See [LICENSE](LICENSE). The bundled jsQR library in `dist/jsqr.js` is distributed under its own Apache License 2.0.
