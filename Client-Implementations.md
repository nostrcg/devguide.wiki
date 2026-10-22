![Open-source clients to learn from](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Client-Implementations.svg)

Reading a working client is the fastest way to learn how outbox routing, caching, zaps or DMs are really done. This page is for developers who want a codebase to read. Every client below is open source, and every repo URL was checked with the GitHub API.

**Where to start:** building a web client? Read Coracle (outbox routing) or noStrudel (applesauce). Building for iOS? Read Damus. Android? Read Amethyst.

🟢 active (commit or release in the last ~6 months) · 🟡 quiet (6–12 months) · 🔴 archived, dead or unmaintained · checked Oct 2026

## Mobile and desktop

| Client | Status | Worth reading for |
|---|---|---|
| **Damus** · [repo](https://github.com/damus-io/damus)<br><sub>iOS, macOS · Swift</sub> | 🟢 | Uses [nostrdb](https://github.com/damus-io/nostrdb), an embedded C event database |
| **Notedeck** · [repo](https://github.com/damus-io/notedeck)<br><sub>Linux, macOS, Windows, Android · Rust</sub> | 🟢 | Multi-column client from the Damus team, also on nostrdb |
| **Amethyst** · [repo](https://github.com/vitorpamplona/amethyst)<br><sub>Android · Kotlin</sub> | 🟢 v1.19.0 | Very wide NIP coverage; its protocol layer is the [Quartz](https://github.com/vitorpamplona/quartz) library |
| **Primal** · [Android](https://github.com/PrimalHQ/primal-android-app) · [iOS](https://github.com/PrimalHQ/primal-ios-app) · [web](https://github.com/PrimalHQ/primal-web-app)<br><sub>Kotlin, Swift, TypeScript (Solid)</sub> | 🟢 | The primal.net apps |
| **Nostur** · [repo](https://github.com/nostur-com/nostur-ios-public)<br><sub>iOS, macOS · Swift</sub> | 🟢 | Native Swift client |
| **0xchat** · [repo](https://github.com/0xchat-app/0xchat-app-main)<br><sub>Android, iOS, desktop · Dart (Flutter)</sub> | 🟢 | Private chat and groups |
| **White Noise** · [iOS](https://github.com/marmot-protocol/whitenoise-ios) · [Android](https://github.com/marmot-protocol/whitenoise-android) · [web](https://github.com/marmot-protocol/whitenoise-web)<br><sub>Swift, Kotlin, TypeScript</sub> | 🟢 | MLS group messaging over Nostr ([Marmot](https://github.com/marmot-protocol/marmot)) |
| **YakiHonne** · [mobile](https://github.com/YakiHonne/mobile-app) · [web](https://github.com/YakiHonne/web-app)<br><sub>Dart (Flutter), JavaScript</sub> | 🟢 | Social and payments client |
| **Gossip** · [repo](https://github.com/mikedilger/gossip)<br><sub>Linux, macOS, Windows · Rust</sub> | 🔴 marked idle 2026 | The early outbox-model reference client. Its author marked it idle; the [YGGverse/gossip](https://github.com/YGGverse/gossip) fork continues it (🟢 Jul 2026) |

## Web

| Client | Status | Worth reading for |
|---|---|---|
| **Jumble** · [repo](https://github.com/CodyTseng/jumble)<br><sub>TypeScript</sub> | 🟢 | Browsing feeds relay by relay |
| **noStrudel** · [repo](https://github.com/hzrd149/nostrudel)<br><sub>TypeScript</sub> | 🟢 | Power-user "sandbox"; built on [applesauce](https://github.com/hzrd149/applesauce) by the same author |
| **Coracle** · [repo](https://github.com/coracle-social/coracle)<br><sub>Svelte</sub> | 🟢 | Outbox routing, built on [welshman](https://github.com/coracle-social/welshman) |
| **Flotilla** · [repo](https://github.com/coracle-social/flotilla)<br><sub>Svelte</sub> | 🟢 | Discord-style relay-based communities (PWA) |
| **Snort** · [repo](https://github.com/v0l/snort)<br><sub>TypeScript (React)</sub> | 🟢 | Its core is the `@snort/system` library |
| **Iris** · [repo](https://github.com/irislib/iris-client)<br><sub>TypeScript</sub> | 🟢 | Offline-first, social-graph filtering. Main development is on git.iris.to; GitHub is kept updated |
| **Ditto** · [repo](https://gitlab.com/soapbox-pub/ditto) · [mirror](https://github.com/soapbox-pub/ditto)<br><sub>TypeScript</sub> | 🟢 | Built with [Nostrify](https://nostrify.dev) |

Primal, White Noise and YakiHonne web apps are linked in the table above.

> [!TIP]
> Most of these clients wrap a reusable library. If you want to build rather than read, start with the library: see [Libraries](Libraries).

## 🪦 Moved, archived or dead

| Project | What happened |
|---|---|
| Iris (old) [irislib/iris-messenger](https://github.com/irislib/iris-messenger) | 🔴 archived; replaced by iris-client |
| White Noise (Flutter) [marmot-protocol/whitenoise](https://github.com/marmot-protocol/whitenoise) | 🔴 archived; split into the iOS, Android and web repos above |
| YakiHonne's old repos | 🔴 archived 2025 (`yakihonne-web-app`, `yakihonne-mobile-app`); use `web-app` and `mobile-app` |
| Nosky [KotlinGeekDev/Nosky](https://github.com/KotlinGeekDev/Nosky) | 🔴 archived (last push Nov 2024) |
| Nozzle [dluvian/Nozzle](https://github.com/dluvian/Nozzle) | 🔴 archived (Apr 2024); the old `kaiwolfram/Nozzle` link is a 404 |
| Hamstr [styppo/hamstr](https://github.com/styppo/hamstr) | 🔴 no commits since Jul 2023 |
| Oddbean (oddbean.com) | Site still loads; no source repo found |

---

**← [NIP-98 HTTP auth](NIP‐98)** &nbsp;·&nbsp; **Next: [Profile metadata →](Profile)**
