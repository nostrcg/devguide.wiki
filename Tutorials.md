![Run a relay in minutes](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Tutorials.svg)

Copy-paste quick starts for the relays and media servers that are maintained in 2026. Use this page when you have picked a relay and want it running. To choose one, see [Relay software](Relay-Implementations). Each section says whether its commands were **tested** on Linux in Oct 2026 or copied from the project's current README.

**Jump to:** [nak serve](#-nak-serve-dev-and-test) · [Public relays](#%EF%B8%8F-public-relays) · [khatru](#-khatru-write-your-own-relay) · [Personal relays](#%EF%B8%8F-personal-relays) · [Blossom](#-blossom-media-servers) · [Sync](#-sync-two-relays) · [Before you go public](#before-you-go-public)

> [!NOTE]
> Every relay below speaks plain `ws://`, and some listen on all interfaces, not only localhost. To serve `wss://` on a domain, put it behind [a reverse proxy](Reverse-Proxy) that handles TLS.

## 🧪 nak serve (dev and test)

**Tested.** An in-memory relay at `ws://localhost:10547`. Nothing is saved when it stops. Add `--negentropy` for NIP-77 sync or `--blossom` for a media server on the same port.

```bash
nak serve
```

Install, flags and more examples: [nak](NAK).

On Node.js, `npx fonstr` is a similar in-memory dev relay at `ws://localhost:4444/relay` (1,000 events max, NIP-11 only at `/relay/info`).
Use the positional port (`npx fonstr 8080`), not `--port`. Details: [fonstr](fonstr).

## 🖥️ Public relays

### strfry

From the [strfry README](https://github.com/hoytech/strfry). Build on Debian/Ubuntu:

```bash
sudo apt install -y git g++ make libssl-dev zlib1g-dev \
  liblmdb-dev libflatbuffers-dev libsecp256k1-dev libzstd-dev
git clone https://github.com/hoytech/strfry && cd strfry/
git submodule update --init
make setup-golpe
make -j4

# reads ./strfry.conf, stores data in ./strfry-db/
./strfry relay
```

The default `strfry.conf` listens on `127.0.0.1:7777`. Change `relay.bind` to `0.0.0.0` only if you are not using a reverse proxy on the same machine.

Docker: strfry has no official image. The repo ships a `Dockerfile` and `sample-docker-compose.yaml`. The most-used community image is [dockurr/strfry](https://hub.docker.com/r/dockurr/strfry); from its README:

```bash
docker run -it --rm --name strfry -p 7777:7777 \
  -v "${PWD:-.}/strfry-db:/app/strfry-db" \
  -v "${PWD:-.}/strfry.conf:/etc/strfry.conf" \
  --stop-timeout 120 docker.io/dockurr/strfry
```

Sync with another relay over negentropy. Always pass `--dir`: current strfry defaults to `both` (it also uploads), although its README says a plain `sync` downloads.

```bash
# download only what you are missing
./strfry sync wss://relay.example.com --dir down

# both directions
./strfry sync wss://relay.example.com --dir both

# only some events
./strfry sync wss://relay.example.com --dir down --filter '{"kinds":[0]}'
```

Production notes: [docs/DEPLOYMENT.md](https://github.com/hoytech/strfry/blob/master/docs/DEPLOYMENT.md).

### nostr-rs-relay

The canonical repo is on [sourcehut](https://sr.ht/~gheartsfield/nostr-rs-relay/). From the [Docker Hub README](https://hub.docker.com/r/scsibug/nostr-rs-relay):

```bash
mkdir data
docker run -it -p 7000:8080 \
  --mount src=$(pwd)/data,target=/usr/src/app/db,type=bind \
  scsibug/nostr-rs-relay:latest
```

The relay is now at `ws://localhost:7000`. To change settings, copy the sample [`config.toml`](https://github.com/scsibug/nostr-rs-relay/blob/master/config.toml) and add `--mount src=$(pwd)/config.toml,target=/usr/src/app/config.toml,type=bind`.

Without Docker (from the repo README). It listens on `0.0.0.0:8080`, all interfaces:

```bash
sudo apt-get install build-essential cmake protobuf-compiler \
  pkg-config libssl-dev
git clone -q https://git.sr.ht/~gheartsfield/nostr-rs-relay
cd nostr-rs-relay
cargo build -q -r
RUST_LOG=warn,nostr_rs_relay=info ./target/release/nostr-rs-relay
```

### nostream

From the [nostream README](https://github.com/cameri/nostream). It runs Postgres and Redis with Docker Compose. Install Docker from the [official guide](https://docs.docker.com/engine/install/); the README says Snap, Brew and Debian-repo Docker are not supported. The `nostream` command is installed with pnpm (`npm i -g pnpm` if you don't have it).

```bash
git clone https://github.com/Cameri/nostream.git
cd nostream
echo "SECRET=$(openssl rand -hex 128)" > .env

# installs the nostream command from the checkout
pnpm add -g .

# or: nostream start --tor | --i2p
nostream start
nostream stop
```

To get nginx and a Let's Encrypt certificate in one step:

```bash
RELAY_DOMAIN=relay.example.com CERTBOT_EMAIL=you@example.com \
  nostream start --nginx
```

The old `./scripts/start` scripts are gone. They are now `nostream start`, `nostream stop`, `nostream update` and so on. See [CLI.md](https://github.com/Cameri/nostream/blob/main/CLI.md).

## 🧱 khatru: write your own relay

**Tested** with Go 1.27, Oct 2026. khatru is how you write a relay with your own rules. It now lives in the `fiatjaf.com/nostr` module (the old repo is archived, see [Libraries](Libraries)). This is the `basic-lmdb` example from the repo, with a name, a local data path and one policy. It needs Go 1.25+ and a C compiler (LMDB uses cgo).

```bash
mkdir myrelay && cd myrelay
go mod init myrelay
go get fiatjaf.com/nostr@master
```

`main.go`:

```go
package main

import (
	"fmt"
	"net/http"
	"os"

	"fiatjaf.com/nostr/eventstore/lmdb"
	"fiatjaf.com/nostr/khatru"
	"fiatjaf.com/nostr/khatru/policies"
)

func main() {
	relay := khatru.NewRelay()
	relay.Info.Name = "my relay"
	relay.Info.Description = "a khatru test relay"

	db := &lmdb.LMDBBackend{Path: "./data"}
	os.MkdirAll(db.Path, 0o755)
	if err := db.Init(); err != nil {
		panic(err)
	}
	relay.UseEventstore(db, 400)

	// accept only profiles, notes and follow lists
	relay.OnEvent = policies.RestrictToSpecifiedKinds(
		false, 0, 1, 3)

	// localhost only: put a reverse proxy in front
	fmt.Println("running on 127.0.0.1:3334")
	http.ListenAndServe("127.0.0.1:3334", relay)
}
```

```bash
go mod tidy
go run .
```

In another terminal:

```bash
# accepted
nak event -c 'hello khatru' ws://localhost:3334

# rejected: "blocked: received event kind 7 not allowed"
nak event -k 7 -c '+' ws://localhost:3334
```

> [!IMPORTANT]
> khatru takes the client IP from `X-Forwarded-For` if the header is present, whoever sent it. Rate limits and bans then trust that value. Keep it bound to `127.0.0.1` and expose it only through a proxy that **overwrites** `X-Forwarded-For` (see [Reverse proxy](Reverse-Proxy)).

`relay.OnRequest` filters queries the same way. More ready-made rules are in `khatru/policies`, and more examples (Blossom, [GRASP](Glossary) git hosting, exclusive access) are in [`khatru/examples`](https://gitworkshop.dev/fiatjaf.com/nostrlib) and the [package docs](https://pkg.go.dev/fiatjaf.com/nostr/khatru).

## 🖥️ Personal relays

### HAVEN

From the [HAVEN README](https://github.com/barrydeen/haven). Download the tarball for your platform from the [releases page](https://github.com/barrydeen/haven/releases), then:

```bash
mkdir haven
tar -xzf haven_[Platform]_[Architecture].tar.gz -C haven
cd haven
# then set OWNER_NPUB and the relay settings in .env
cp .env.example .env
cp relays_import.example.json relays_import.json
cp relays_blastr.example.json relays_blastr.json
./haven
```

It listens on `localhost:3355`:

| Path | Relay |
|---|---|
| `/` | outbox, plus the Blossom server |
| `/private` | private notes |
| `/chat` | encrypted DMs and group chat from your web of trust |
| `/inbox` | mentions and replies |
| `/admin` | management dashboard (log in with a NIP-07 extension) |

`./haven import` pulls your old notes from other relays. HAVEN is built on khatru, so the `X-Forwarded-For` warning above applies. The README has systemd, nginx, Apache and Caddy setups. Docker comes from community projects such as [haven-docker](https://github.com/HolgerHatGarKeineNode/haven-docker).

### Citrine (Android)

[Citrine](https://github.com/greenart7c3/Citrine) runs a relay on your phone so that Android Nostr clients can read and write to it. Install it from [Zapstore](https://zapstore.dev/), [F-Droid](https://f-droid.org/packages/com.greenart7c3.citrine/), Obtainium or the [GitHub releases](https://github.com/greenart7c3/Citrine/releases). You set the port, start and stop the relay, and export or import the database from inside the app.

## 📦 Blossom media servers

Blossom stores files by their SHA-256 hash. Clients find a user's servers from their kind 10063 list. Spec: [hzrd149/blossom](https://github.com/hzrd149/blossom).

**nak (dev), tested.** `nak serve --blossom` serves blobs on the relay port. `--sec 01` is private key 1, which everyone knows: fine for a local test, never for a real server.

```bash
nak serve --blossom
nak blossom --server http://localhost:10547 --sec 01 \
  upload ./photo.jpg
```

**blossom-server** (TypeScript, Deno 2), from the [README](https://github.com/hzrd149/blossom-server):

```bash
git clone https://github.com/hzrd149/blossom-server.git
cd blossom-server
# then set port, publicDomain and storage in config.yml
cp config.example.yml config.yml
# listens on port 3000
docker compose up --build
```

**route96** (Rust), from the [README](https://github.com/v0l/route96):

```bash
docker run --rm -it \
  -p 8000:8000 \
  -v ./config.yaml:/app/config.yaml \
  -e "RUST_LOG=info" \
  voidic/route96
```

HAVEN, chorus, servus and nostrcheck-server also have built-in Blossom servers.

## 🔌 Sync two relays

**Tested.** Both relays must support NIP-77 negentropy (strfry does; `nak serve` does with `--negentropy`). If either side lacks it, `nak sync` hangs with no error, so wrap it in `timeout`.

`nak sync` is **two-way**: each relay receives whatever the other has. Syncing a local test relay with a public one uploads your test events to it.

```bash
timeout 60 nak sync ws://localhost:10547 wss://relay.example.com
```

## Before you go public

- **TLS and a reverse proxy** that passes WebSocket upgrades and overwrites `X-Forwarded-For`: [Reverse proxy](Reverse-Proxy).
- **A NIP-11 document** with a name, description, contact and your pubkey. Check it with `curl -H 'Accept: application/nostr+json' https://relay.example.com`.
- **Backups** of the data directory (LMDB, SQLite or Postgres), tested by restoring once.
- **Rate limits and size limits**, and the relay reading the real client IP from the proxy.
- **A write policy.** An open public relay fills with spam within days. Decide up front: web of trust (wot-relay, chronicle), [NIP-42](https://github.com/nostr-protocol/nips/blob/master/42.md) AUTH plus an allow-list, or paid admission (nostream, relay.tools).
- **An abuse process.** Public relays and Blossom servers will receive illegal content. Publish a contact in NIP-11, act on reports (kind 1984, [NIP-56](https://github.com/nostr-protocol/nips/blob/master/56.md)) and takedown requests, and know your host's and jurisdiction's rules before you accept media.
- **An admin key** if your relay supports [NIP-86](https://github.com/nostr-protocol/nips/blob/master/86.md) management, kept off the server.

Then pick a host: [Hosting](Hosting).

---

**← [Relay software](Relay-Implementations)** &nbsp;·&nbsp; **Next: [Reverse proxy →](Reverse-Proxy)**
