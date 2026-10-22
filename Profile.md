![Nostr profiles: kind 0](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Profile.svg)

Read this when your client shows a user's name and avatar, or lets them edit their profile. A profile is a kind 0 event whose `content` is a stringified JSON object. This page lists the fields clients actually read, and gives tested commands to fetch, publish and edit one.

## 🧱 Kind 0 fields

| Field | Meaning |
|---|---|
| `name`<br><sub>[NIP-01](https://github.com/nostr-protocol/nips/blob/master/01.md)</sub> | Nickname or full name. Always set it, even when `display_name` is set. |
| `about`<br><sub>NIP-01</sub> | Short bio |
| `picture`<br><sub>NIP-01</sub> | Avatar URL |
| `display_name`<br><sub>[NIP-24](https://github.com/nostr-protocol/nips/blob/master/24.md)</sub> | Longer name with richer characters |
| `website`<br><sub>NIP-24</sub> | Any web URL related to the author |
| `banner`<br><sub>NIP-24</sub> | Wide (~1024×768) background image URL |
| `bot`<br><sub>NIP-24</sub> | `true` if the content is wholly or partly automated |
| `birthday`<br><sub>NIP-24</sub> | `{"year", "month", "day"}`, each part optional |
| `nip05`<br><sub>[NIP-05](https://github.com/nostr-protocol/nips/blob/master/05.md)</sub> | `name@domain`, checked against `https://domain/.well-known/nostr.json` |
| `lud16` / `lud06`<br><sub>[NIP-57](https://github.com/nostr-protocol/nips/blob/master/57.md)</sub> | Lightning address / LNURL for zaps |

> [!WARNING]
> **Deprecated (NIP-24):** `displayName` (use `display_name`) and `username` (use `name`). You will still see them in the wild. Read them as fallbacks, but don't write them.

Related data that is **not** in kind 0:

- **Linked identities** (GitHub, Mastodon, Bluesky…) are kind 10011 `i` tags ([NIP-39](https://github.com/nostr-protocol/nips/blob/master/39.md)). They moved out of kind 0 in 2026.
- **Relay list** is kind 10002 ([NIP-65](https://github.com/nostr-protocol/nips/blob/master/65.md)). The old relay map in kind 3 `content` is deprecated.
- **Image metadata:** a kind 0 event MAY carry `imeta` tags for `picture` and `banner` ([NIP-92](https://github.com/nostr-protocol/nips/blob/master/92.md)).

## 🔌 Fetch a profile

On the public network, `wss://purplepag.es` is a good place to look up profiles. Tested with nak v0.21.2:

```bash
PK=<hex pubkey>
nak req -k 0 -a $PK -l 1 wss://purplepag.es \
  | jq '.content | fromjson'
```

> [!TIP]
> Real profiles contain all sorts of extra keys, including `pubkey`, `npub`, `created_at` and arbitrary `fields` arrays copied into `content`. Parse defensively, ignore what you don't understand, and expect `content` that isn't valid JSON at all. If you ask several relays, keep the event with the newest `created_at`.

## 🧱 Publish and edit

Tested against `nak serve` (`ws://localhost:10547`), with a throwaway key from `export NOSTR_SECRET_KEY=$(nak key generate)`:

```bash
R=ws://localhost:10547

# build the JSON with jq, then publish it as kind 0
P=$(jq -nc '{
  name: "alice", display_name: "Alice",
  about: "testing",
  picture: "https://example.com/a.jpg",
  nip05: "alice@example.com",
  lud16: "alice@example.com"
}')
nak event -k 0 -c "$P" $R
```

To change one field, fetch the newest profile, edit it and publish the result. This keeps every other field and any tags:

```bash
PK=$(echo "$NOSTR_SECRET_KEY" | nak key public)

nak req -k 0 -a $PK $R \
  | jq -s -c 'max_by(.created_at) | {kind, tags,
      content: (.content | fromjson
        | .about = "new bio" | tojson)}' \
  | nak event $R
```

> [!IMPORTANT]
> Kind 0 is replaceable. Each publish replaces the whole object, so send every field, not just the one you changed. A client that writes a profile from a stale or partial copy wipes the user's other fields. Test against a local relay, not a real account.

## 📚 Linked data view

The Nostr Community Group also publishes profiles as linked data. The current form is the did:nostr DID document (`did:nostr:<hex>`, with a `profile` object); see the [did:nostr spec](https://nostrcg.github.io/did-nostr/) and [Social graph § Community Group work](Social-Graph#-community-group-work).

<details><summary><b>The 2023 JSON-LD field mapping</b></summary>

<br>

In 2023, nostr.social wrapped a profile as `mainEntity`, with the `https://w3id.org/nostr/context` context. Each field was a path such as `.mainEntity.name`:

- **From kind 0:** `name`, `about`, `picture`, `banner`, `website`, `display_name`, `nip05`, `lud06`, `lud16`, plus the deprecated `displayName` and `username`.
- **From other events:** `following` (kind 3 `p` tags), `relay` (now kind 10002), `identities` (NIP-39, now kind 10011), `badges` (NIP-58).
- **Computed:** `nip05valid` (the NIP-05 check result), `reactions`, `webOfTrustScore` (compare the NIP-85 `rank`).

</details>

---

**← [Open-source clients](Client-Implementations)** &nbsp;·&nbsp; **Next: [Social graph →](Social-Graph)**
