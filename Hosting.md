![Where to run your relay](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Hosting.svg)

Places to rent a server, for anyone about to run a public relay or Blossom server. A small personal relay runs on a 1–2 GB VPS. A busy public relay needs more RAM, fast disk and, above all, cheap bandwidth. Links checked Oct 2026. This is a list, not an endorsement.

## ⚠️ Bandwidth matters more than CPU

A public relay sends far more data than it receives: every event goes out to every subscriber that matches it. A Blossom server serves images and video. Egress is usually the largest bill.

- Look at the **included traffic** and the **price per extra TB**, not only the monthly price.
- Big clouds (AWS, GCP, Azure) charge per GB out. Budget VPS hosts usually include terabytes.
- Compare providers on [getdeploying.com's egress table](https://getdeploying.com/reference/data-egress) (updated Oct 2026).
- Put a CDN or cache in front of Blossom media if you can. Blobs are addressed by hash, so they never change and cache well.

## 🖥️ Budget VPS and dedicated servers

| Provider | Notes |
|---|---|
| [Hetzner](https://www.hetzner.com/cloud/) | Cloud VPS in Germany, Finland, the US and Singapore. Generous included traffic. |
| [Contabo](https://contabo.com/en/vps/) | Large disks and RAM for the price. |
| [netcup](https://www.netcup.com/en/server/vps) | German VPS and root servers. |
| [OVHcloud](https://www.ovhcloud.com/) | VPS and dedicated servers, unmetered traffic on many plans. |
| [Kimsufi](https://www.kimsufi.com/en/) | Cheap dedicated servers from OVHcloud. |

## Mainstream clouds

| Provider | Notes |
|---|---|
| [DigitalOcean](https://www.digitalocean.com/) | Droplets with pooled bandwidth. |
| [Vultr](https://www.vultr.com/) | Many regions, hourly billing. |
| [Akamai Cloud (Linode)](https://www.linode.com/) | Linode is now part of Akamai. |
| [Hostinger](https://www.hostinger.com/vps-hosting) | Budget VPS from a web host. |
| [Scaleway](https://www.scaleway.com/en/) | French cloud. |
| [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/) | Always Free Arm (Ampere) instances, enough for a small relay. |

## Pay with bitcoin

- [bitcoin-vps.com](https://bitcoin-vps.com/): a directory of VPS hosts that accept bitcoin and Lightning.
- [Njalla](https://njal.la/): privacy-focused VPS and domains, takes bitcoin and Monero.

## 📚 Compare and find more

- [Server Hunter](https://www.serverhunter.com/): search and filter offers across providers.
- [getdeploying.com egress costs](https://getdeploying.com/reference/data-egress): bandwidth prices side by side.
- [free-for.dev](https://free-for.dev/#/): free tiers for developers.

> [!TIP]
> Don't want to run a server? Hosted relays are sold by services such as [relay.tools](https://relay.tools/) (see [Relay explorers](Relay-Explorers)). Want a relay at home? Run [Citrine](Tutorials#citrine-android) on Android, or HAVEN on a home server behind a tunnel.

---

**← [Reverse proxy](Reverse-Proxy)** &nbsp;·&nbsp; **Next: [Relay explorers →](Relay-Explorers)**
