#!/usr/bin/env bash
set -Eeuo pipefail

test -x /etc/s6-overlay/scripts/init-enclosed.sh
test -x /etc/s6-overlay/s6-rc.d/enclosed/run
node --version >/dev/null

mkdir -p /data
printf '%s\n' '{"default_note_ttl_seconds":3600}' > /data/options.json
/etc/s6-overlay/scripts/init-enclosed.sh

grep -qx "PORT='5594'" /run/enclosed/env
grep -qx "STORAGE_DRIVER_FS_LITE_PATH='/data/enclosed'" /run/enclosed/env
test -s /data/.jwt_secret
echo 'PASS: rootless Enclosed runtime configuration is generated'
