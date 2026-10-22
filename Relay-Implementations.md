![Relay software that is alive in 2026](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Relay-Implementations.svg)

This page lists the relay software that is maintained in 2026. Use it to pick a relay to run, or a framework to build your own. To get one running, go to [Run a relay](Tutorials).

**Jump to:** [Which one?](#-which-one-should-i-pick) · [General-purpose](#general-purpose-relays) · [Frameworks](#-frameworks-build-your-own-relay) · [Personal and community](#personal-and-community-relays) · [Dead or archived](#-dead-or-archived)

## 🚀 Which one should I pick?

| You want… | Use |
|---|---|
| A local relay for dev and tests | `nak serve` ([nak](NAK)) |
| A fast public relay with sync | **strfry** |
| A simple single-binary relay on SQLite | **nostr-rs-relay** |
| Postgres, paid admission, Tor/I2P out of the box | **nostream** |
| Your own relay logic in Go (custom policies, auth, storage) | **khatru** |
| A personal relay with inbox, outbox, DMs and media | **HAVEN** |
| A relay on your Android phone | **Citrine** |
| A web-of-trust filtered relay | **WoT relay** |
| An invite-only community relay | **pyramid** or **zooid** |
| A media server | a **Blossom** server (see below) |

## General-purpose relays

Production relays, plus two dev/test relays at the end of the table. Status is the last push or release on the canonical repo.

🟢 active (commit or release in the last ~6 months) · 🟡 quiet (6–12 months) · 🔴 archived, dead or unmaintained · checked Oct 2026

| Relay | Status | Notes |
|---|---|---|
| [strfry](https://github.com/hoytech/strfry)<br><sub>C++ · LMDB</sub> | 🟢 1.1.3 | Runs relay.damus.io. Negentropy sync (NIP-77), streaming, plugins, router. |
| [nostr-rs-relay](https://sr.ht/~gheartsfield/nostr-rs-relay/)<br><sub>Rust · SQLite or Postgres</sub> | 🟢 0.10.0 | Canonical repo is on sourcehut. [GitHub](https://github.com/scsibug/nostr-rs-relay) is a mirror. |
| [nostream](https://github.com/cameri/nostream)<br><sub>TypeScript · Postgres + Redis</sub> | 🟢 3.6.2 | Docker Compose setup, payments (ZEBEDEE, LNbits, Nodeless, OpenNode), Tor and I2P. |
| [chorus](https://github.com/mikedilger/chorus)<br><sub>Rust · built-in store</sub> | 🟡 Apr 2026 | Personal relay by default. Built-in Blossom server, NIP-86 management API. The author has marked Gossip idle, so check activity before you depend on it. |
| [rnostr](https://github.com/rnostr/rnostr)<br><sub>Rust · LMDB</sub> | 🟢 Jun 2026 | Official Docker image `rnostr/rnostr`. |
| [cagliostr](https://github.com/mattn/cagliostr)<br><sub>C++ · SQLite or Postgres</sub> | 🟢 | Small and fast. |
| [grain](https://github.com/0ceanSlim/grain)<br><sub>Go · LMDB</sub> | 🟢 | Configurable relay with a dashboard. |
| [nostrcheck-server](https://github.com/quentintaranpino/nostrcheck-server)<br><sub>TypeScript · MariaDB</sub> | 🟢 | Relay, Blossom/NIP-96 file hosting and NIP-05 in one. |
| [servus](https://github.com/servus-social/servus)<br><sub>Rust · built-in store</sub> | 🟢 | Relay, personal website and Blossom server in one binary. |
| [HORNETS](https://github.com/HORNET-Storage/HORNETS-Nostr-Relay)<br><sub>Go · Badger + SQLite</sub> | 🟢 | Relay with a dashboard; paid, public or invite-only modes. |
| [wisp](https://github.com/privkeyio/wisp)<br><sub>Zig · LMDB</sub> | 🟢 | New. "Spider mode" syncs notes from people you follow. |
| [nosflare](https://github.com/Spl0itable/nosflare)<br><sub>JavaScript · Durable Objects + D1</sub> | 🟢 Jun 2026 | Serverless relay on Cloudflare Workers. |
| [NNostr](https://github.com/Kukks/NNostr)<br><sub>C# · Postgres</sub> | 🟢 | .NET relay and client library. |
| [nak serve](NAK)<br><sub>Go · memory</sub> | 🟢 v0.21.2 | Dev/test relay. Add `--negentropy`, `--blossom` or `--grasp` ([GRASP](Glossary)). |
| [fonstr](fonstr)<br><sub>JavaScript · memory</sub> | 🟢 0.0.25 | Dev/test relay via `npx`, 1,000 events in memory. Not NIP-11 compliant in 0.0.25. For Android, use [Citrine](#personal-and-community-relays). |

## 🧱 Frameworks: build your own relay

| Framework | Status | Notes |
|---|---|---|
| **khatru**<br><sub>Go</sub> | 🟢 | The standard way to write a custom relay. [Docs](https://pkg.go.dev/fiatjaf.com/nostr/khatru), [source](https://gitworkshop.dev/fiatjaf.com/nostrlib). Includes eventstores (LMDB, Bolt, mmm), Blossom and NIP-29 helpers. |
| [rely](https://github.com/pippellia-btc/rely)<br><sub>Go</sub> | 🟢 v1.5.2 | Alternative Go relay framework. |
| [nostr-relay](https://github.com/CodyTseng/nostr-relay)<br><sub>TypeScript</sub> | 🟢 | The README calls it WIP. Also packaged as the desktop app [nostr-relay-tray](https://github.com/CodyTseng/nostr-relay-tray). |
| [relayer](https://github.com/fiatjaf/relayer)<br><sub>Go</sub> | 🟢 v2.3.1 | The older framework by the same author, still getting updates. Most new relays use khatru. |

khatru moved: the GitHub repo is archived and the code lives in `fiatjaf.com/nostr` (details in [Libraries](Libraries)). The API changed a little, for example `StoreEvent` now takes `nostr.Event` by value. A tested minimal relay is in [Run a relay](Tutorials#-khatru-write-your-own-relay).

## Personal and community relays

| Relay | Status | Notes |
|---|---|---|
| [HAVEN](https://github.com/barrydeen/haven) | 🟢 v1.2.2 | Four relays in one (private, chat, inbox, outbox) plus Blossom. Moved from `bitvora/haven` (redirects). |
| [Citrine](https://github.com/greenart7c3/Citrine) | 🟢 v3.2.0 | A relay that runs on Android. Zapstore, F-Droid, Obtainium or GitHub releases. |
| [WoT relay](https://github.com/barrydeen/wot-relay) | 🟡 v0.2.1, Apr 2026 | Only accepts notes from your web of trust. Moved from `bitvora/wot-relay`. |
| [chronicle](https://github.com/dtonon/chronicle) | 🟢 | Personal outbox relay with WoT spam protection. |
| [pyramid](https://github.com/fiatjaf/pyramid) | 🟢 | Invite-tree community relay with sub-relays. Built on khatru. |
| [zooid](https://gitea.coracle.social/coracle/zooid) | 🟢 | Multi-tenant relay for Flotilla groups (NIP-29, 43, 86). Replaces frith/triflector. The GitHub copy is archived. |

For media, use a **Blossom** server: [blossom-server](https://github.com/hzrd149/blossom-server) (TypeScript/Deno), [route96](https://github.com/v0l/route96) (Rust), or the one built into HAVEN, chorus, servus or nostrcheck-server. The spec is at [hzrd149/blossom](https://github.com/hzrd149/blossom). Quick starts are in [Run a relay](Tutorials#-blossom-media-servers).

## 🪦 Dead or archived

You may have arrived from an old link. These are no longer maintained:

| Project | Status |
|---|---|
| [saltivka](https://github.com/viktorvsk/saltivka) (Ruby) | 🔴 No commits since Jan 2024. |
| [pyrelay](https://github.com/johnny423/pyrelay) (Python) | 🔴 No commits since Apr 2023. |
| [nostr-relay on PyPI](https://pypi.org/project/nostr-relay/) (Python) | 🔴 Last release Jun 2024. `pip install nostr-relay` fails to build on Python 3.14. |
| [hyper-nostr](https://github.com/Ruulul/hyper-nostr) | 🔴 No commits since May 2023. See [hyper-nostr](hyper-nostr). |
| [relay29](https://github.com/fiatjaf/relay29) | 🔴 Archived. Use `fiatjaf.com/nostr/nip29` or zooid. |
| frith / triflector | 🔴 Deprecated. Use zooid. |
| khatru on GitHub, go-nostr | 🔴 Archived. Use `fiatjaf.com/nostr`. |

## 📚 See also

- [Run a relay](Tutorials): copy-paste quick starts.
- [Relay explorers](Relay-Explorers): find live relays and check what they support.
- [NIP-11](https://github.com/nostr-protocol/nips/blob/master/11.md): the relay information document every relay should serve.

---

**← [Social graph](Social-Graph)** &nbsp;·&nbsp; **Next: [Run a relay →](Tutorials)**
