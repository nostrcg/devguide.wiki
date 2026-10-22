![The social graph on Nostr](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Social-Graph.svg)

Read this when your client needs follows, mutes, follow suggestions or spam filtering. Nostr has no central "friends" table: the graph is a set of signed events that any client can fetch and compute over. This page shows the event kinds, tested read and write recipes, and how web-of-trust scoring works in 2026.

**Jump to:** [Building blocks](#-building-blocks) · [Read](#-read-a-follow-list) · [Update](#-update-follows-and-mutes) · [Recommend follows](#-recommend-follows) · [Web of trust](#-web-of-trust) · [NIP-85](#trusted-assertions-nip-85) · [Community Group work](#-community-group-work)

## 📚 Building blocks

| What | Kind | Notes |
|---|---|---|
| **Follow list**<br><sub>[NIP-02](https://github.com/nostr-protocol/nips/blob/master/02.md)</sub> | 3 | Replaceable. One `["p", <hex>, <relay>, <petname>]` tag per follow. |
| **Mute list**<br><sub>[NIP-51](https://github.com/nostr-protocol/nips/blob/master/51.md)</sub> | 10000 | `p`, `t`, `word`, `e` tags. Items can be public, or NIP-44-encrypted in `content`. |
| **Follow sets**<br><sub>[NIP-51](https://github.com/nostr-protocol/nips/blob/master/51.md)</sub> | 30000 | Named lists of people. Starter packs are 39089. |
| **Linked identities**<br><sub>[NIP-39](https://github.com/nostr-protocol/nips/blob/master/39.md)</sub> | 10011 | `i` tags such as `["i", "github:alice", "<gist id>"]`. Moved out of kind 0 in Feb 2026. |
| **Trusted Assertions**<br><sub>[NIP-85](https://github.com/nostr-protocol/nips/blob/master/85.md)</sub> | 30382–30385, 10040 | Signed scores from a provider you choose. See [below](#trusted-assertions-nip-85). |
| **Profile**<br><sub>[NIP-01](https://github.com/nostr-protocol/nips/blob/master/01.md), [NIP-24](https://github.com/nostr-protocol/nips/blob/master/24.md)</sub> | 0 | See [Profile metadata](Profile). |

NIP-02 also defines petnames: `~/erin/charlie` means "Charlie, as named in Erin's follow list". Petnames must be ASCII letters, numbers or `_`.

## 🔌 Read a follow list

Follow lists live on most relays. `wss://purplepag.es` specialises in profiles and lists (it needs a kinds filter). The key below is just a well-known example. Tested with nak v0.21.2:

```bash
PK=3bf0c63fcb93463407af97a5e5ee64fa883d107ef9e558472c4eb9aaaefa459d

# how many people does this key follow?
nak req -k 3 -a $PK -l 1 wss://purplepag.es \
  | jq '[.tags[] | select(.[0]=="p")] | length'

# the first few followed pubkeys
nak req -k 3 -a $PK -l 1 wss://purplepag.es \
  | jq -r '.tags[] | select(.[0]=="p") | .[1]' | head -3
```

## 🧱 Update follows and mutes

Kinds 3 and 10000 are replaceable: each publish replaces the whole list. To add one follow, fetch the newest list, append a tag and publish the result. If no list comes back, the script refuses to write. Tested against `nak serve` (`ws://localhost:10547`), with a throwaway key from `export NOSTR_SECRET_KEY=$(nak key generate)`:

```bash
R=ws://localhost:10547
PK=$(echo "$NOSTR_SECRET_KEY" | nak key public)
NEW=<hex pubkey to follow>

nak req -k 3 -a $PK $R </dev/null > follows.jsonl
if [ -s follows.jsonl ]; then
  # newest list + one p tag (unless already there), as kind 3
  jq -s -c --arg p $NEW 'max_by(.created_at) | {kind: 3, content,
      tags: (if any(.tags[]; .[0]=="p" and .[1]==$p) then .tags
             else .tags + [["p", $p]] end)}' follows.jsonl \
    | nak event $R
else
  # an empty fetch is not an empty list
  echo "no follow list found: not publishing"
fi

# creates a NEW mute list: on a real account,
# fetch and edit the existing one as above
nak event -k 10000 -t p=<hex pubkey> -t word=spam $R
```

On a fresh throwaway key the script prints the refusal, because there is no follow list yet. Publish a first one with `nak event -k 3 -t p=<hex pubkey> $R`, then run it again.

> [!IMPORTANT]
> If your client publishes a follow list built from a stale or partial copy, the user's follows are gone. Before you write, fetch kind 3 from the user's write relays and an indexer such as `wss://purplepag.es`, and keep the newest `created_at`. Keep tags you don't understand, and keep `content` as it is.
>
> **A failed or empty fetch is not an empty list.** If you can't find the user's current kind 3, refuse to write. Never start a new list for an account that already follows people.

## 🧱 Recommend follows

Friends of friends: count who your follows follow, minus the keys you already follow. NIP-02 lists this as an intended use of kind 3. Tested with nak v0.21.2 against `wss://purplepag.es`, which serves follow lists quickly. The sample uses your first 20 follows; raise `head -20` for better results:

```bash
PK=<hex pubkey>
RELAY=wss://purplepag.es

# who you follow
nak req -k 3 -a $PK -l 1 $RELAY </dev/null \
  | jq -r '.tags[] | select(.[0]=="p") | .[1]' \
  | sort -u > mine.txt

# who they follow, counted
head -20 mine.txt | while read f; do
  nak req -k 3 -a $f -l 1 $RELAY </dev/null \
    | jq -r '.tags[] | select(.[0]=="p") | .[1]'
done | sort | uniq -c | sort -rn \
  | grep -v -F -f mine.txt | grep -v $PK | head -10
```

Each output line is a count and a pubkey. The `</dev/null` stops nak from reading the loop's input as filters (see [nak](NAK)). Subtract the user's mute list too before you show the results.

## 🧰 Web of trust

Spam on an open protocol is handled with the graph, not by a central moderator. The common patterns in 2026:

- **Client-side filtering:** show replies, notifications and DMs only from people within one or two hops of the user's follows, minus their mutes.
- **Trusted Assertions:** a provider does the heavy graph maths and publishes scores your client reads ([details below](#trusted-assertions-nip-85)).
- **WoT relays and scoring services:** a relay that only accepts your network's notes, or a service you ask for ranks.

🟢 active (commit or release in the last ~6 months) · 🟡 quiet (6–12 months) · 🔴 archived, dead or unmaintained · checked Oct 2026

| Project | Status | What it does |
|---|---|---|
| [wot-relay](https://github.com/barrydeen/wot-relay)<br><sub>Go · khatru</sub> | 🟡 Apr 2026 | Stores only notes from its owner's web of trust. Recomputes the set on an interval; `MINIMUM_FOLLOWERS` threshold. |
| [Vertex](https://vertexlab.io/docs/) | 🟢 | Global and personalised PageRank, "rank profiles", ["recommend follows"](https://vertexlab.io/docs/endpoints/recommend-follows/) (kind 5313 → 6313). Needs credits (free top-up on request). Uses the NIP-90 DVM pattern, now unrecommended. |
| [Brainstorm](https://brainstorm.nosfabrica.com) | 🟢 | Web-of-trust scoring service. |

### Trusted Assertions (NIP-85)

Graph maths over millions of events is too heavy for a phone. [NIP-85](https://github.com/nostr-protocol/nips/blob/master/85.md) lets a provider compute it and publish signed, addressable events whose `d` tag is the subject:

- **Kinds:** 30382 rates a user (`d` = pubkey), 30383 an event, 30384 an addressable event, 30385 a NIP-73 external identifier.
- **Tags:** results such as `["rank", "89"]` (0–100), `followers`, `post_cnt`, `zap_amt_recd`, `reports_cnt_recd`.
- **Choosing providers:** the user lists them in kind 10040, one `["30382:rank", <service key>, <relay>]` tag per result. The list can be NIP-44-encrypted in `content`.
- **One key per algorithm:** providers MUST use a different service key for each algorithm, and per user when the score is personalised. Each service key SHOULD have a kind 0 saying who runs it.

The spec's examples still use `wss://nip85.nostr.band`. nostr.band (search, API and relay) was unreachable in October 2026, and NIP-66 monitors have not seen its relay since February 2026, so treat those as placeholders. Providers are still few.

## 💡 Community Group work

The Nostr Community Group maps Nostr data to linked data, so it can sit alongside Solid, ActivityPub and other linked-data systems.

- **JSON-LD context:** `https://w3id.org/nostr/context` redirects to [nostrcg.github.io/schema/context.jsonld](https://nostrcg.github.io/schema/context.jsonld).
- **did:nostr:** [the Nostr DID Method Specification](https://nostrcg.github.io/did-nostr/) (CG draft, v0.1.1). `did:nostr:<64-hex pubkey>` resolves to a DID document with a Multikey verification method, the profile and the follow graph. It is a W3C Community Group draft, not a NIP.

### nostr.social today

[nostr.social](https://nostr.social) is a directory of did:nostr identities. It indexes profiles (kind 0), follows (kind 3) and relay lists (kind 10002), and runs on [JavaScriptSolidServer/beacon](https://github.com/JavaScriptSolidServer/beacon). Tested Oct 2026:

```bash
PK=3bf0c63fcb93463407af97a5e5ee64fa883d107ef9e558472c4eb9aaaefa459d

curl -s https://nostr.social/api/stats
curl -s https://nostr.social/api/follows/$PK | jq '.follows | length'

# DID document (JSON-LD, did:nostr)
curl -s https://nostr.social/.well-known/did/nostr/$PK.json \
  | jq '{id, type, follows: (.follows | length)}'
```

> [!NOTE]
> The directory can lag the live event, and the DID document lists at most 500 follows. In our test one key had 685 follows on purplepag.es, 677 from `/api/follows` and 500 in the DID document. Use the raw kind 3 event when you need the complete list.

<details><summary><b>The 2023 account document shape</b></summary>

<br>

In 2023 nostr.social served each account as a schema.org `Person`, with the Nostr data in `mainEntity`. Abridged:

```json
{
  "@context": "http://schema.org",
  "@type": "Person",
  "name": "Melvin Carvalho",
  "mainEntity": {
    "@context": "https://w3id.org/nostr/context",
    "@id": "nostr:pubkey:de7ecd1e2976a6adb2ffa5f4db81a7d812c8bb6698aa00dcf1e76adb55efd645",
    "following": [
      "nostr:pubkey:000000007baf73775eab7eed3e999d032e668d8398382f77d30b51ffc7f91582",
      "nostr:pubkey:6a02b7d5d5c1ceec3d0ad28dd71c4cfeebb6397b95fef5cd5032c9223a13d02a"
    ],
    "relay": [
      { "@id": "wss://relay.damus.io/", "mode": ["read", "write"] }
    ],
    "name": "Melvin Carvalho",
    "website": "https://melvincarvalho.com/",
    "nip05": "_@melvincarvalho.com",
    "identities": [
      { "type": "github", "claim": "melvincarvalho", "proof": "https://github.com/melvincarvalho" }
    ]
  }
}
```

The old `/.well-known/nostr/pubkey/<pubkey>/index.json` path now returns 404. Identities now live in kind 10011 (NIP-39), and the `@id` form has become `did:nostr:<pubkey>`. The field mapping is listed on [Profile metadata](Profile#-linked-data-view).

</details>

## 📚 Related

- [nostr-protocol/nostr](https://github.com/nostr-protocol/nostr): the original protocol README.
- [Algorithms](Algorithms): feeds and ranking built on this graph.
- [Strong set](Strong-Set) and [nosgraph](nosgraph): two 2023 experiments that led here.

---

**← [Profile metadata](Profile)** &nbsp;·&nbsp; **Next: [Relay software →](Relay-Implementations)**
