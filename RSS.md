![RSS and Atom feeds on Nostr](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-RSS.svg)

Bridges that read RSS or Atom feeds and publish each new item as a Nostr note, so people can follow a blog or news site from a Nostr client. Pick atomstr to host many feeds for other people, or nostrss to post your own feeds under your own keys.

## 🧰 Bridges

🟢 active (commit or release in the last ~6 months) · 🟡 quiet (6–12 months) · 🔴 archived, dead or unmaintained · checked Oct 2026

| Bridge | Status | Best for |
|---|---|---|
| [atomstr](https://github.com/psic4t/atomstr)<br><sub>Go</sub> | 🟡 Mar 2026 | A public gateway: anyone adds a feed in a web portal, and each feed gets its own Nostr profile with NIP-05. |
| [nostrss](https://github.com/Asone/nostrss)<br><sub>Rust</sub> | 🟡 Mar 2026 | Posting chosen feeds from your own profiles, on a cron schedule, with custom templates. Last release v1.1.0 (Jan 2025). |

## 📦 atomstr

atomstr fetches feeds, creates a Nostr profile (with NIP-05) for each one, and posts new entries to the relays you choose. Follow a feed by following its profile. The author runs a test instance at [atomstr.data.haus](https://atomstr.data.haus); please don't hammer it.

From the [README](https://github.com/psic4t/atomstr): the preferred setup is the repo's `docker-compose.yaml`. It ships with Traefik labels, which you can remove if you use nginx or HAProxy. Or build it yourself with `make`. Settings are environment variables, for example:

| Variable | Default |
|---|---|
| `RELAYS_TO_PUBLISH_TO` | `wss://nostr.data.haus`<br><sub>comma-separated</sub> |
| `NIP05_DOMAIN` | `atomstr.data.haus` |
| `WEBSERVER_PORT` | `8061` |
| `FETCH_INTERVAL` | `15m` |
| `DB_PATH` | `./atomstr.db` |

Manage feeds from the command line:

```bash
# add a feed
docker exec -it atomstr ./atomstr -a https://my.feed.org/rss

# list feeds, with status
docker exec -it atomstr ./atomstr -l

# delete a feed
docker exec -it atomstr ./atomstr -d https://my.feed.org/rss
```

Use the GitHub repo; the sourcehut one (`git.sr.ht/~psic4t/atomstr`) is older, and `github.com/fiatjaf/atomstr` no longer exists.

## 📦 nostrss

nostrss bridges feeds to Nostr and has a CLI to manage a running instance. Download a binary for Linux (x86_64, ARM) or NetBSD from the [releases page](https://github.com/Asone/nostrss/releases). There are no official macOS or Windows builds.

From the [core README](https://github.com/Asone/nostrss/blob/main/nostrss-core/README.md):

```bash
nostrss --relays relays.yaml --feeds rss.yaml \
  --profiles profiles.yaml --update true
```

- Files can be YAML or JSON. Examples are in `nostrss-core/src/fixtures/`.
- Each feed has an `id`, `name`, `url` and a cron `schedule`, plus optional `profile`, `tags` and `template`.
- The default identity comes from environment variables such as `NOSTR_PK` (see [`.env.dist`](https://github.com/Asone/nostrss/blob/main/.env.dist)). If you leave it empty, a random key is generated. Profiles in `profiles.yaml` carry their own `private_key`, so keep that file out of git.

## 🧱 Do it yourself

A feed item is just a kind 1 note (or a kind 30023 long-form article). You can post one with [nak](NAK) from a script:

```bash
nak event -k 1 -c 'New post: Hello world https://example.com/hello' ws://localhost:10547
```

Run `nak serve` first to try it locally, then point it at your real relays. nak signs with the key in `$NOSTR_SECRET_KEY`; see [nak](NAK) for setting it without leaking it into shell history.

---

**← [fonstr](fonstr)** &nbsp;·&nbsp; **Next: [Algorithms →](Algorithms)**
