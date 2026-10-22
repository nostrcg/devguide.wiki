![Find live relays and see what they support](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Relay-Explorers.svg)

Use these tools to find relays that are up, check which NIPs they support, and measure response times. This page is for client developers choosing relays and for operators checking their own. In 2026 the most reliable source is the raw data itself: NIP-66 monitor events, which you can query with one `nak` command.

## 🧪 Check a single relay by hand

```bash
# NIP-11 info: name, software, supported NIPs, limits
curl -H 'Accept: application/nostr+json' https://relay.primal.net | jq

# does it answer a query?
nak req -k 1 -l 1 wss://relay.primal.net
```

Some relays turn away command-line tools with a 503 or 403 even though they work in clients (see [nak](NAK)). Before you call a relay dead, check its NIP-66 reports below or try a browser client.

## 🧰 Explorer websites

Checked Oct 2026.

| Site | What it does | Status |
|---|---|---|
| [nostr.watch](https://nostr.watch/) | Relay list and status dashboard built on NIP-66. [Source](https://github.com/sandwichfarm/nostr-watch). | Up (alpha UI) |
| [nostrpul.se](https://nostrpul.se/) | Relay status pages that read NIP-66 events from relay.nostr.watch and relaypag.es. | Up |
| [GeoRelays](https://github.com/permissionlesstech/georelays) | Scripts and a dataset: crawl relays from a seed, check which accept BitChat's kind 20000, and estimate where they are hosted. | Up |
| [relay.tools](https://relay.tools/) | Hosted relays paid in sats, with a browser for the relays it hosts. A commercial host, not a neutral explorer. | Up |
| [nostrwat.ch](https://nostrwat.ch/) | Relay status map. relays.xport.top now redirects here. | Up |
| [relays.vercel.app](https://relays.vercel.app/) | Relay list and per-relay view. | Up, operator unknown |
| [nostr.how relays](https://nostr.how/en/relays) | Beginner explanation of relays. Not a monitor. | Up |

> [!WARNING]
> **api.nostr.watch** v1 is dead (502). v2 is a paid API (L402 or Cashu, 2 sats per request). Query NIP-66 events instead, as shown below: it's free.

## 🔌 Query relay monitors yourself (NIP-66)

[NIP-66](https://github.com/nostr-protocol/nips/blob/master/66.md) monitors probe relays and publish what they find as Nostr events:

| Kind | What it is |
|---|---|
| **30166** | One relay's status, re-published by each monitor at regular intervals. Addressable: `d` = the relay URL. |
| **10166** | A monitor's announcement: `frequency` (seconds) and `c` checks it runs (`open`, `read`, `nip11`, `dns`, …). |

Tags on a 30166 report:

- `rtt-open`, `rtt-read`, `rtt-write`: round-trip times in ms
- `N`: supported NIPs
- `R`: requirements (`auth`, `!payment`, …)
- `n`: network (`clearnet`, `tor`, …)
- `T`: relay type
- `t`: topics · `k`: accepted kinds
- `g`: geohash
- `s`: software (used by monitors; not in the NIP text)

Good relays to query, checked Oct 2026: `wss://monitorlizard.nostr1.com` (fresh data from several monitors) and `wss://relay.nostr.watch`.

All commands below were tested on 22 Oct 2026 with nak v0.21.2. **Latest reports on any relay:**

```bash
nak req -k 30166 -l 3 wss://monitorlizard.nostr1.com
```

**Reports about one relay.** Monitors write the `d` tag as a normalized URL with a trailing slash:

```bash
nak req -k 30166 -d wss://nos.lol/ -l 2 \
  wss://monitorlizard.nostr1.com
```

**Relays that support a NIP**, here NIP-77 negentropy, with their connect time:

```bash
nak req -k 30166 -t N=77 -l 10 wss://monitorlizard.nostr1.com \
  | jq -r '[(.tags[]|select(.[0]=="d")|.[1]),
            (.tags[]|select(.[0]=="rtt-open")|.[1])] | @tsv'
```

```text
wss://relay.sagittarius.copylaradio.com/	299
wss://relay.qstr.app/	668
wss://relay.andotherstuff.org/	810
…
```

**Which monitors publish there, how often and what they check:**

```bash
nak req -k 10166 -l 5 wss://monitorlizard.nostr1.com \
  | jq -c '{pubkey: .pubkey[0:12],
      freq: (.tags[]|select(.[0]=="frequency")|.[1]),
      checks: [.tags[]|select(.[0]=="c")|.[1]]}'
```

> [!NOTE]
> Monitors disagree, and some publish stale data. Look at `created_at`, and trust a relay as "up" only if recent reports from more than one monitor say so. NIP-66 also says clients must not *require* 30166 events to work.

To run your own monitor, see `@nostrwatch/relaymon` (alpha) in the [nostr-watch monorepo](https://github.com/sandwichfarm/nostr-watch).

## 🪦 Dead or no longer relevant

| Site | Status (Oct 2026) |
|---|---|
| next.nostr.watch, beta.nostr.watch, legacy.nostr.watch | Gone (no DNS or refused). Use nostr.watch. |
| nostr.band and its relay | nostr.band is unreachable (Oct 2026). NIP-66 monitors last saw its relay in Feb 2026. |
| relay.guide | Now an unrelated product. Not about Nostr any more. |
| nostr.petrkr.net | A page of test relay links, not an explorer. |

More tools: [nak](NAK), [websocat](Websocat), [Browser WebSocket client](Websocket-Test-Client).

---

**← [Hosting](Hosting)** &nbsp;·&nbsp; **Next: [nak →](NAK)**
