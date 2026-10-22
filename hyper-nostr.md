![hyper-nostr: a P2P relay (archived)](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-hyper-nostr.svg)

> [!NOTE]
> Background reading: a 2023 peer-to-peer relay experiment, now unmaintained. You don't need it to build a client; for a relay today, see [Relay software](Relay-Implementations).

hyper-nostr was an experiment in running a Nostr relay without a server. Each user ran a local relay, and the relays shared events peer to peer over a Hyperswarm "topic". The last commit to [Ruulul/hyper-nostr](https://github.com/Ruulul/hyper-nostr) is from May 2023 (last push January 2024), and the npm package is at 1.8.3 (May 2023). It predates the NIPs that merged into NIP-01 and later relay changes, so don't use it for anything new.

## 💡 How it worked

- **Local relay, shared storage.** `hyper-nostr [port [...topics]]` started a WebSocket relay at `ws://localhost:<port>/<topic>`. Everyone on the same topic joined one swarm and synced a shared database.
- **Stack:** [Hyperswarm](https://github.com/holepunchto/hyperswarm) for peer discovery, [hyperdeebee](https://github.com/Telios-org/hyperdeebee) (a MongoDB-like store on Hypercore) for events, and [hyper-sdk](https://github.com/RangerMauve/hyper-sdk) to manage cores.
- **Supported (per its README):** NIP-01, 02, 11, 12, 16, 20 and 45. NIP-12/16/20 are now part of NIP-01.
- **JS API:** `createSwarm(sdk, topic)` returned `sendEvent`, `queryEvents` and the live subscription map.

The original quick start was `npx hyper-nostr 3338 nostr`, with clients connecting to `ws://localhost:3338/nostr`. It is kept here for reference and has not been tested in 2026.

## 🧱 What to use today

- **A relay on your own machine in one command:** `nak serve` ([nak](NAK)) or `npx fonstr` ([fonstr](fonstr)).
- **Several relays kept in sync:** [NIP-77](https://github.com/nostr-protocol/nips/blob/master/77.md) negentropy, with `strfry sync` or `nak sync` ([Run a relay](Tutorials)).
- **Only your network's notes:** a web-of-trust relay ([Social graph](Social-Graph#-web-of-trust)).

---

**← [nosgraph](nosgraph)** &nbsp;·&nbsp; **Next: [Glossary →](Glossary)**
