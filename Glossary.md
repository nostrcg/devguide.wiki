![Nostr terms, decoded](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Glossary.svg)

Short definitions for terms used across this wiki, with the NIP where one applies. For user-facing terms (zaps, npub, relays explained simply), the [User Guide glossary](https://github.com/nostrcg/userguide/wiki/Glossary) is friendlier.

| Term | Meaning |
|---|---|
| **Addressable event** | Kind 30000–39999. Only the newest event per pubkey + kind + `d` tag is kept, so it can be updated in place, like an article. Formerly "parameterized replaceable". [NIP-01](https://github.com/nostr-protocol/nips/blob/master/01.md) |
| **AUTH** | A relay challenges a client to prove its pubkey by signing a kind 22242 event. Used for private relays and DMs. [NIP-42](https://github.com/nostr-protocol/nips/blob/master/42.md) |
| **Blossom** | HTTP servers that store files by their sha256 hash, with Nostr-signed auth. Any copy of a file can be found on another server by its hash. [BUDs](https://github.com/hzrd149/blossom), [NIP-B7](https://github.com/nostr-protocol/nips/blob/master/B7.md) |
| **Bootstrap relays** | The few well-known relays a client queries first, to find users' own relay lists |
| **Bunker** | A remote signer that holds the user's key and signs over Nostr messages. Connected with a `bunker://` or `nostrconnect://` URI. [NIP-46](https://github.com/nostr-protocol/nips/blob/master/46.md) |
| **Cashu / ecash** | Bearer tokens issued by a mint, used for nutzaps and wallets stored on relays. [NIP-60](https://github.com/nostr-protocol/nips/blob/master/60.md), [61](https://github.com/nostr-protocol/nips/blob/master/61.md) |
| **Client** | Any software that signs, publishes or reads events: apps, bots, scripts |
| **EOSE** | "End of stored events": the relay has sent everything it had for a subscription, and new events follow live. [NIP-01](https://github.com/nostr-protocol/nips/blob/master/01.md) |
| **Ephemeral event** | Kind 20000–29999. Forwarded to subscribers but not stored |
| **Event** | The only data type: signed JSON with `id`, `pubkey`, `created_at`, `kind`, `tags`, `content`, `sig`. [Protocol basics](Protocol-Basics) |
| **Filter** | The JSON query in a `REQ`: `ids`, `authors`, `kinds`, `#<tag>`, `since`, `until`, `limit` |
| **Gift wrap** | An event sealed and wrapped in another event signed by a throwaway key, hiding sender and timing. Used for NIP-17 DMs. [NIP-59](https://github.com/nostr-protocol/nips/blob/master/59.md) |
| **GRASP** | A protocol for git servers paired with a Nostr relay, so repositories announced with NIP-34 can be pushed to and cloned without a central forge. [Spec](https://gitworkshop.dev/danconwaydev.com/grasp) |
| **`imeta`** | A tag describing an attached media file: URL, hash, size, dimensions, blurhash. [NIP-92](https://github.com/nostr-protocol/nips/blob/master/92.md) |
| **Kind** | The integer that says what an event is: 0 profile, 1 note, 3 follows… Its range sets the storage rules |
| **L402** | HTTP 402 "Payment Required" with a Lightning invoice. Used by the paid nostr.watch API |
| **Marmot** | MLS-based end-to-end encrypted group messaging over Nostr. It replaced NIP-EE. [Spec](https://github.com/marmot-protocol/marmot) |
| **`ncryptsec`** | A secret key encrypted with a password, for backups. [NIP-49](https://github.com/nostr-protocol/nips/blob/master/49.md) |
| **Negentropy** | A set-reconciliation algorithm. Two relays, or a client and a relay, find which events the other is missing without sending everything. [NIP-77](https://github.com/nostr-protocol/nips/blob/master/77.md) |
| **NIP** | Nostr Implementation Possibility: a spec document in [nostr-protocol/nips](https://github.com/nostr-protocol/nips) |
| **NIP-05 handle** | `name@domain`, mapping a readable name to a pubkey through `/.well-known/nostr.json`. Identification, not verification. [NIP-05](https://github.com/nostr-protocol/nips/blob/master/05.md) |
| **npub / nsec / note / nevent / nprofile / naddr** | Bech32 encodings for humans: public key, secret key, event id, and pointers with relay hints. Used in UIs and as `nostr:` links inside content (NIP-27), but never in tags, ids or filters, which take hex. [NIP-19](https://github.com/nostr-protocol/nips/blob/master/19.md) |
| **nsite** | A static website whose files live on Blossom, described by Nostr events. [NIP-5A](https://github.com/nostr-protocol/nips/blob/master/5A.md) |
| **Nutzap** | A zap paid in Cashu ecash, not over Lightning. [NIP-61](https://github.com/nostr-protocol/nips/blob/master/61.md) |
| **NWC** | Nostr Wallet Connect: apps ask a Lightning wallet to pay, over encrypted Nostr messages. [NIP-47](https://github.com/nostr-protocol/nips/blob/master/47.md) |
| **Outbox model** | Read an author's posts from *their* write relays, and deliver mentions to the recipient's read relays, both taken from kind 10002 lists. [NIP-65](https://github.com/nostr-protocol/nips/blob/master/65.md) |
| **Relay** | A WebSocket server that accepts events and answers filters. Relays don't talk to each other unless configured to sync |
| **Relay hint** | A relay URL put inside a tag or NIP-19 pointer, telling readers where to find the referenced event |
| **Replaceable event** | Kinds 0, 3 and 10000–19999. Only the newest per pubkey + kind is kept |
| **Seal** | Kind 13: an event encrypted to the recipient and signed by the real sender, then gift-wrapped. [NIP-59](https://github.com/nostr-protocol/nips/blob/master/59.md) |
| **Signer** | Software that holds a key and signs on request: a browser extension (NIP-07), a bunker (NIP-46) or an Android app (NIP-55). [Signers & login](Extensions) |
| **Spell** | A kind 777 event that stores a reusable REQ query (a proposal, not yet a NIP). `nak spell` runs one |
| **Web of trust (WoT)** | Ranking or filtering accounts by how close they are in your follow graph. Used against spam. [Social graph](Social-Graph) |
| **Zap** | A Lightning payment with a signed request (kind 9734) and receipt (kind 9735). [NIP-57](https://github.com/nostr-protocol/nips/blob/master/57.md) |

---

**← [hyper-nostr](hyper-nostr)** &nbsp;·&nbsp; **Next: [Resources →](Resources)**
