![Docs & community](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Resources.svg)

Where the specs live, where to look things up, and where developers talk. Every link was checked in October 2026.

## 📚 Specs

- **[nostr-protocol/nips](https://github.com/nostr-protocol/nips)**: the source of truth. Watch the repo or read recent PRs to keep up.
- **[registry-of-kinds](https://github.com/nostr-protocol/registry-of-kinds)**: machine-readable kinds, with schemas you can check events against using `nak validate`.
- **[Blossom BUDs](https://github.com/hzrd149/blossom)**: media storage specs, BUD-00 to BUD-12.
- **[Marmot](https://github.com/marmot-protocol/marmot)**: MLS group messaging. It replaced NIP-EE.
- **[NWC](https://github.com/nostr-wallet-connect/nwc)**: Nostr Wallet Connect extensions, beyond the core in NIP-47.

## Look things up

| Site | Good for |
|---|---|
| [nips.nostr.com](https://nips.nostr.com) | Reading NIPs in a clean, searchable viewer |
| [nostrbook.dev](https://nostrbook.dev) | Kinds, tags and NIPs reference, plus an MCP endpoint for AI coding tools |
| [njump.me](https://njump.me) | Opening any `npub`, `nevent` or `naddr` as a plain web page |
| [nak.nostr.com](https://nak.nostr.com) | Decoding, signing and querying in the browser |
| [nostr.watch](https://nostr.watch) | Relay status and NIP support. See [Relay explorers](Relay-Explorers) |

> [!NOTE]
> **Gone or changed:** `nips.be` now redirects to an unrelated site. `nostr.com` is a feed app, not a docs hub. nostr.band (search, API and relay) was unreachable in October 2026, and NIP-66 monitors have not seen its relay since February 2026. We found no shutdown notice.

## Library docs

[nostr-tools](https://jsr.io/@nostr/tools/doc) · [applesauce](https://applesauce.build) · [welshman](https://welshman.coracle.social) · [Nostrify](https://nostrify.dev) · [NDK (JS)](https://nostr-dev-kit.github.io/ndk/) · [Nostr Dev Kit (Rust and bindings)](https://doc.nostrdevkit.org) · [nostr-php](https://nostr-php.dev)

## Guides

- **[Nostr Developer Guide site](https://nostrcg.github.io/devguide/)**: the long-form companion to this wiki.
- **[Nostr User Guide](https://github.com/nostrcg/userguide/wiki)**: send users here. It covers apps, keys and safety in plain language.
- **[nostr.how](https://nostr.how)**: a beginner explainer for users.

## 🧪 Quality and interop

- **[nostrability](https://github.com/nostrability/nostrability)**: cross-app interoperability bugs, plus [JSON schemas](https://github.com/nostrability/schemata) for event kinds.
- **[relay-tester](https://github.com/mikedilger/relay-tester)**: checks a relay against NIP-01 behaviour.
- **[awesome-nostr](https://github.com/aljazceru/awesome-nostr)**: the big list. Check status before you depend on anything in it.

## Community

- **W3C Nostr Community Group**: [community page](https://www.w3.org/community/nostr/) and [GitHub](https://github.com/nostrcg). This wiki is maintained there.
- **[did:nostr](https://nostrcg.github.io/did-nostr/)**: the CG's draft DID method for Nostr keys (v0.1.1, not a NIP).
- **[Nostr JSON-LD context](https://w3id.org/nostr/context)**: linked-data terms for Nostr, used by did:nostr and the [Profile metadata](Profile) mapping.
- **Code on Nostr:** [gitworkshop.dev](https://gitworkshop.dev) browses repos published over NIP-34. Several core projects, including fiatjaf.com/nostr, live there now.
- **Funding:** [OpenSats](https://opensats.org) funds open-source Nostr work.
- **Ask on Nostr:** post with `#nostrdev` or `#asknostr`.

## Improve this wiki

Found something stale? [Open an issue](https://github.com/nostrcg/devguide/issues) or edit the page.

<sub>Maintainers: the header graphics come from [`images/generate.py`](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/generate.py) in the wiki repo. Edit it and run `python3 images/generate.py`.</sub>

---

**← [Glossary](Glossary)** &nbsp;·&nbsp; **Next: [Home →](Home)**
