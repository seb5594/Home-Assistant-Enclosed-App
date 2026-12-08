#!/command/with-contenv sh
set -eu

mkdir -p /data/enclosed /run/enclosed

node - <<'EOF'
const fs = require('fs');
const crypto = require('crypto');

const optionsPath = '/data/options.json';
const secretFile = '/data/.jwt_secret';
const envOutPath = '/run/enclosed/env';

let opts = {};
if (fs.existsSync(optionsPath)) {
  opts = JSON.parse(fs.readFileSync(optionsPath, 'utf8'));
}

const boolVal = (key, fallback) => (typeof opts[key] === 'boolean' ? opts[key] : fallback) ? 'true' : 'false';
const strVal = (key, fallback) => opts[key] !== undefined && opts[key] !== null ? String(opts[key]) : fallback;
const intVal = (key, fallback) => {
  const value = Number(opts[key]);
  return Number.isFinite(value) && value > 0 ? String(Math.trunc(value)) : String(fallback);
};

let jwtSecret = strVal('authentication_jwt_secret', '').trim();
if (!jwtSecret) {
  if (fs.existsSync(secretFile)) {
    jwtSecret = fs.readFileSync(secretFile, 'utf8').trim();
  }
  if (!jwtSecret) {
    jwtSecret = crypto.randomBytes(32).toString('hex');
    fs.writeFileSync(secretFile, jwtSecret + '\n', { mode: 0o600 });
  }
}

const allowedTtl = new Set(['3600', '86400', '604800', '2592000']);
let ttl = strVal('default_note_ttl_seconds', '3600');
if (!allowedTtl.has(ttl)) {
  ttl = '3600';
}

const envMap = {
  PORT: '5594',
  SERVER_USE_HTTPS: 'false',
  STORAGE_DRIVER_FS_LITE_PATH: '/data/enclosed',
  PUBLIC_DEFAULT_DELETE_NOTE_AFTER_READING: boolVal('default_delete_after_reading', false),
  PUBLIC_DEFAULT_NOTE_TTL_SECONDS: ttl,
  PUBLIC_IS_SETTING_NO_EXPIRATION_ALLOWED: boolVal('allow_no_expiration', true),
  PUBLIC_DEFAULT_NOTE_NO_EXPIRATION: boolVal('default_no_expiration', false),
  NOTES_MAX_ENCRYPTED_PAYLOAD_LENGTH: intVal('max_encrypted_payload_length', 52428800),
  TASK_DELETE_EXPIRED_NOTES_ENABLED: boolVal('delete_expired_notes_enabled', true),
  TASK_DELETE_EXPIRED_NOTES_CRON: strVal('delete_expired_notes_cron', '0 * * * *'),
  TASK_DELETE_EXPIRED_NOTES_RUN_ON_STARTUP: boolVal('delete_expired_notes_run_on_startup', true),
  PUBLIC_IS_AUTHENTICATION_REQUIRED: boolVal('authentication_required', false),
  AUTHENTICATION_JWT_SECRET: jwtSecret,
  AUTHENTICATION_JWT_DURATION_SECONDS: intVal('authentication_jwt_duration_seconds', 604800),
  PUBLIC_BASE_API_URL: strVal('public_base_api_url', '/') || '/',
};

const authUsers = strVal('authentication_users', '').trim();
if (authUsers) {
  envMap.AUTHENTICATION_USERS = authUsers;
}

const corsOrigins = strVal('cors_origins', '').trim();
if (corsOrigins) {
  envMap.SERVER_CORS_ORIGINS = corsOrigins;
}

const shellEscape = value => "'" + String(value).replace(/'/g, "'\\''") + "'";
const lines = Object.entries(envMap).map(([key, value]) => `${key}=${shellEscape(value)}`);
fs.writeFileSync(envOutPath, lines.join('\n') + '\n', { mode: 0o640 });
EOF

chown -R 65532:65532 /data/enclosed /run/enclosed
