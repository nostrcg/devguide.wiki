![Feeds and algorithms on Nostr](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Algorithms.svg)

On Nostr the user picks the algorithm. A relay returns events, and something (the client, a relay or a service) decides the order. This page is for client developers who want a feed that is more than newest-first: how feeds are delivered in 2026, a tested ranking script, and the ideas behind it.

## 🔌 How feeds are delivered in 2026

| Approach | How it works |
|---|---|
| **Client-side**<br><sub>standard</sub> | The client fetches follows' notes plus reactions and zaps, and ranks locally. Private, but bandwidth-heavy. |
| **Relay feeds**<br><sub>common</sub> | A topic or community relay curates what it accepts, so the relay *is* the feed. [Jumble](https://github.com/CodyTseng/jumble) is built for browsing them. Users save favourite relays in kind 10012 ([NIP-51](https://github.com/nostr-protocol/nips/blob/master/51.md)). |
| **Caching service**<br><sub>common</sub> | A server ingests the firehose and serves trending and explore views over its own API. [Primal](https://primal.net) is the main example; its code is in [PrimalHQ/primal-server](https://github.com/PrimalHQ/primal-server). |
| **Trusted Assertions**<br><sub>new, few providers</sub> | A provider publishes signed scores per [NIP-85](https://github.com/nostr-protocol/nips/blob/master/85.md) (kind 30383 for events, 30382 for users). See [Social graph](Social-Graph#trusted-assertions-nip-85). |
| **DVM feeds**<br><sub>unrecommended</sub> | "Content discovery" job requests (kind 5300) under [NIP-90](https://github.com/nostr-protocol/nips/blob/master/90.md). |

> [!WARNING]
> NIP-90 Data Vending Machines were marked **unrecommended** in May 2026. The NIPs README says: "this got totally out of control, prefer use-case-specific microstandards". DVM feeds still work in some clients, but don't build new features on them. Prefer NIP-85 for scores, or a relay feed.

## 🧱 Build your own ranking

A "hot among my follows" feed in four steps: get the follows, fetch their recent notes, fetch reactions and zaps on those notes, and score with time decay. Tested with nak v0.21.2 and jq 1.8 (about a second end to end):

```bash
PK=<hex pubkey>
R=wss://relay.primal.net

# 1. the first 50 people you follow
nak req -k 3 -a $PK -l 1 wss://purplepag.es </dev/null \
  | jq -r '.tags[] | select(.[0]=="p") | .[1]' \
  | head -50 > follows.txt

# 2. their notes from the last 24 hours
SINCE=$(( $(date +%s) - 86400 ))
nak req -k 1 -s $SINCE -l 200 $(sed 's/^/-a /' follows.txt) \
  $R </dev/null > notes.jsonl

# 3. reactions (7) and zap receipts (9735) on those notes
nak req -k 7 -k 9735 $(jq -r '"-e " + .id' notes.jsonl) \
  $R </dev/null > signals.jsonl

# 4. score = (reactions + 3 x zaps) / (age in hours + 2)^1.5
jq -rn --slurpfile n notes.jsonl --slurpfile s signals.jsonl '
  ($s | map({w: (if .kind == 9735 then 3 else 1 end),
             e: ([.tags[] | select(.[0] == "e")][-1][1])})
      | group_by(.e) | map({(.[0].e): (map(.w) | add)})
      | add // {}) as $pts
  | $n | map({id, s: (($pts[.id] // 0)
      / pow((now - .created_at) / 3600 + 2; 1.5))})
  | sort_by(-.s) | .[:10][] | "\(.s * 100 | round) \(.id)"'
```

Steps 2 and 3 read from one relay to keep the demo short; a real feed reads each author's write relays (see [Build a client](Build-a-Client#3--find-each-authors-relays)).

Each output line is a score and a note id, best first. The decay is the Hacker News "gravity" formula, so a fresh note with a few reactions beats a day-old one with many. Things to change next:

- **Weights:** use the zap amount (the `bolt11` in the receipt) instead of a flat 3, and skip `-` reactions (dislikes).
- **Verify zaps:** count a 9735 only if it is signed by the `nostrPubkey` from the recipient's LNURL endpoint ([NIP-57](https://github.com/nostr-protocol/nips/blob/master/57.md)), and read the amount from its `bolt11`. Otherwise anyone can fake a zap.
- **Trust:** drop reactions and zaps from keys outside the user's graph or on their mute list ([Social graph](Social-Graph)).
- **Scale:** public relays rate-limit bursts. Batch filters as above, and for bigger feeds index into your own relay ([Run a relay](Tutorials)).

## 💡 What people rank by

> [!NOTE]
> Background reading: the 2023 taxonomy behind today's feeds. You don't need it to build one.

The ideas come from Keyan's (huumn) [algo examples gist](https://gist.github.com/huumn/437925d2861007f12723c72f355959b1) and NIPs issue [#522 "algorithms on nostr that have a chance of working"](https://github.com/nostr-protocol/nips/issues/522).

| Level | Examples |
|---|---|
| **Single dimension** | Newest first, oldest first, most zapped, most reactions, most replies, most followers, content contains "x" |
| **Combined** | Sums of the above (zaps + reactions + replies), any of them with a time decay ("most zapped, biased to recent") |
| **Personalised** | The combined scores weighted by *my* follow graph, or by a TrustRank / PageRank-style score |
| **Product features** | Algorithmic home feed, trending topics, who to follow |

Only "newest first" is built into the protocol: relays return a filter's matches sorted by `created_at`. Everything else needs counting across many events, which is why most of it runs on servers or, as in the script above, over a small sample.

---

**← [RSS bridges](RSS)** &nbsp;·&nbsp; **Next: [Strong set →](Strong-Set)**
