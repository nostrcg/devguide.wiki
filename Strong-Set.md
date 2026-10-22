![The Nostr Strong Set, 2023](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Strong-Set.svg)

> [!NOTE]
> Background reading: a May 2023 experiment, kept as a record. You don't need it to build a client; for current trust scores see [Social graph](Social-Graph#-web-of-trust).

The Strong Set was a published list of about 90,000 Nostr public keys that were well connected in the follow graph. It was a simple, shareable answer to "which keys are probably real people?". The list was stored on IPFS and its content ID was timestamped on a blockchain, so anyone can check it has not changed.

## 💡 The idea

- **Start from the graph.** Walk follow lists (kind 3) out from well-known keys. Keep keys that are reachable and followed, and drop isolated ones.
- **Publish the set, not a service.** A flat file of hex pubkeys that any client or relay can load as an allow-list or a spam filter.
- **Make it tamper-evident.** Content-address the file (IPFS CID) and put the CID in a blockchain transaction, so the file can't be quietly edited later.

## 📚 What is still retrievable

Checked Oct 2026.

| Item | Where | Result |
|---|---|---|
| Key list | [Pinata gateway](https://gateway.pinata.cloud/ipfs/QmckFGHCFkptnKFDwCVooJ2HSyVmJgJHgoHUN5diAGSdVT) | Works: 5.85 MB, 90,004 lines |
| Key list | ipfs.io, dweb.link | HTTP 429 (moving to a service-worker-only gateway) |
| Key list | cloudflare-ipfs.com (the original link) | Gateway shut down |
| Timestamp | [Vertcoin tx `f5c26826…99476`](https://chainz.cryptoid.info/vtc/tx.dws?5456661.htm) | Block 1,979,436, 13 May 2023, 19:04 UTC |

The CID:

```text
QmckFGHCFkptnKFDwCVooJ2HSyVmJgJHgoHUN5diAGSdVT
```

Fetch the list (tested):

```bash
CID=QmckFGHCFkptnKFDwCVooJ2HSyVmJgJHgoHUN5diAGSdVT
curl -s -o strong-set.txt https://gateway.pinata.cloud/ipfs/$CID

# 90004
wc -l strong-set.txt

# one 64-char hex pubkey per line
head -3 strong-set.txt
```

> [!NOTE]
> 22 lines are not lowercase 64-character hex. They are uppercase, the wrong length, or 66-character compressed keys. The first line is the all-zero key. Validate each line before you use it.

<details><summary><b>Check the blockchain timestamp yourself</b></summary>

<br>

The transaction's `OP_RETURN` output holds the CID as ASCII. Tested:

```bash
TX=f5c26826467806893375bfd3218f9a822a722aa87c3a52806bd5fd58c9b99476
API='https://chainz.cryptoid.info/vtc/api.dws?q=txinfo'

curl -s "$API&t=$TX" \
  | jq -r '.outputs[] | select(.addr=="op_return") | .script' \
  | cut -c5- | xxd -r -p; echo
# QmckFGHCFkptnKFDwCVooJ2HSyVmJgJHgoHUN5diAGSdVT
```

`cut -c5-` strips the `6a2e` prefix: `OP_RETURN`, then "push 46 bytes".

</details>

## 🧱 What to use today

A static set ages fast: keys get abandoned, and spammers learn to get followed. The same need is now met by scores that are recomputed continuously, through NIP-85 Trusted Assertions, web-of-trust relays and PageRank services. All three are covered on [Social graph](Social-Graph#-web-of-trust).

---

**← [Algorithms](Algorithms)** &nbsp;·&nbsp; **Next: [nosgraph →](nosgraph)**
