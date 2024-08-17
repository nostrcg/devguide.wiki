## Run a relay in python

```bash
pip install nostr-relay
nostr-relay serve
```

## Strfry Usage

- https://github.com/hoytech/strfry#usage

## Nostream Quick Start

- https://github.com/Cameri/nostream#quick-start-docker-compose

## nostr-rs-relay

```bash
docker pull scsibug/nostr-rs-relay
docker run -p 4445:8080 scsibug/nostr-rs-relay
```

```bash
$ docker run -it -p 7000:8080 \
  --mount src=$(pwd)/config.toml,target=/usr/src/app/config.toml,type=bind \
  --mount src=$(pwd)/data,target=/usr/src/app/db,type=bind \
  nostr-rs-relay
```

## Run a test relay with fonstr

```bash
npx fonstr
```

## Syncing relays with NAK

- https://habla.news/u/alex@gleasonator.dev/nak-sync

## Other guides

- https://andreneves.xyz/p/set-up-a-nostr-relay-server-in-under
- https://andreneves.xyz/p/how-to-setup-a-paid-nostr-relay
- https://relayrunner.org/relay/install/
