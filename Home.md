![Nostr Developer Guide: build on an open protocol](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/banner.svg)

**Nostr** is a protocol, not a platform. Users hold a key and sign JSON events. Relays are simple WebSocket servers that store and forward those events. Any client can read any relay. There's no API key, no app review and no company in the middle: if you can open a WebSocket, you can build on it.

This wiki is the practical hub of the [W3C Nostr Community Group](https://www.w3.org/community/nostr/)'s developer guide, with tested commands, current library choices and honest status tables.

<p align="center"><a href="https://github.com/nostrcg/devguide/wiki/Quick-Start"><img src="https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/btn-start.svg" width="280" alt="Start building"></a></p>

## 🚀 Try it in 60 seconds

Install [nak](NAK), read from a public relay, then publish to a throwaway relay on your machine:

```bash
# install nak (Linux / macOS)
curl -sSL https://raw.githubusercontent.com/fiatjaf/nak/master/install.sh | sh

# read three notes from a public relay
nak req -k 1 -l 3 wss://relay.primal.net

# start a throwaway relay on localhost
nak serve &
sleep 1

# sign and publish to it
nak event -c "hello nostr" \
  ws://localhost:10547
```

nak signs with a test key it creates for your machine. For real keys, see [Signers & login](Extensions).

## 📚 Explore

<p align="center">
  <a href="https://github.com/nostrcg/devguide/wiki/Build-a-Client"><img src="https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/tile-Build-a-Client.svg" width="49%" alt="Build a client: from hello world to a feed"></a>
  <a href="https://github.com/nostrcg/devguide/wiki/Protocol-Basics"><img src="https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/tile-Protocol-Basics.svg" width="49%" alt="Protocol: events, kinds, NIPs"></a>
</p>

<p align="center">
  <a href="https://github.com/nostrcg/devguide/wiki/Libraries"><img src="https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/tile-Libraries.svg" width="49%" alt="Libraries: JS, Rust, Go, Python and more"></a>
  <a href="https://github.com/nostrcg/devguide/wiki/Extensions"><img src="https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/tile-Extensions.svg" width="49%" alt="Signers: let users log in without sharing their key"></a>
</p>

<p align="center">
  <a href="https://github.com/nostrcg/devguide/wiki/Relay-Implementations"><img src="https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/tile-Relay-Implementations.svg" width="49%" alt="Relays: run and pick one"></a>
  <a href="https://github.com/nostrcg/devguide/wiki/NAK"><img src="https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/tile-NAK.svg" width="49%" alt="Tools: nak, websocat, recipes"></a>
</p>

## 💡 Back after a while? What changed

- **Unrecommended NIPs (May 2026):** NIP-90 DVMs, NIP-06 mnemonics, NIP-28 and 72 (use 29), NIP-15 (use 99) and more joined NIP-04 DMs (use 17), NIP-26 and NIP-96 (use Blossom). [Full list →](Protocol-Basics#%EF%B8%8F-dont-build-on-these)
- **Libraries moved:** go-nostr and khatru are archived, replaced by `fiatjaf.com/nostr`. rust-nostr is now **Nostr Dev Kit**, with new package names. nostr-tools also ships on JSR as `@nostr/tools`. [Libraries →](Libraries)
- **Infrastructure went away:** nostr.band (search, API and relay) is unreachable, the nsecBunker repo was wiped, `api.nostr.watch/v1` is gone, and `nips.be` now redirects to an unrelated site. [Relay explorers →](Relay-Explorers)
- **Protocol details:** kind 1111 comments may now reply to kind 1 notes, NIP-39 identities moved to kind 10011, and NIP-05 names must be lowercase. [More →](Protocol-Basics#whats-changed-since-2024)

---

**Next: [Quick start →](Quick-Start)**
