# stellar-rare-shapes

Rare but valid Stellar ledger data, replayed through the SDKs that have to decode it.

This is a first slice. It holds 12 real transactions that Stellar testnet accepted, and a script that runs them through three releases of the JavaScript SDK.

| `@stellar/stellar-sdk` | 12 testnet transactions ([#1766](https://github.com/stellar/js-stellar-sdk/pull/1766)) | Map with colliding keys ([#1789](https://github.com/stellar/js-stellar-sdk/issues/1789)) |
|---|---|---|
| 17.2.0 | rejects 12 of 12 | silently keeps 1 of 2 entries |
| 17.2.1 | passes 12 of 12 | silently keeps 1 of 2 entries |
| 17.5.0 | passes 12 of 12 | raises an error |

Both bugs were found by others and are already fixed. This repo reproduces them in a repeatable test.

## Run it

```sh
sh run.sh
```

Needs Node and npm. Takes about 30 seconds, with no keys and no account. It exits 0 only if the output matches `expected-output.txt`.

A transaction passes when the SDK decodes it, computes the same pool ID as the network, and re-encodes it to the same bytes.

## Files

- `corpus/testnet-pool-trustlines.json`: the 12 transactions, each with its raw XDR, hash, ledger, protocol version and expected values
- `corpus/sample-entries.json`: three sample entries, two captured from testnet and one synthetic (built from the #1789 report)
- `manifest.schema.json`: draft schema for a corpus entry
- `replay.cjs`: replays the 12 transactions through one installed SDK
- `sightings.cjs`: small constructed cases for #1766, #1785 and #1789
- `tools/`: how the transactions were found and captured from Horizon testnet

## Not built yet

The indexer replay harness, the Go and Rust runners, the linter and the indexer-hardening guide. Only the JavaScript SDK has been tested. The CAP numbers on the entries are a first assignment and still need checking against the CAP texts.

MIT license.
