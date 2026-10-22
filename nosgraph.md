![nosgraph follow recommendations](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-nosgraph.svg)

> [!NOTE]
> Background reading: a 2023 follow-recommendation service that is now offline. You don't need it to build a client; to recommend follows today, use the tested recipe in [Social graph § Recommend follows](Social-Graph#-recommend-follows).

nosgraph was a follow-recommendation service by Semisol (2023). You sent it a pubkey and the keys that pubkey follows. It returned other pubkeys ranked by relevance, computed over the global follow graph. `api.semisol.dev` no longer resolves in DNS (checked Oct 2026), so the request below is a record of the interface, not something you can run.

## 💡 How it worked

1. **Get the follow list.** The original recipe read it from nostr.social's JSON-LD account document (`mainEntity.following`, with values like `nostr:pubkey:<hex>`). That path now returns 404; see [Social graph](Social-Graph#-community-group-work) for what nostr.social serves today.
2. **Ask for recommendations** with a POST to `/nosgraph/v1/recommend`, sending `pubkey`, `following` and an `exclude` list.
3. **Read the response:** `[pubkey, score]` pairs sorted by score, plus a `quality` figure and a licence string.

<details><summary><b>The 2023 request and response</b></summary>

<br>

```bash
# historical: this endpoint no longer exists
curl -X POST https://api.semisol.dev/nosgraph/v1/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "pubkey": "<hex pubkey>",
    "following": ["<hex pubkey>", "<hex pubkey>"],
    "exclude": []
  }'
```

Trimmed from a real 2023 response:

```json
{
  "license": "You may use this data under the CC BY-NC-ND 4.0 license. ...",
  "quality": 2.5,
  "recommendations": [
    ["04ea4f8350f1562aa1d60dc070561f5bb8386a11d1a00570fd7440da210e1713", 99.99657498771462],
    ["9702521faeb9ca739322064d7acd01bd9b264a34e7d1b1ae5497594074f4a50f", 99.99544150585237]
  ]
}
```

</details>

## 🧱 What to use today

The same idea now runs in two ways: compute friends-of-friends yourself from kind 3 events, or ask a scoring service such as Vertex for personalised recommendations. Both are on [Social graph](Social-Graph#-recommend-follows).

---

**← [Strong set](Strong-Set)** &nbsp;·&nbsp; **Next: [hyper-nostr →](hyper-nostr)**
