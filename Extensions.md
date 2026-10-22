![Signers & login (NIP-07, 46, 55)](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Extensions.svg)

Your app should never ask users to paste an `nsec`. Ask a **signer** instead: a browser extension (NIP-07), a remote bunker (NIP-46) or an Android signer app (NIP-55). This page is for client developers: the minimum code for each, plus which signers are alive in October 2026.

**What to tell your users:** desktop, use Alby or nos2x (nos2x-fox on Firefox); Android, use Amber. iOS has no NIP-55 equivalent and no mature signer yet: use a NIP-46 bunker, either one of the young iOS apps (Clave, Aegis) or a bunker on another device (Amber on Android). Support `nostrconnect://` QR login so any of them works.

**Jump to:** [NIP-07](#nip-07-browser-extensions-windownostr) · [NIP-46](#nip-46-remote-signing-bunkers) · [NIP-55](#nip-55-android-signer-apps) · [All three](#supporting-all-three) · [Signers in 2026](#-signers-alive-in-2026) · [Testing](#-testing)

## NIP-07: browser extensions (`window.nostr`)

[NIP-07](https://github.com/nostr-protocol/nips/blob/master/07.md) extensions inject `window.nostr` into every page.

| Method | Status |
|---|---|
| `getPublicKey(): string` | **required**, returns hex |
| `signEvent({created_at, kind, tags, content}): Event` | **required**, adds `id`, `pubkey`, `sig` |
| `nip44.encrypt(pubkey, plaintext)` / `nip44.decrypt(pubkey, ciphertext)` | optional, use for new encryption |
| `nip04.encrypt` / `nip04.decrypt` | optional, **deprecated** |

There is no `getRelays()`: read the user's relays from their kind 10002 event ([NIP-65](https://github.com/nostr-protocol/nips/blob/master/65.md)).

### Log in

```js
async function login() {
  if (!window.nostr) throw new Error('No NIP-07 signer found')
  // hex pubkey; the first call usually opens a permission prompt
  return window.nostr.getPublicKey()
}
```

Call it from a button click, not on page load: extensions inject `window.nostr` at `document_end`. Check `window.nostr.nip44` before you offer encryption.

### Sign and publish

```js
import { SimplePool } from 'nostr-tools/pool'

const pool = new SimplePool()
// a local test relay; in production use the user's write relays (kind 10002)
const relays = ['ws://localhost:10547']

// signer: window.nostr, or a BunkerSigner (below)
async function post(signer, text) {
  const event = await signer.signEvent({
    kind: 1,
    created_at: Math.floor(Date.now() / 1000),
    tags: [],
    content: text,
  })
  // resolves when the first relay says OK
  await Promise.any(pool.publish(relays, event))
  return event
}
```

Call it as `post(window.nostr, 'hello')`. Swap in the user's own write relays (their kind 10002) for real use.

### Prove it to your own server (optional)

Only if you run an API that needs to know who is calling. This makes a NIP-98 header (see [NIP-98 HTTP auth](NIP‐98)):

```js
async function authHeader(url, method) {
  const auth = await window.nostr.signEvent({
    kind: 27235,
    created_at: Math.floor(Date.now() / 1000),
    tags: [['u', url], ['method', method]],
    content: '',
  })
  // btoa is fine for ASCII; use a UTF-8-safe base64 otherwise
  return 'Nostr ' + btoa(JSON.stringify(auth))
}
```

The server side is on the [NIP-98 HTTP auth](NIP‐98) page.

Tested: nostr-tools 2.25.2 · Node 24 against a stub `window.nostr` and a local `nak serve` · Oct 2026. The header passed `nip98.validateToken`.

## NIP-46: remote signing (bunkers)

[NIP-46](https://github.com/nostr-protocol/nips/blob/master/46.md) moves the key to another device or server. The app and the signer talk through a relay with kind 24133 events, encrypted with NIP-44. There are two ways to connect.

**`bunker://` (the signer starts).** The user copies a URL from their signer into your app:

```text
bunker://<remote-signer-pubkey>?relay=wss://relay.example.com&secret=<one-time-secret>
```

```js
import { generateSecretKey } from 'nostr-tools/pure'
import { BunkerSigner, parseBunkerInput } from 'nostr-tools/nip46'

// the bunker://… string the user pasted
const bp = await parseBunkerInput(userInput)
// throwaway key for this app session
const local = generateSecretKey()
const signer = BunkerSigner.fromBunker(local, bp)
await signer.connect()

// always ask: it may differ from the signer's own key
const pubkey = await signer.getPublicKey()
const signed = await post(signer, 'signed by my bunker')
await signer.close()
```

**`nostrconnect://` (your app starts).** Show a URL or QR code; the user pastes or scans it in their signer:

```js
import { generateSecretKey, getPublicKey } from 'nostr-tools/pure'
import { bytesToHex } from 'nostr-tools/utils'
import { BunkerSigner, createNostrConnectURI } from 'nostr-tools/nip46'

const local = generateSecretKey()
const uri = createNostrConnectURI({
  clientPubkey: getPublicKey(local),
  relays: ['wss://relay.example.com'],
  // 128 random bits from a CSPRNG; never Math.random()
  secret: bytesToHex(crypto.getRandomValues(new Uint8Array(16))),
  name: 'My App',
  perms: ['sign_event:1'],
})
// show it as a QR code or copy button
console.log(uri)

// waits up to 2 minutes for the signer
const signer = await BunkerSigner.fromURI(local, uri, {}, 120_000)
console.log('connected, user pubkey:', await signer.getPublicKey())
```

The `secret` stops another signer from answering in the user's place: `fromURI` ignores any reply that doesn't echo it back.

Tested: nostr-tools 2.25.2 · `bunker://` against `nak bunker` on a local `nak serve`; `nostrconnect://` against a minimal NIP-46 signer script (it connected and signed; a reply with the wrong secret was ignored) · Oct 2026. To test the `bunker://` flow yourself:

```bash
# ws://localhost:10547
nak serve &

# a throwaway key; prints a bunker:// URL
NOSTR_SECRET_KEY=$(nak key generate) nak bunker ws://localhost:10547
```

`nak bunker` prints its secret key on the "to restart" line; see the caution on [nak](NAK#bunker-a-nip-46-remote-signer).

Rules worth knowing:

- A `bunker://` `secret` works for one connection only.
- After `connect`, always call `get_public_key`: the signer's pubkey and the user's pubkey may differ.
- **Handle `auth_url`.** Some signers ask the user to approve at a URL. Pass `{ onauth: url => window.open(url, '_blank', 'width=600,height=800') }` as the third argument to `BunkerSigner.fromBunker` (for `fromURI` it is the third argument too, `bunkerParams`). Without it, nostr-tools only logs a console warning and the request never resolves.
- **Survive reloads without pairing again.** Store the local secret key and the bunker pointer (pubkey and relays) in local storage, and rebuild the signer with `fromBunker` on reload. Don't call `connect` again: the `bunker://` secret was one-time. Delete both on logout.
- **Show that you are waiting.** Every `signEvent` and `nip44Decrypt` is a round trip to the signer, often the user's phone, and nostr-tools has no request timeout. Show a pending state, give up after about 30 s with a clear message ("approve in your signer app"), and never block rendering on a signature.
- **Follow `switch_relays`.** `fromURI` asks the signer for its preferred relays after connecting. With `fromBunker`, call `await signer.switchRelays()` after `connect()`. Either way, keep using (and store) `signer.bp.relays`.

Keeping a session across reloads, with the `local` and `signer` from the `bunker://` example:

```js
import { bytesToHex, hexToBytes } from 'nostr-tools/utils'

const onauth = url =>
  window.open(url, '_blank', 'width=600,height=800')

// after connect() and switchRelays(): remember the session
localStorage.setItem('nip46', JSON.stringify({
  sk: bytesToHex(local),
  pubkey: signer.bp.pubkey,
  relays: signer.bp.relays,
}))

// on the next page load: rebuild it, no connect(), no new pairing
const saved = JSON.parse(localStorage.getItem('nip46'))
const restored = BunkerSigner.fromBunker(
  hexToBytes(saved.sk),
  { pubkey: saved.pubkey, relays: saved.relays, secret: null },
  { onauth },
)

// on logout
localStorage.removeItem('nip46')
```

Tested: nostr-tools 2.25.2 against `nak bunker` on a local `nak serve` · Oct 2026. The rebuilt signer returned the same pubkey and signed without pairing again. The stored secret is the throwaway session key, not the user's key, but it can still ask the bunker to sign, so treat it like a session token.

## NIP-55: Android signer apps

[NIP-55](https://github.com/nostr-protocol/nips/blob/master/55.md) lets Android apps (and web pages opened on Android) ask a signer app such as [Amber](https://github.com/greenart7c3/Amber) to sign, using the `nostrsigner:` URI scheme. Native apps use Intents (the signer opens and asks the user) or a Content Resolver (background, for permissions the user chose to remember). Web pages open a `nostrsigner:` URL and receive the result through a `callbackUrl` or the clipboard.

Detect a signer (from the spec):

```kotlin
fun isExternalSignerInstalled(context: Context): Boolean {
  val intent = Intent(Intent.ACTION_VIEW, Uri.parse("nostrsigner:"))
  return context.packageManager.queryIntentActivities(intent, 0).isNotEmpty()
}
```

Declare the `nostrsigner` scheme in `<queries>` in your `AndroidManifest.xml` first; the spec has the full request formats. Amber also speaks NIP-46, so web apps can reach it through `nostrconnect://`.

## Supporting all three

`window.nostr` and nostr-tools' `BunkerSigner` share the same `getPublicKey()` / `signEvent()` shape, which is why `post(signer, text)` above takes either. Write the rest of your app against that shape and pick the signer at login. For a ready-made abstraction that also covers NIP-55 and local keys, use `applesauce-signers`, the NDK signers or the Rust `nostr-connect` crate; see [Libraries](Libraries).

## 🔑 Signers alive in 2026

🟢 active (commit or release in the last ~6 months) · 🟡 quiet (6–12 months) · 🔴 archived, dead or unmaintained · checked Oct 2026

Status comes from repo activity; store listings were not re-checked.

**Browser extensions (NIP-07)**

| Signer | Status | Notes |
|---|---|---|
| Alby · [repo](https://github.com/getAlby/lightning-browser-extension) | 🟢 v3.15.0 | Lightning wallet + Nostr signer |
| nos2x · [repo](https://github.com/fiatjaf/nos2x) | 🟡 Mar 2026 | The original; Chromium |
| nos2x-fox · [repo](https://github.com/diegogurpegui/nos2x-fox) | 🟢 v1.21.0 | Firefox port of nos2x |
| Soapbox Signer · [repo](https://gitlab.com/soapbox-pub/soapbox-signer) | 🟢 Aug 2026 | NIP-07 signer |
| Sidecar · [repo](https://github.com/dmnyc/sidecar) | 🟢 new | Keystore in the browser sidebar |
| Bunker46 extension · [repo](https://github.com/dsbaars/bunker46-extension) | 🟢 Jul 2026 | NIP-07 front end for a NIP-46 bunker |
| bark · [repo](https://github.com/forgesworn/bark) | 🟢 new | NIP-07 backed by NIP-46 |
| Nostrame · [repo](https://github.com/getnostrame/nostrame) | 🟢 Jun 2026 | Signer and account manager |
| Keys.Band · [repo](https://github.com/toastr-space/keys-band) | 🟡 Jan 2026 | Multi-key signer |
| Blockcore Wallet · [repo](https://github.com/block-core/blockcore-wallet) | 🟡 Feb 2026 | Multi-chain wallet with NIP-07 |

Not maintained (🔴, no commits since 2025): [AKA Profiles](https://github.com/neilck/aka-extension), [horse](https://github.com/lnbits/horse) (hardware signer over WebSerial), [Nostash](https://github.com/tyiu/nostash) (Safari).

**Remote and mobile signers (NIP-46, NIP-55)**

| Signer | Status | Notes |
|---|---|---|
| Amber · [repo](https://github.com/greenart7c3/Amber)<br><sub>Android · NIP-55, 46</sub> | 🟢 v6.6.9 | Signer app; also a NIP-46 bunker |
| Keep · [repo](https://github.com/privkeyio/keep-android)<br><sub>Android · NIP-55, 46</sub> | 🟢 new | FROST threshold keys |
| Clave · [repo](https://github.com/DocNR/clave)<br><sub>iOS · NIP-46</sub> | 🟢 new | NIP-46 signer app |
| Aegis · [repo](https://github.com/ZharlieW/Aegis)<br><sub>iOS and others · NIP-46</sub> | 🟢 May 2026 | Cross-platform bunker |
| nowser · [repo](https://github.com/haorendashu/nowser)<br><sub>iOS, Android · NIP-07, 46, 55</sub> | 🟡 Dec 2025 | Signer app |
| nak bunker · [repo](https://github.com/fiatjaf/nak)<br><sub>CLI · NIP-46</sub> | 🟢 | For development and testing ([nak](NAK)) |

## ⚠️ Don't send users to these

- **nsec.app** (use.nsec.app) still loads, but its default relay was unreachable in October 2026. Its source is in the nostrband GitHub organisation, and nostr.band (search, API and relay) was also unreachable in October 2026.
- **nsecBunker** (`nsecbunkerd`) is dead: its repo was wiped in June 2026.

## 🧪 Testing

- [Hello World](https://nostrapps.github.io/helloworld/hello.html): a one-button page that calls `window.nostr.getPublicKey()`. Works with any NIP-07 extension.
- [nak web](https://nak.nostr.com): sign events with your extension and inspect them.
- Local loop: `nak serve` + `nak bunker` + the NIP-46 snippets above.

---

**← [Libraries](Libraries)** &nbsp;·&nbsp; **Next: [NIP-98 HTTP auth →](NIP‐98)**
