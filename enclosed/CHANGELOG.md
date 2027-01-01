# Changelog

## 1.16.1-dev5

* Rebuild on Home Assistant Base `3.25-2026.12.0` without changing the upstream Enclosed version or runtime configuration.

## 1.16.1-dev4

* Use the target platform when selecting the pinned Home Assistant base image.
* Make English the default UI language and keep German as the only secondary locale for German system/browser preferences.

## 1.16.1-dev3

* Enabled Home Assistant Ingress on port `5594`.
* Made the UI assets, router and API paths work behind the Home Assistant Ingress prefix.

## 1.16.1-dev2

* Pinned the Home Assistant base image to `3.25-2026.11.1`.
* Fixed the s6 oneshot startup command so the app can initialize correctly.

## 1.16.1-dev1

* Initial experimental Home Assistant app based on Enclosed 1.16.1.
* Added rootless s6 startup, persistent `/data/enclosed` storage and automatic JWT secret persistence.
* Added the seb5594 footer, fixed port 5594 and an upstream-following build workflow.
