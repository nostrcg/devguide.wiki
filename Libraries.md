![Pick a library](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Libraries.svg)

One pick per language, then the alternatives worth knowing. Versions and status were checked against the package registries and repos in October 2026.

🟢 active (commit or release in the last ~6 months) · 🟡 quiet (6–12 months) · 🔴 archived, dead or unmaintained · checked Oct 2026

**Jump to:** [JavaScript](#javascript--typescript) · [Rust](#rust) · [Go](#go) · [Python](#python) · [Mobile and others](#mobile-and-other-languages) · [Choosing well](#-choosing-well)

## 🚀 The pick

| Language | Start with |
|---|---|
| **JavaScript / TS** | [nostr-tools](https://github.com/nbd-wtf/nostr-tools)<br><sub>docs: [jsr.io/@nostr/tools](https://jsr.io/@nostr/tools/doc)</sub> |
| **Rust** | [nostr-sdk](https://crates.io/crates/nostr-sdk)<br><sub>docs: [doc.nostrdevkit.org](https://doc.nostrdevkit.org)</sub> |
| **Go** | [fiatjaf.com/nostr](https://pkg.go.dev/fiatjaf.com/nostr)<br><sub>docs: [pkg.go.dev](https://pkg.go.dev/fiatjaf.com/nostr)</sub> |
| **Python** | [nostr-sdk](https://pypi.org/project/nostr-sdk/)<br><sub>docs: [doc.nostrdevkit.org](https://doc.nostrdevkit.org)</sub> |
| **Kotlin / Android** | [Quartz](https://github.com/vitorpamplona/quartz)<br><sub>docs: [README](https://github.com/vitorpamplona/quartz)</sub> |
| **Swift / iOS** | [nostr-sdk-swift](https://github.com/nostrdevkit/nostr-sdk-swift)<br><sub>docs: [doc.nostrdevkit.org](https://doc.nostrdevkit.org)</sub> |
| **Dart / Flutter** | [ndk](https://github.com/relaystr/ndk)<br><sub>docs: [README](https://github.com/relaystr/ndk)</sub> |

```bash
# JavaScript / TypeScript
npm i nostr-tools
# Rust
cargo add nostr-sdk
# Go
go get fiatjaf.com/nostr@master
# Python
pip install nostr-sdk
# Dart / Flutter
dart pub add ndk
```

Kotlin: add `com.vitorpamplona.quartz:quartz:2.0.0` to Gradle. Swift: add the `nostrdevkit/nostr-sdk-swift` package in SwiftPM.

**In JavaScript, add a state layer once you outgrow raw queries.** nostr-tools gives you keys, events and a relay pool. For a real app you'll want caching, outbox routing and reactive models on top. Pick one of: **applesauce** (reactive store, used by noStrudel), **welshman** (Coracle's stack, strong outbox routing), **NDK** (the most widely deployed, though releases slowed in 2026), or **@nostr/gadgets** if you want to stay close to nostr-tools. [Build a client](Build-a-Client) shows what they automate.

> [!WARNING]
> **Two different "NDKs".** *NDK* in JavaScript is [`@nostr-dev-kit/ndk`](https://github.com/nostr-dev-kit/ndk). *Nostr Dev Kit* is the new name of the Rust project, rust-nostr, and its bindings. And `ndk` on pub.dev is a third, unrelated Dart SDK. Check which one a tutorial means.

## JavaScript / TypeScript

| Library | What it is | Status |
|---|---|---|
| [nostr-tools](https://github.com/nbd-wtf/nostr-tools) | Keys, events, NIP-19/44/46, `SimplePool`. The base most others build on | 🟢 2.25 |
| [@nostr/gadgets](https://github.com/nbd-wtf/nostr-gadgets) | Outbox routing, lists, caching on top of nostr-tools. JSR only | 🟢 0.21 |
| [applesauce](https://applesauce.build) | Reactive event store, models and loaders (RxJS). Used by noStrudel | 🟢 7.0 |
| [welshman](https://welshman.coracle.social) | Coracle's toolkit: networking, routing, store | 🟢 pre-release |
| [Nostrify](https://nostrify.dev) | Deno and web framework: pools, storage, policies | 🟢 0.55 |
| [NDK](https://nostr-dev-kit.github.io/ndk/) | Outbox-aware framework with caches, Svelte and React bindings | 🟡 Feb 2026 |
| [rx-nostr](https://github.com/penpenpng/rx-nostr) | RxJS relay communication layer | 🟢 |
| [@getalby/sdk](https://github.com/getAlby/js-sdk) | Nostr Wallet Connect (NIP-47) client | 🟢 |

```bash
npx jsr add @nostr/gadgets
npm i applesauce-core applesauce-relay
npm i applesauce-signers
npm i @welshman/util @welshman/net
# Nostrify: use npm, its JSR package is stale
npm i @nostrify/nostrify
npm i @nostr-dev-kit/ndk
```

<sub>🔴 Don't use: `nostr-react`, `@nostr-connect/connect`, npm `nostr` (2023), and `@rust-nostr/nostr-sdk`, which is deprecated in favour of `@nostrdevkit/nostr-sdk-web`.</sub>

## Rust

| Crate | What it is | Status |
|---|---|---|
| [nostr](https://crates.io/crates/nostr) | Protocol types and NIPs. Still alpha, expect breaking changes | 🟢 0.45 |
| [nostr-sdk](https://crates.io/crates/nostr-sdk) | Client: pool, outbox routing, databases | 🟢 0.45 |
| `nostr-connect`, `nostr-lmdb`, `nwc`, `nostr-blossom` | NIP-46, storage, Wallet Connect, Blossom | 🟢 |
| [nostr-types](https://github.com/mikedilger/nostr-types) | Types used by Gossip and chorus | 🟡 |

The project moved from `rust-nostr` to [nostrdevkit](https://github.com/nostrdevkit/nostr) in 2026. Old links redirect, but the bindings' package names changed.

<details>
<summary><b>Bindings: the same Rust core in other languages</b></summary>

<br>

All published from [nostrdevkit/nostr-sdk-ffi](https://github.com/nostrdevkit/nostr-sdk-ffi), version 0.45.1 (Aug 2026):

| Language | Package |
|---|---|
| Python | `pip install nostr-sdk` (not `nostr-protocol`, which is dead) |
| Kotlin | `org.nostrdevkit:nostr-sdk`, `-jvm`, `-kmp` (not `org.rust-nostr`) |
| Swift | [nostrdevkit/nostr-sdk-swift](https://github.com/nostrdevkit/nostr-sdk-swift) |
| C# | `dotnet add package Nostr.Sdk` |
| JavaScript | `@nostrdevkit/nostr-sdk-web`, `-node`, `-react-native` |
| Flutter | 🔴 `nostr-sdk-flutter` (unmaintained, says its README) |

</details>

## Go

| Module | Status |
|---|---|
| **[fiatjaf.com/nostr](https://pkg.go.dev/fiatjaf.com/nostr)**: the client library, with `khatru` (relay framework), `eventstore`, `nip29` and more as subpackages. Hosted on Nostr git and browsable at [gitworkshop.dev](https://gitworkshop.dev/fiatjaf.com/nostrlib). No semver tags yet, so pin a commit | 🟢 |
| [github.com/nbd-wtf/go-nostr](https://github.com/nbd-wtf/go-nostr): use the module above | 🔴 archived (last release Nov 2025) |
| [github.com/fiatjaf/khatru](https://github.com/fiatjaf/khatru): now `fiatjaf.com/nostr/khatru` | 🔴 archived (last release Sep 2025) |

## Python

| Package | Status |
|---|---|
| **[nostr-sdk](https://pypi.org/project/nostr-sdk/)**: Rust-backed, async, broadest NIP coverage. [Example: Quick start](Quick-Start#6--do-it-in-code) | 🟢 |
| [pynostr](https://github.com/holgern/pynostr): pure Python, fine for scripts | 🟡 Aug 2025 |
| `nostr` (python-nostr) and `nostr-protocol` | 🔴 dead |

> [!NOTE]
> PyPI's `nostr-tools` is an **unrelated** project that happens to share the JavaScript library's name.

## Mobile and other languages

| Language | Libraries | Status |
|---|---|---|
| Kotlin | [Quartz](https://github.com/vitorpamplona/quartz): events, NIP-44, relay client, SQLite store, for JVM, Android, iOS and Linux | 🟢 |
| Java | [nostr-java](https://github.com/tcheeric/nostr-java) (from its own Maven repo, not Central) · [nostr4j](https://github.com/NostrGameEngine/nostr4j) | 🟢 |
| Swift | [nostr-sdk-swift](https://github.com/nostrdevkit/nostr-sdk-swift) · [nostrdb](https://github.com/damus-io/nostrdb) (embedded event DB from Damus) | 🟢 |
| Swift | [nostr-sdk-ios](https://github.com/nostr-sdk/nostr-sdk-ios) | 🟡 Feb 2025 |
| Dart | [ndk](https://github.com/relaystr/ndk) · [dart_nostr](https://github.com/anasfik/nostr) | 🟢 · 🟡 |
| C# / F# | [NNostr](https://github.com/Kukks/NNostr) · `Nostr.Sdk` · [Nostra](https://github.com/lontivero/Nostra) | 🟢 |
| PHP | [nostr-php](https://github.com/nostrver-se/nostr-php) (Composer: `swentel/nostr-php`) | 🟢 |
| Ruby | [nostr_ruby](https://github.com/dtonon/nostr-ruby) | 🟢 |
| C | [libnostr-c](https://github.com/privkeyio/libnostr-c) · [noscrypt](https://github.com/VnUgE/noscrypt) (crypto only) | 🟢 |
| Perl | [Net::Nostr](https://metacpan.org/pod/Net::Nostr) | 🟢 |
| Zig, Haskell, Elixir | [zig-nostr](https://github.com/zig-nostr/nostr) · [nostr.hs](https://github.com/delirehberi/nostr.hs) · [nostr-elixir](https://github.com/nostrdevkit/nostr-elixir) | 🟢 small |

No maintained Scala library turned up. From Scala, use a JVM library such as Quartz or nostr-java.

## 💡 Choosing well

- **Prefer libraries that handle the outbox model** (NIP-65) for you: applesauce, gadgets, welshman, NDK, nostr-sdk, Quartz. Otherwise you'll miss most users' posts.
- **Don't hold user keys if you can avoid it.** The main picks (nostr-tools, applesauce, NDK, nostr-sdk and its bindings, Quartz) can sign through NIP-07, NIP-46 or NIP-55. Check before you choose a smaller library. See [Signers & login](Extensions).
- **Pin versions.** Most Nostr libraries are below 1.0 and change APIs between minor releases.
- **Check old lists before copying from them.** [awesome-nostr](https://github.com/aljazceru/awesome-nostr) is useful, but in October 2026 it still pointed at several archived or moved repos.

---

**← [Protocol basics](Protocol-Basics)** &nbsp;·&nbsp; **Next: [Signers & login →](Extensions)**
