# syntax=docker/dockerfile:1

ARG BUILD_FROM=ghcr.io/seb5594/home-assistant-base:3.25-2026.11.1
ARG BUILD_VERSION=1.16.1-dev4
ARG ENCLOSED_VERSION=1.16.1

FROM node:26.12.1-alpine AS builder

ARG ENCLOSED_VERSION

RUN apk add --no-cache git \
    && npm install --global pnpm@12.15.0 --ignore-scripts

WORKDIR /src
RUN git clone --depth 1 --branch "v${ENCLOSED_VERSION}" \
    https://github.com/CorentinTh/enclosed.git .

COPY customize-upstream.mjs /tmp/customize-upstream.mjs
RUN node /tmp/customize-upstream.mjs \
    /src/packages/app-client/src/modules/ui/layouts/app.layout.tsx \
    /src/packages/app-client/vite.config.ts \
    /src/packages/app-client/src/index.tsx \
    /src/packages/app-client/src/modules/shared/http/http-client.models.ts \
    /src/packages/app-client/src/locales/locales.ts \
    /src/packages/app-client/src/modules/i18n/i18n.provider.tsx

RUN pnpm install --frozen-lockfile --ignore-scripts \
    && pnpm --filter @enclosed/crypto run build \
    && pnpm --filter @enclosed/lib run build \
    && pnpm --filter @enclosed/app-client run build \
    && pnpm --filter @enclosed/app-server run build:node

# Home Assistant's pinned Alpine/s6 base is the runtime. Node.js is installed
# from that base's repository so the app remains rootless and backup-friendly.
# hadolint ignore=DL3065 # Keep the requested target platform explicit for local Supervisor builds.
FROM --platform=$TARGETPLATFORM ${BUILD_FROM}

ARG BUILD_VERSION

RUN apk add --no-cache nodejs \
    && addgroup -g 65532 -S enclosed \
    && adduser -u 65532 -S -G enclosed -H -D enclosed

WORKDIR /app
ENV NODE_ENV=production

COPY --from=builder --chown=65532:65532 /src/packages/app-client/dist ./public
COPY --from=builder --chown=65532:65532 /src/packages/app-server/dist-node/index.cjs ./index.cjs
COPY rootfs /

RUN chmod 0755 \
        /etc/s6-overlay/scripts/init-enclosed.sh \
        /etc/s6-overlay/s6-rc.d/init-enclosed/up \
        /etc/s6-overlay/s6-rc.d/init-enclosed/run \
        /etc/s6-overlay/s6-rc.d/enclosed/run

EXPOSE 5594
