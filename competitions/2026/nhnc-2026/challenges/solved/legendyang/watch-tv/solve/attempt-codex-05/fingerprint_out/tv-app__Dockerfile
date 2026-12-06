FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive DISPLAY=:99 LC_NUMERIC=C

RUN apt-get update && apt-get install -y --no-install-recommends \
    xvfb x11vnc novnc python3-websockify net-tools \
    libqt6svg6 qt6-svg-dev libxcb-cursor0 libgl1-mesa-dri libegl1 \
    perl curl ca-certificates mpv libmpv-dev \
    libclone-perl liblwp-protocol-https-perl libjson-xs-perl \
    libnet-ssleay-perl libio-socket-ssl-perl libwww-perl \
    fonts-noto-cjk-extra fonts-noto-color-emoji \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY dist/tv-app /app/tv-app
COPY start.sh /app/start.sh
RUN chmod +x /app/start.sh
EXPOSE 6080
CMD ["/app/start.sh"]
