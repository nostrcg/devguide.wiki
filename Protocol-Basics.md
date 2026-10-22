![Events, kinds, filters, relays](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Protocol-Basics.svg)

Nostr is small enough to fit on one page. Clients sign JSON **events** and send them to **relays** over WebSockets. Relays store them and answer **filters**. Everything else is a convention on top, written up as a **NIP** (Nostr Implementation Possibility). This page is a field guide to the parts you'll touch every day, checked against the [NIPs repo](https://github.com/nostr-protocol/nips) as of October 2026.

**Jump to:** [The event](#the-event) · [Kinds](#kinds) · [Talking to a relay](#-talking-to-a-relay) · [Finding relays](#finding-the-right-relays) · [NIPs to know](#-the-nips-to-know) · [Don't build on these](#%EF%B8%8F-dont-build-on-these)

## The event

<p align="center"><img src="https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/event-anatomy.svg" width="480" alt="Anatomy of a Nostr event: id, pubkey, created_at, kind, tags, content, sig."></p>

```json
{
  "id": "<sha256 of the serialized event, hex>",
  "pubkey": "<author's 32-byte public key, hex>",
  "created_at": 1792654192,
  "kind": 1,
  "tags": [["p", "<pubkey>"], ["e", "<event id>", "<relay hint>"]],
  "content": "hello nostr",
  "sig": "<64-byte schnorr signature of the id, hex>"
}
```

- **`id`** is `sha256` of the UTF-8 JSON array `[0, pubkey, created_at, kind, tags, content]`, with no whitespace. Your library does this for you. Don't hand-roll it.
- **Always verify** events you receive (nostr-tools `verifyEvent`, or your library's equivalent). Relays are not trusted to check signatures for you.
- **Keys** are secp256k1. Signatures are BIP-340 Schnorr. The same 32-byte key shows up as hex inside events and filters, and as `npub1…` / `nsec1…` for humans ([NIP-19](https://github.com/nostr-protocol/nips/blob/master/19.md)).
- **Tags** are arrays whose first element is the tag name. Single-letter tags (`e`, `p`, `a`, `d`, `t`…) are indexed by relays, so you can filter on them.
- **Protected events** carry a `["-"]` tag. Relays accept them only from their author, after AUTH ([NIP-70](https://github.com/nostr-protocol/nips/blob/master/70.md)), so don't rebroadcast other people's protected events.

## Kinds

The `kind` number says what an event is, and its range says how relays store it ([NIP-01](https://github.com/nostr-protocol/nips/blob/master/01.md)):

| Range | Behaviour | Examples |
|---|---|---|
| 1, 2, 4–44, 1000–9999 | **Regular**: every event is kept | 1 note, 7 reaction, 1111 comment |
| 0, 3, 10000–19999 | **Replaceable**: only the latest per pubkey + kind | 0 profile, 3 follows, 10002 relay list |
| 20000–29999 | **Ephemeral**: forwarded, not stored | 24133 remote signing, 22242 auth |
| 30000–39999 | **Addressable**: latest per pubkey + kind + `d` tag | 30023 article, 30078 app data |

<details>
<summary><b>The kinds you'll meet first</b></summary>

<br>

| Kind | What | NIP |
|---|---|---|
| 0 | Profile metadata (JSON in `content`) | [01](https://github.com/nostr-protocol/nips/blob/master/01.md), [24](https://github.com/nostr-protocol/nips/blob/master/24.md) |
| 1 | Short text note | [10](https://github.com/nostr-protocol/nips/blob/master/10.md) |
| 3 | Follow list | [02](https://github.com/nostr-protocol/nips/blob/master/02.md) |
| 5 | Deletion request | [09](https://github.com/nostr-protocol/nips/blob/master/09.md) |
| 6 / 16 | Repost / generic repost | [18](https://github.com/nostr-protocol/nips/blob/master/18.md) |
| 7 | Reaction | [25](https://github.com/nostr-protocol/nips/blob/master/25.md) |
| 9 | Chat message | [C7](https://github.com/nostr-protocol/nips/blob/master/C7.md) |
| 13 / 14 / 1059 | Seal / DM / gift wrap | [59](https://github.com/nostr-protocol/nips/blob/master/59.md), [17](https://github.com/nostr-protocol/nips/blob/master/17.md) |
| 20 / 21 / 22 | Picture / video / short video | [68](https://github.com/nostr-protocol/nips/blob/master/68.md), [71](https://github.com/nostr-protocol/nips/blob/master/71.md) |
| 62 | Request to vanish | [62](https://github.com/nostr-protocol/nips/blob/master/62.md) |
| 1111 | Comment (on anything, now including kind 1 notes) | [22](https://github.com/nostr-protocol/nips/blob/master/22.md) |
| 1984 | Report | [56](https://github.com/nostr-protocol/nips/blob/master/56.md) |
| 9734 / 9735 | Zap request / zap receipt | [57](https://github.com/nostr-protocol/nips/blob/master/57.md) |
| 10000 | Mute list | [51](https://github.com/nostr-protocol/nips/blob/master/51.md) |
| 10002 | Relay list (the "outbox model") | [65](https://github.com/nostr-protocol/nips/blob/master/65.md) |
| 10050 | Relays to receive DMs | [17](https://github.com/nostr-protocol/nips/blob/master/17.md) |
| 10063 | Blossom media servers | [B7](https://github.com/nostr-protocol/nips/blob/master/B7.md) |
| 13194 / 23194 / 23195 | Wallet Connect info / request / response | [47](https://github.com/nostr-protocol/nips/blob/master/47.md) |
| 22242 | Relay auth | [42](https://github.com/nostr-protocol/nips/blob/master/42.md) |
| 24133 | Remote signing | [46](https://github.com/nostr-protocol/nips/blob/master/46.md) |
| 27235 | HTTP auth | [98](NIP‐98) |
| 30023 | Long-form article | [23](https://github.com/nostr-protocol/nips/blob/master/23.md) |
| 30078 | App-specific data | [78](https://github.com/nostr-protocol/nips/blob/master/78.md) |
| 39000–39009 | Group metadata | [29](https://github.com/nostr-protocol/nips/blob/master/29.md) |

The full, machine-readable list is the [registry of kinds](https://github.com/nostr-protocol/registry-of-kinds). From the command line, `nak kind 1111` describes any kind.

</details>

## 🔌 Talking to a relay

<p align="center"><img src="https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/message-flow.svg" width="480" alt="Client sends EVENT, relay answers OK. Client sends REQ, relay streams EVENT then EOSE then new EVENTs until CLOSE."></p>

Every message is a JSON array over one WebSocket per relay.

| Message | Meaning |
|---|---|
| → `["EVENT", <event>]` | Publish an event |
| ← `["OK", <id>, true\|false, "<msg>"]` | Accepted or rejected |
| → `["REQ", "<sub>", <filter>, …]` | Query, then keep streaming matches |
| ← `["EVENT", "<sub>", <event>]` | One match |
| ← `["EOSE", "<sub>"]` | Stored events done, live from here |
| → `["CLOSE", "<sub>"]` | Stop a subscription |
| ← `["CLOSED", "<sub>", "<msg>"]` | The relay ended it |
| ← `["NOTICE", "<msg>"]` | Human-readable info |
| ↔ `["AUTH", …]` | Challenge, then signed kind 22242 ([NIP-42](https://github.com/nostr-protocol/nips/blob/master/42.md)) |
| ↔ `["COUNT", "<sub>", <filter>]` | Count matches ([NIP-45](https://github.com/nostr-protocol/nips/blob/master/45.md)) |
| ↔ `["NEG-OPEN", …]` and others | Set sync ([NIP-77](https://github.com/nostr-protocol/nips/blob/master/77.md)) |

→ client to relay · ← relay to client · ↔ both

`OK` and `CLOSED` messages start with a machine-readable prefix you should branch on: `duplicate:`, `pow:`, `blocked:`, `rate-limited:`, `invalid:`, `restricted:`, `auth-required:`, `mute:`, `error:`. Note that `duplicate:` comes with `true`: the relay already has the event, so treat it as success.

### Filters

```json
{"kinds": [1], "authors": ["<hex>"], "#t": ["nostr"], "since": 1792000000, "limit": 20}
```

- Inside one filter, conditions are **AND**. Several filters in one `REQ` are **OR**.
- `ids`, `authors` and `#e`/`#p` take full 64-char lowercase hex. Use hex here, not `npub`.
- **An empty list matches nothing**, so don't send `"authors": []`. `limit: 0` means "no stored events, just stream new ones".
- `limit` only applies to the first batch, newest first.

## Finding the right relays

There's no global index. Each user publishes a **kind 10002** relay list ([NIP-65](https://github.com/nostr-protocol/nips/blob/master/65.md)): *write* relays where they post, and *read* relays where they want mentions delivered. The **outbox model**: to read Alice, query Alice's write relays; to reach Bob, publish to Bob's read relays. DMs use a separate **kind 10050** list. [Build a client](Build-a-Client) shows the routing code.

> [!TIP]
> **Default relays to start from (checked Oct 2026):** `wss://relay.primal.net`, `wss://relay.nostr.net`, `wss://nos.lol` and `wss://relay.damus.io` for general reads and writes, plus `wss://purplepag.es` for profiles, follow lists and relay lists (10002, 10050). purplepag.es is an indexer, not a place to read notes. Use them to bootstrap, then follow each user's own list. Check health on [Relay explorers](Relay-Explorers).

```bash
# fiatjaf's relays, from his kind 10002
nak relays npub180cvv07tjdrrgpa0j7j7tmnyl2yr6yr7l8j4s3evf6u64th6gkwsyjh6w6
```

## 📚 The NIPs to know

> [!IMPORTANT]
> The NIPs README now says: *"Don't implement something just because it exists in this repo."* Start with what your app needs.

| Build… | Start with |
|---|---|
| **Any client** | [01](https://github.com/nostr-protocol/nips/blob/master/01.md) protocol · [19](https://github.com/nostr-protocol/nips/blob/master/19.md) npub/nevent/naddr · [21](https://github.com/nostr-protocol/nips/blob/master/21.md) `nostr:` URIs · [65](https://github.com/nostr-protocol/nips/blob/master/65.md) relay lists · [11](https://github.com/nostr-protocol/nips/blob/master/11.md) relay info |
| **Login** | [07](https://github.com/nostr-protocol/nips/blob/master/07.md) browser · [46](https://github.com/nostr-protocol/nips/blob/master/46.md) remote signer · [55](https://github.com/nostr-protocol/nips/blob/master/55.md) Android · [49](https://github.com/nostr-protocol/nips/blob/master/49.md) `ncryptsec` → [Signers & login](Extensions) |
| **Social** | [02](https://github.com/nostr-protocol/nips/blob/master/02.md) follows · [10](https://github.com/nostr-protocol/nips/blob/master/10.md) threads · [18](https://github.com/nostr-protocol/nips/blob/master/18.md) reposts · [22](https://github.com/nostr-protocol/nips/blob/master/22.md) comments · [25](https://github.com/nostr-protocol/nips/blob/master/25.md) reactions · [27](https://github.com/nostr-protocol/nips/blob/master/27.md) mentions · [51](https://github.com/nostr-protocol/nips/blob/master/51.md) lists · [05](https://github.com/nostr-protocol/nips/blob/master/05.md) handles |
| **Private messages** | [17](https://github.com/nostr-protocol/nips/blob/master/17.md) DMs · [44](https://github.com/nostr-protocol/nips/blob/master/44.md) encryption · [59](https://github.com/nostr-protocol/nips/blob/master/59.md) gift wrap. Groups: [Marmot](https://github.com/marmot-protocol/marmot) (MLS) |
| **Media** | [B7](https://github.com/nostr-protocol/nips/blob/master/B7.md) + [Blossom](https://github.com/hzrd149/blossom) · [92](https://github.com/nostr-protocol/nips/blob/master/92.md) `imeta` · [68](https://github.com/nostr-protocol/nips/blob/master/68.md) pictures · [71](https://github.com/nostr-protocol/nips/blob/master/71.md) video |
| **Money** | [57](https://github.com/nostr-protocol/nips/blob/master/57.md) zaps · [47](https://github.com/nostr-protocol/nips/blob/master/47.md) Wallet Connect · [60](https://github.com/nostr-protocol/nips/blob/master/60.md)/[61](https://github.com/nostr-protocol/nips/blob/master/61.md) Cashu wallet and nutzaps |
| **Communities** | [29](https://github.com/nostr-protocol/nips/blob/master/29.md) relay-based groups · [C7](https://github.com/nostr-protocol/nips/blob/master/C7.md) chat · [7D](https://github.com/nostr-protocol/nips/blob/master/7D.md) forum threads |
| **A relay** | [01](https://github.com/nostr-protocol/nips/blob/master/01.md) · [11](https://github.com/nostr-protocol/nips/blob/master/11.md) · [42](https://github.com/nostr-protocol/nips/blob/master/42.md) auth · [45](https://github.com/nostr-protocol/nips/blob/master/45.md) count · [62](https://github.com/nostr-protocol/nips/blob/master/62.md) vanish · [70](https://github.com/nostr-protocol/nips/blob/master/70.md) protected events · [77](https://github.com/nostr-protocol/nips/blob/master/77.md) sync · [86](https://github.com/nostr-protocol/nips/blob/master/86.md) management API |
| **HTTP services** | [98](NIP‐98) HTTP auth · [05](https://github.com/nostr-protocol/nips/blob/master/05.md) `nostr.json` |

## ⚠️ Don't build on these

These are marked **unrecommended** in the NIPs README. Most were marked in May 2026.

| NIP | Use instead |
|---|---|
| 04 Encrypted DMs (leaks who talks to whom) | **17** + 44 + 59 |
| 06 Keys from a mnemonic | A single nsec, backed up with **49** (`ncryptsec`) |
| 08 Mentions | **27** |
| 15 Marketplace | **99** classified listings |
| 26 Delegated signing | **46** remote signing |
| 28 Public chat, 72 Moderated communities | **29** relay-based groups |
| 90 Data Vending Machines | Use-case-specific microstandards |
| 96 HTTP file storage | **Blossom** ([B7](https://github.com/nostr-protocol/nips/blob/master/B7.md)) |
| EE MLS messaging | **[Marmot](https://github.com/marmot-protocol/marmot)** |
| 03, 31, BE | Not recommended. No replacement given. |

NIPs 12, 16, 20 and 33 were folded into NIP-01. "Parameterized replaceable events" are now **addressable events**.

### What's changed since 2024

- **May 2026:** a batch of NIPs was marked unrecommended (table above), and the README gained the line about not treating NIPs as a checklist.
- **2026:** kind 1111 comments ([NIP-22](https://github.com/nostr-protocol/nips/blob/master/22.md)) may reply to kind 1 notes (Aug). [NIP-39](https://github.com/nostr-protocol/nips/blob/master/39.md) identities moved from kind 0 to kind 10011 (Feb). Profile badges moved to kind 10008. [NIP-05](https://github.com/nostr-protocol/nips/blob/master/05.md) names must be lowercase `a-z0-9-_.` and the endpoint must not redirect. [NIP-67](https://github.com/nostr-protocol/nips/blob/master/67.md) adds an EOSE hint: `["EOSE", sub, ["finish" | "more" | "auth"]]`. [NIP-59](https://github.com/nostr-protocol/nips/blob/master/59.md) gained kind 21059 (ephemeral gift wrap). [NIP-46](https://github.com/nostr-protocol/nips/blob/master/46.md) gained `switch_relays` and `logout`.
- **2024–25:** [NIP-07](https://github.com/nostr-protocol/nips/blob/master/07.md) added `nip44.*`, deprecated `nip04.*` and dropped `getRelays()` (read kind 10002 instead). NIP-17 replaced NIP-04 for DMs. NIP-96 gave way to Blossom.
- **New NIPs in 2025–26:** [5A](https://github.com/nostr-protocol/nips/blob/master/5A.md) static sites (nsites), [85](https://github.com/nostr-protocol/nips/blob/master/85.md) trusted assertions, [43](https://github.com/nostr-protocol/nips/blob/master/43.md) relay access requests, [A4](https://github.com/nostr-protocol/nips/blob/master/A4.md) public messages, [CD](https://github.com/nostr-protocol/nips/blob/master/CD.md) slash commands.

## Look things up

- **[nips.nostr.com](https://nips.nostr.com)**: searchable NIP viewer. (`nips.be` now redirects to an unrelated site.)
- **[nostrbook.dev](https://nostrbook.dev)**: kinds, tags and NIPs as a reference, with an MCP endpoint for AI tools.
- **`nak nip 17`** prints a NIP in your terminal, and **`nak kind 30023`** describes a kind.

---

**← [Build a client](Build-a-Client)** &nbsp;·&nbsp; **Next: [Libraries →](Libraries)**
