# Nostr Relays

Welcome to the Nostr Relays Wiki! This page provides an overview of various Nostr relay implementations across different programming languages and platforms. Nostr relays are essential components of the Nostr network, as they route messages between clients and store events. Explore these diverse implementations to find the one best suited for your project.

## Table of Contents

- [TypeScript](#typescript)
- [JavaScript/Node.js](#javascript-nodejs)
- [Rust](#rust)
- [Ruby](#ruby)
- [Python](#python)
- [Links](#links)
- [Contributing](#contributing)

![image](https://github.com/nostrcg/devguide/assets/65864/629c51bd-9492-4905-9d5a-c0c3eec47dc9)

## C++

### Strfry

- **Description**: A Nostr relay implemented over a protocol extension called "yesstr", which is primarily designed for relay-to-relay communication but could also be used by sophisticated clients.
- **Repository**: [Strfry](https://github.com/hoytech/strfry)

### cagliostr

- **Descriptin**: High performance Nostr Relay written in C++, sqlite3
- **Repository**: [cagliostr](https://github.com/mattn/cagliostr)

## TypeScript

### Nostream

- **Description**: A Nostr relay written in TypeScript. This implementation is production-ready.
- **Repository**: [Nostream](https://github.com/Cameri/nostream)

## JavaScript/Node.js

### Fonstr

- **Package**: [fonstr](https://www.npmjs.com/package/fonstr)
- **Repository**: [fonstr](https://github.com/nostrapps/fonstr)
- **Description**: A simple and efficient Nostr relay server implemented using Fastify and WebSockets.

Fonstr is an experimental relay designed to run on phone and should be used for testing purposes only.

## Rust

### nost-rs-relay

- **Description**: A self-contained nostr relay Written in Rust.
- **Repository**: [nostr-rs-relay](https://docs.rs/nostr-rs-relay/latest/nostr_rs_relay/)

### chorus
- **Description**: Chorus is a nostr relay.
- **Repository**: [chorus](https://github.com/mikedilger/chorus)

## Ruby

### saltivka

- **Description**: A self-contained nostr relay Written in Ruby.
- **Repository**: [saltivka](https://github.com/viktorvsk/saltivka)


## Python

### PyRelay

- **Description**: A Python implementation of a Nostr relay using asyncio.
- **Repository**: [PyRelay](https://github.com/johnny423/pyrelay)

### Others

- [[hyper-nostr]]

## Links

- https://nostr.how/en/relays
- https://relays.xport.top/
- [List of relays - petrkr](https://nostr.petrkr.net/relays.htm)
- https://nostr.com/relays/implementations
- https://next.nostr.watch/relays/find
- https://nostrudel.ninja/#/relays
- [Relay Guide](Https://relay.guide)
- [[Tutorials]]

## Contributing

If you know of any other Nostr relay implementations or have created one yourself, feel free to add them to this list or reach out to the maintainers to get them added. Contributions are always welcome!