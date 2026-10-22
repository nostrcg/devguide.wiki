![nak: the Nostr army knife](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-NAK.svg)

nak is the command-line tool most Nostr developers keep open: it makes keys, signs and publishes events, queries relays, runs a throwaway relay, acts as a bunker, and signs HTTP requests. This page is a tested cheat-sheet for nak **v0.21.2** (Oct 2026), for anyone who works with Nostr from a terminal. Run `nak <command> --help` for every flag.

**Jump to:** [Install](#-install) · [Keys](#-keys) · [Publish](#make-and-publish-events) · [Query](#query-relays) · [Gotchas](#%EF%B8%8F-gotchas) · [serve](#serve-a-throwaway-relay) · [bunker](#bunker-a-nip-46-remote-signer) · [curl](#curl-http-with-nip-98-auth) · [More](#-more-git-mcp-fs)

## 📦 Install

```bash
# one-liner from the README (Linux / macOS)
curl -sSL https://raw.githubusercontent.com/fiatjaf/nak/master/install.sh | sh

# or, with Go
go install github.com/fiatjaf/nak@latest

# or, with Homebrew
brew install nak
```

Other options from the [README](https://github.com/fiatjaf/nak): `yay -S nak-bin` (Arch), `nix-env --install nak` (Nix), or a binary from [releases](https://github.com/fiatjaf/nak/releases).

```bash
# prints: nak version v0.21.2
nak --version
```

> [!TIP]
> No terminal? **nak web** at [nak.nostr.com](https://nak.nostr.com) does the same decode, encode, sign and publish jobs in the browser.

## 🔑 Keys

Every signing command reads `$NOSTR_SECRET_KEY` (hex, nsec, ncryptsec or a `bunker://` URL). For experiments, use a throwaway key:

```bash
export NOSTR_SECRET_KEY=$(nak key generate)
```

For a real key, type it without echo so it never lands in your shell history:

```bash
read -rs NOSTR_SECRET_KEY && export NOSTR_SECRET_KEY
```

With neither set, nak signs with a per-machine default key (`nak key default` shows it). The commands below read the secret from stdin, so it stays out of `ps` and history:

```bash
# new hex secret key
nak key generate

# hex public key
echo "$NOSTR_SECRET_KEY" | nak key public

# nsec1…
echo "$NOSTR_SECRET_KEY" | nak encode nsec

# npub1…
nak encode npub <hex-pubkey>

# ncryptsec1… (NIP-49); the passphrase is still in history
echo "$NOSTR_SECRET_KEY" | nak key encrypt 'passphrase'

# back to hex
nak key decrypt ncryptsec1… 'passphrase'
```

Clear your history after `key encrypt`, or use it only with throwaway keys.

## Encode and decode

NIP-19 codes and NIP-05 names:

```bash
nak decode npub1xtscya34g58tk0z605fvr788k263gsu6cy9x0mhnm87echrgufzsevkk5s
# 32e1827635450ebb3c5a7d12c1f8e7b2b514439ac10a67eef3d9fd9c5c68e245

nak encode nprofile --relay wss://relay.primal.net <hex-pubkey>
nak encode nevent --relay wss://relay.primal.net <event-id>

# NIP-05 name → pubkey + relays (JSON)
nak decode _@fiatjaf.com
```

## Make and publish events

Start a local relay first (`nak serve`, [below](#serve-a-throwaway-relay)), then:

```bash
nak event -c 'hello' ws://localhost:10547
nak event -k 1 -c 'tagged' -t t=nostr -t e=<event-id> \
  ws://localhost:10547

# addressable event
nak event -k 30023 -d my-article -t title='Hello' -c '# Title'

# NIP-13 proof of work
nak event --pow 12 -c 'mined'

# one signed event, several relays
nak event -c 'one note, many relays' \
  ws://localhost:10547 ws://localhost:10548
```

With no relay URL, `nak event` just prints the signed JSON. Check any event with `nak verify`:

```bash
nak event -c test | nak verify && echo ok
```

## Query relays

```bash
# last 5 notes
nak req -k 1 -l 5 wss://relay.primal.net

# one author's notes, content only
nak req -k 1 -a <hex-pubkey> wss://relay.primal.net | jq -r .content

# since one hour ago (GNU date)
nak req -k 1 -s "$(date -d '1 hour ago' +%s)" wss://relay.primal.net

# live feed: -l 0 skips stored events
nak req -k 1 -l 0 --stream wss://relay.primal.net | head -n 20

# use the author's NIP-65 write relays
nak req --outbox -a <hex-pubkey> -k 1 -l 3

# no relay: print the REQ, or just the filter
nak req -k 1 -l 2
nak req -k 1 -l 2 --bare
```

`fetch` finds events by code or name, using relay hints and outbox relays:

```bash
# every version of the profile the relays still hold
nak fetch -k 0 npub1…

# just the newest one
nak fetch -k 0 npub1… | jq -s 'max_by(.created_at)'

# uses the relay hints inside the code
nak fetch nevent1…

# works with NIP-05 too
nak fetch _@fiatjaf.com
```

Counts, relay lists and profiles:

```bash
# NIP-45: follow lists that include this pubkey, on that relay
nak count -k 3 -p <hex-pubkey> wss://relay.primal.net

# the user's NIP-65 relays, one per line
nak relays npub1…

# name, about, nip05 (verified), relays, follow count
nak profile npub1…
```

Filters take **hex** pubkeys and ids. Convert with `nak decode npub1…`.

## ⚠️ Gotchas

**stdin.** Both `nak event` and `nak req` read from stdin whenever it isn't a terminal (`event` reads a template, `req` reads filters). Inside a `while read` loop or a script, nak swallows the rest of your input. Add `</dev/null`:

```bash
while read -r relay; do
  nak event -c 'hi' "$relay" </dev/null
done < relays.txt
```

**relay.damus.io returns HTTP 503** to nak and websocat from many hosts (Oct 2026), while browsers still connect. It looks like user-agent filtering. Retry, or use `wss://relay.primal.net`, `wss://relay.nostr.net` or `wss://nos.lol` from the command line.

## `serve`: a throwaway relay

```bash
# ws://localhost:10547, in memory
nak serve
nak serve --port 10548

# NIP-77 sync
nak serve --negentropy

# also a Blossom media server on the same port
nak serve --blossom

# require NIP-42 AUTH
nak serve --auth

# preload events
nak serve --events dump.jsonl
```

Everything is lost on exit, which is what you want for tests. With `--blossom`:

```bash
nak blossom --server http://localhost:10547 upload photo.jpg
nak blossom --server http://localhost:10547 list
```

## `sync` (negentropy)

```bash
# two-way: each side gets what the other has; -k, -a, -s narrow it
timeout 60 nak sync ws://localhost:10547 ws://localhost:10548
```

Both sides need NIP-77 (`nak serve --negentropy`). If either lacks it, `sync` hangs with no error, hence the `timeout`.

## Relay info and admin

```bash
# NIP-11 document as JSON
nak relay wss://relay.primal.net

# NIP-86 management API
nak admin supportedmethods wss://your.relay.example
nak admin banpubkey wss://your.relay.example \
  --pubkey <hex> --reason spam
nak admin listbannedpubkeys wss://your.relay.example
```

`nak admin` signs each call with a NIP-98 header ([NIP-98 HTTP auth](NIP‐98)) from your key, so the relay must list that key as an admin. `nak serve` accepts NIP-86 calls but supports no methods (`supportedmethods` returns `[]`), so test admin calls against your real relay.

## `bunker`: a NIP-46 remote signer

```bash
# signs with $NOSTR_SECRET_KEY; no --sec on the command line
nak bunker ws://localhost:10547
```

It prints the `bunker://…` URL to paste into a client:

```text
listening at [ws://localhost:10547]:
  pubkey: 4f2dc8fe…
  to restart: nak bunker --sec <YOUR SECRET KEY IN HEX> ws://…
  bunker: bunker://4f2dc8fe…?relay=ws%3A%2F%2Flocalhost…&secret=odXI…
```

> [!CAUTION]
> The **"to restart"** line prints your secret key in plain text. Use a throwaway key for tests, and don't run `nak bunker` where the terminal is recorded, logged or shared (CI, screen shares, `tee`). Each `secret=` works for one connection only, and nak prints a fresh one after use.

Any nak command can then sign through the bunker:

```bash
nak event --sec 'bunker://…' -c 'signed remotely' ws://localhost:10547
```

For the client-initiated flow, run `nak bunker --persist --profile me …`, then `nak bunker connect --profile me 'nostrconnect://…'`. App-side code: [Signers & login](Extensions).

## `curl`: HTTP with NIP-98 auth

```bash
nak curl https://api.example.com/private
```

nak adds an `Authorization: Nostr …` header, then calls your system `curl` with the other arguments. It sends no `payload` tag, so servers that check the body reject POSTs. Details and server code: [NIP-98 HTTP auth](NIP‐98).

## Encrypt, decrypt, gift-wrap

```bash
# NIP-44 by default, base64 out
nak encrypt -p <their-hex-pubkey> 'secret message'

# run with the other side's key
nak decrypt -p <their-hex-pubkey> '<base64>'

# NIP-04 (deprecated)
nak encrypt --nip04 -p <pubkey> 'legacy'
```

`encrypt` takes the plaintext as an argument, not from stdin. NIP-59 gift wrap, as used by NIP-17 DMs, with throwaway keys:

```bash
ALICE=$(nak key generate)
BOB=$(nak key generate)
BOB_PK=$(echo "$BOB" | nak key public)

NOSTR_SECRET_KEY=$ALICE nak event -k 14 -p $BOB_PK -c 'hi bob' \
  </dev/null | NOSTR_SECRET_KEY=$ALICE nak gift wrap -p $BOB_PK \
  > wrap.json
NOSTR_SECRET_KEY=$BOB nak gift unwrap < wrap.json
```

A real NIP-17 client also wraps a copy to the sender (`-p $ALICE_PK`), so sent messages show up on the sender's other devices.

## Offline reference

```bash
# tags and content schema for a kind
nak kind 10002

# list all NIPs, or print one
nak nip
nak nip 98
```

## 🧰 More: git, mcp, fs

```bash
# NIP-34 git over Nostr
nak git clone npub180cvv07tjdrrgpa0j7j7tmnyl2yr6yr7l8j4s3evf6u64th6gkwsyjh6w6/nostrlib

# inside your repo: set up NIP-34 metadata
nak git init

# MCP server over stdio for AI agents
nak mcp

# FUSE filesystem of Nostr events (experimental; needs FUSE)
# stays in the foreground
mkdir ~/nostr && nak fs ~/nostr
# in another terminal: each note is a file
ls ~/nostr/npub1…/notes
# unmount (Linux)
fusermount -u ~/nostr
```

`nak mcp` exposes tools such as `read_events_from_relay`, `search_profile` and `publish_note`. Most MCP clients take an entry like `{ "mcpServers": { "nak": { "command": "nak", "args": ["mcp"] } } }`. Without `NOSTR_SECRET_KEY`, `publish_note` signs with nak's per-machine default key, so give the agent a dedicated throwaway key, never your own.

Run `nak --help` for the other subcommands.

## 📚 Links

- Source and README: [github.com/fiatjaf/nak](https://github.com/fiatjaf/nak)
- Browser version: [nak.nostr.com](https://nak.nostr.com)
- nak is built on [fiatjaf.com/nostr](https://pkg.go.dev/fiatjaf.com/nostr), the successor to go-nostr (see [Libraries](Libraries)). The old `nostcat` tool (2022) is dead; use nak.

---

**← [Relay explorers](Relay-Explorers)** &nbsp;·&nbsp; **Next: [websocat →](Websocat)**
