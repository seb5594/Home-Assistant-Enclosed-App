ARG BUILD_FROM=ghcr.io/seb5594/home-assistant-base:3.25

# renovate: datasource=repology depName=alpine_3_25/jq
ARG JQ_VERSION=1.8.2-r0
# renovate: datasource=repology depName=alpine_3_22/jq
ARG JQ_VERSION_LEGACY=1.8.2-r0

FROM ${BUILD_FROM}

RUN apk add --no-cache jq

ARG BUILD_VERSION=0.1.0
LABEL io.hass.version="${BUILD_VERSION}" \
    io.hass.type="addon" \
    org.opencontainers.image.title="Home Assistant App: Example App" \
    org.opencontainers.image.version="${BUILD_VERSION}" \
    org.opencontainers.image.source="https://github.com/seb5594/Home-Assistant-App-Template"

COPY run.sh entrypoint.sh /
RUN chmod a+x /run.sh /entrypoint.sh

ENTRYPOINT [ "/bin/bash", "/entrypoint.sh" ]
CMD [ "/run.sh" ]
