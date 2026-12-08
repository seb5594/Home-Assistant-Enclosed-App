# Enclosed Home Assistant App

This is an experimental Home Assistant app wrapper around the upstream
[Enclosed](https://github.com/CorentinTh/enclosed) private-note application.

## What this app adds

- The web UI and API listen on the signature `5594` port.
- Enclosed is built from the upstream release selected in `Dockerfile`.
- The Node.js service runs rootless as UID/GID `65532`.
- Note data is stored in `/data/enclosed` and is included in Home Assistant backups.
- An empty JWT secret is replaced with a cryptographically random secret in `/data/.jwt_secret`.
- The web UI keeps the upstream attribution and adds the seb5594 footer with project,
  Home Assistant app repository and support links.

## First start

1. Install the app from the repository.
2. Open the app Web UI; Home Assistant exposes it through port `5594`.
3. If the instance is reachable from outside the trusted LAN, enable
   `authentication_required` and configure the generated Enclosed user hashes.
4. Put a reverse proxy in front of the app when using HTTPS or a public hostname.

## Encryption and retention

Enclosed is designed for client-side encrypted notes. The server stores encrypted
payloads and the metadata required for expiry and delivery. A note link is still a
secret: treat it like a password and do not publish it in logs or dashboards.

The cleanup options control automatic expiry. The `allow_no_expiration` option is
enabled by default for compatibility with the Enclosed UI; disable it if every note
must have an expiry policy.

## Upstream and versions

The scheduled `Follow Enclosed upstream` workflow checks the latest upstream GitHub
release every day and is also manually dispatchable. A new upstream release starts
at `<upstream>-dev1`; an on-demand rebuild of the same upstream release increments
the suffix (`-dev2`, `-dev3`, ...). A changed source version automatically commits to
`dev`, which starts the shared `hass-workflows` build and experimental release.
