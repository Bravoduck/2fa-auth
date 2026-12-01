# Security Policy

## The model in one paragraph

2FA Auth computes one-time codes entirely in the browser and stores accounts
only in that browser's local storage. The serving Worker is stateless and
collects nothing. The realistic risks are therefore local: an unlocked or
compromised browser profile, and plaintext backup files created by the
export feature. The app warns about the second one at export time.

## Reporting a vulnerability

If you find a problem, for example a way to make the page transmit secrets,
break out of its Content Security Policy, or corrupt stored accounts, please
open a GitHub issue describing the impact and the reproduction steps. Do not
include real secrets, yours or anyone else's, in the report.
