# NosGraph: User Recommendation on Nostr Network

## Introduction

NosGraph is a recommendation service for the Nostr network. It allows users to get personalized recommendations based on who they follow. This wiki page guides you through the process of using the NosGraph service to get user recommendations.

## Prerequisites

To perform these operations, you will need:

- [cURL](https://curl.se/): A command-line tool used for transferring data specified with URL syntax.

## Steps to Get Recommendations

Follow these steps to get recommendations for a user:

### 1. Fetching Followers

First, you need to fetch the followers of the user. This can be done by making a `GET` request to `https://nostr.social/.well-known/nostr/pubkey/<pubkey>/index.json`.

Use the following cURL command to fetch the followers:

```bash
curl https://nostr.social/.well-known/nostr/pubkey/de7ecd1e2976a6adb2ffa5f4db81a7d812c8bb6698aa00dcf1e76adb55efd645/index.json
```

This will return a JSON object with the user's details, including their followers. The followers can be found in the `mainEntity.follows` field. Each follower is represented as `nostr:pubkey:<pubkey>`.

Example response:

```json
curl -X POST https://api.semisol.dev/nosgraph/v1/recommend -H "Content-Type: application/json" -d '{
  "pubkey": "de7ecd1e2976a6adb2ffa5f4db81a7d812c8bb6698aa00dcf1e76adb55efd645",
  "following": ["f728d9e6e7048358e70930f5ca64b097770d989ccd86854fe618eda9c8a38106","1907c92a96deaca8830b533fe0974e08ffa8e69ce51d8d53268ff9cd2b6c27af","c4eabae1be3cf657bc1855ee05e69de9f059cb7a059227168b80b89761cbc4e0"],
  "exclude": []
}'
```

### 2. Getting Recommendations

After fetching the followers, you can now get recommendations. To do this, make a `POST` request to `https://api.semisol.dev/nosgraph/v1/recommend` with a JSON body containing:

- `pubkey`: The public key of the user.
- `following`: The list of public keys that the user is following. Each public key should be in the format `pubkey:<pubkey>` (extracted from `nostr:pubkey:<pubkey>`).
- `exclude`: An optional list of public keys to exclude from the recommendations.

Use the following cURL command to get recommendations:

```bash
curl -X POST https://api.semisol.dev/nosgraph/v1/recommend \
-H "Content-Type: application/json" \
-d '{
  "pubkey": "de7ecd1e2976a6adb2ffa5f4db81a7d812c8bb6698aa00dcf1e76adb55efd645",
  "following": ["pubkey1", "pubkey2", "pubkey3"],
  "exclude": []
}'
```

This will return a JSON object containing the license, quality of the recommendations, and an array of recommended public keys with their relevance scores.

Example response:

```json
{
  "license": "CC BY-SA 4.0",
  "quality": 85,
  "recommendations": [
    ["pubkey6", 0.95],
    ["pubkey7", 0.90],
    ["pubkey8", 0.85]
  ]
}
```

The `recommendations` field contains an array of pairs, where each pair is a public key and a relevance score. The relevance score can be used to sort the recommendations.

## Live Example

Here's an example using `curl` and `jq` (a command-line JSON processor) that chains these two requests together. This assumes that you are on a Unix-like system such as Linux or macOS:

```bash
# Fetch followers
followers=$(curl -s https://nostr.social/.well-known/nostr/pubkey/de7ecd1e2976a6adb2ffa5f4db81a7d812c8bb6698aa00dcf1e76adb55efd645/index.json | jq -r '.mainEntity.following[] | sub("nostr:pubkey:"; "")' | tr '\n' ',' | sed 's/,$//')

# Get recommendations
curl -X POST https://api.semisol.dev/nosgraph/v1/recommend \
-H "Content-Type: application/json" \
-d '{
  "pubkey": "de7ecd1e2976a6adb2ffa5f4db81a7d812c8bb6698aa00dcf1e76adb55efd645",
  "following": ["'"$followers"'"],
  "exclude": []
}'
```

The first command fetches the followers of the given user, extracts the public keys with `jq`, removes the `nostr:pubkey:` prefix, and turns the list of public keys into a comma-separated string.

The second command sends a POST request to the recommendation API with the public key of the user and the list of followers.

Please replace the public key with the actual public key you want to use.

**Note:** This script assumes that `jq` is installed on your system. If you don't have `jq` installed, you can install it using your package manager (`apt-get install jq`, `brew install jq`, etc.).

## Conclusion

That's it! Now you know how to fetch a user's followers and get recommendations for that user using NosGraph. Happy networking on the Nostr network!