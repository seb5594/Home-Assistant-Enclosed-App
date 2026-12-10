<!-- header:begin (generated from project metadata) -->
<h1 align="center">
  <img src="https://raw.githubusercontent.com/seb5594/Home-Assistant-Enclosed-App/dev/enclosed/logo.png" alt="Enclosed" width="250" height="100">
  <br>
  Enclosed
</h1>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fseb5594%2FHome-Assistant-Enclosed-App"><img src="https://img.shields.io/static/v1?label=Home%20Assistant&amp;message=Add%20app%20repository&amp;color=18BCF2&amp;logo=homeassistant&amp;logoColor=white&amp;style=for-the-badge" alt="Home Assistant" height="28"></a><br>
  <a href="https://github.com/seb5594/Home-Assistant-Enclosed-App/releases/tag/v1.16.1-dev3"><img src="https://img.shields.io/static/v1?label=app%20version&amp;message=Dev%203&amp;color=1877A5&amp;style=for-the-badge" alt="app version" height="28"></a>
  <img src="https://img.shields.io/static/v1?label=image%20pulls&amp;message=12&amp;color=1877A5&amp;style=for-the-badge" alt="image pulls" height="28"><br>
  <img src="https://img.shields.io/static/v1?label=stage&amp;message=experimental&amp;color=2F855A&amp;style=flat" alt="stage" height="20">
  <img src="https://img.shields.io/static/v1?label=ingress&amp;message=enabled&amp;color=7C3AED&amp;style=flat" alt="ingress" height="20">
  <img src="https://img.shields.io/static/v1?label=arch%20%26%20size&amp;message=amd64%2044.3%20%C2%B7%20aarch64%2044.3%20MiB&amp;color=157F71&amp;style=flat" alt="arch &amp; size" height="20">
  <a href="https://github.com/seb5594/home-assistant-base-multi-arch"><img src="https://img.shields.io/static/v1?label=base%20image&amp;message=3.25-2026.11.1&amp;color=1877A5&amp;style=flat" alt="base image" height="20"></a><br>
  <a href="https://github.com/seb5594/Home-Assistant-Enclosed-App/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/seb5594/Home-Assistant-Enclosed-App/ci.yml?branch=dev&amp;label=checks&amp;style=flat" alt="checks" height="20"></a>
  <img src="https://img.shields.io/static/v1?label=runtime%20tests&amp;message=1%20passed&amp;color=2F855A&amp;style=flat" alt="runtime tests" height="20">
  <a href="https://github.com/seb5594/Home-Assistant-Apps/issues"><img src="https://img.shields.io/github/issues/seb5594/Home-Assistant-Enclosed-App?label=issues&amp;style=flat" alt="issues" height="20"></a><br>
  <a href="https://paypal.me/seb5594"><img src="https://img.shields.io/static/v1?label=Support&amp;message=PayPal&amp;color=0070BA&amp;logo=paypal&amp;logoColor=white&amp;style=for-the-badge" alt="PayPal" height="24"></a>
  <a href="https://buymeacoffee.com/seb5594"><img src="https://raw.githubusercontent.com/seb5594/Home-Assistant-Apps/473dc258f963096745aac327df54950eb9b59066/.github/assets/support-beer.svg" alt="Buy me a beer" height="24"></a><br>
  <a href="https://github.com/seb5594/Home-Assistant-Apps#license"><img src="https://img.shields.io/github/license/seb5594/Home-Assistant-Enclosed-App?label=license&amp;style=flat" alt="license" height="20"></a>
</p>
<!-- header:end -->

**🇬🇧 English** · [🇩🇪 Deutsch](README.de.md)

An experimental Home Assistant app that packages the open-source
[Enclosed](https://github.com/CorentinTh/enclosed) private-note service as a
rootless, persistent, multi-architecture app. It is a client-side encrypted
alternative to Privnote with the Home Assistant packaging and presentation I use
across my projects.

## Highlights

- Runs the Enclosed web UI and API on the signature **port 5594**.
- Builds the exact upstream release and applies a small, reproducible custom footer.
- Runs the Node.js service rootless as UID/GID `65532`.
- Persists encrypted note data below `/data/enclosed` and the generated JWT secret below `/data`.
- Uses the shared [`hass-workflows`](https://github.com/seb5594/hass-workflows) engine for validation,
  multi-architecture builds, GHCR publishing and experimental releases.
- Watches the upstream repository daily and supports an on-demand rebuild from GitHub Actions.

## Install

Add this repository to Home Assistant's app repository list:

`https://github.com/seb5594/Home-Assistant-Enclosed-App`

Install **Enclosed** and open its Web UI through Home Assistant or the generated
port-5594 link.

## Versioning and upstream following

The first build for an upstream version uses `<upstream>-dev1`, for example
`1.16.1-dev1`. A new upstream release starts a new `-dev1` series; each manual
on-demand rebuild of the same release increments the suffix (`-dev2`, `-dev3`, ...).
The scheduled `Follow Enclosed upstream` workflow commits source/version changes
to `dev`, which starts the shared build and release pipeline.

The app is deliberately marked **experimental**. The upstream project and this
wrapper can change behavior between builds; keep backups of `/config` and treat
note links as secrets.

## Configuration

The app exposes Enclosed's core retention, cleanup, authentication, CORS and API
base-path settings in its Home Assistant configuration. For a public deployment,
enable `authentication_required`, configure authorized bcrypt users and put HTTPS
in front of the app with a reverse proxy.

See [enclosed/DOCS.md](enclosed/DOCS.md) for storage, security and update details.

<!-- support:begin (generated, shared text) -->
## Say thanks ☕

I spend a lot of my free time building these projects because I genuinely enjoy turning new Home Assistant ideas into something useful and sharing them with the community. Many of the smart home gadgets I buy end up here sooner or later – preferably local and cloud-free! As much as I enjoy it, there is still a lot of time and work behind each project.

If you like one of my projects or it makes your everyday life a little easier, a GitHub star ⭐, feedback or a hot drink for my next sleepless night would mean a lot to me. Every bit of support keeps me motivated to bring more ideas to life!

[![PayPal](https://img.shields.io/static/v1?label=Support&message=PayPal&color=0070BA&logo=paypal&logoColor=white&style=for-the-badge)](https://paypal.me/seb5594) [![Buy me a beer](https://raw.githubusercontent.com/seb5594/Home-Assistant-Apps/473dc258f963096745aac327df54950eb9b59066/.github/assets/support-beer.svg)](https://buymeacoffee.com/seb5594)
<!-- support:end -->

<!-- license:begin (generated from the license file) -->
## License

[![license](https://img.shields.io/static/v1?label=license&message=Apache-2.0&color=5B6770&style=flat)](LICENSE)

Published under the [Apache License 2.0](LICENSE).
<!-- license:end -->
