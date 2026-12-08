# Enclosed Home Assistant App

[🇬🇧 English](README.md) · **🇩🇪 Deutsch**

Eine experimentelle Home-Assistant-App, die die Open-Source-Software
[Enclosed](https://github.com/CorentinTh/enclosed) als rootless, persistente App
bereitstellt. Enclosed ist eine clientseitig verschlüsselte Privnotiz-Alternative
zu Privnote mit meinem üblichen seb5594-Footer und Home-Assistant-Paket.

## Highlights

- Web-UI und API laufen auf meinem Markenzeichen-Port **5594**.
- Der exakte Upstream-Release wird gebaut und reproduzierbar um den eigenen Footer ergänzt.
- Der Node.js-Prozess läuft unprivilegiert als UID/GID `65532`.
- Notizdaten liegen unter `/data/enclosed`; das JWT-Secret wird unter `/data` erhalten.
- Builds, Checks, GHCR-Veröffentlichung und experimentelle Releases laufen über
  [`hass-workflows`](https://github.com/seb5594/hass-workflows).
- Ein täglicher Upstream-Check und ein manueller On-demand-Build sind enthalten.

## Installation

Füge dieses Repository als Home-Assistant-App-Repository hinzu:

`https://github.com/seb5594/Home-Assistant-Enclosed-App`

Installiere **Enclosed** und öffne die Web-UI über Home Assistant oder den
generierten Link auf Port 5594.

## Versionierung und Upstream

Der erste Build eines Upstream-Releases heißt `<upstream>-dev1`, zum Beispiel
`1.16.1-dev1`. Ein neuer Upstream startet wieder mit `-dev1`; ein manueller
On-demand-Rebuild desselben Releases erhöht den Suffix auf `-dev2`, `-dev3` usw.
Der Workflow `Follow Enclosed upstream` schreibt Aktualisierungen auf `dev` und
startet damit die gemeinsame Build-/Release-Pipeline.

Die App ist bewusst als **experimental** gekennzeichnet. Sichere `/config` und
behandle Notiz-Links wie Passwörter.

Details zu Speicherung, Authentifizierung und Updates stehen in
[enclosed/DOCS.md](enclosed/DOCS.md).
