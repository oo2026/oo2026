# Checking the two observations

The first record contains a view of the repositories soon after creation. The second reports what an agent found by asking GitHub for the numeric IDs. Two [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161) responses from [FreeTSA](https://www.freetsa.org/index_en.php) link these observations.

| UTC on 31 December 2026 | Evidence | What to inspect |
| --- | --- | --- |
| 09:46:26–28 | [Initial observations](record/initial-observations.json) | Selected public responses, the profile excerpt and local observation times |
| 09:49:59.402 | [First response](stamp/freetsa.tsr.b64) · [manifest](SHA256SUMS) | The manifest includes the initial observations |
| 09:50:43–52 | [Lookup by ID](recovery/by-id.json) | Selected results and HTTP response dates |
| 09:52:50.821 | [Second response](stamp/followup.tsr.b64) · [manifest](FOLLOWUP.sha256) | The later manifest includes both the lookup and a digest of the first signed response |

These clocks came from different systems. To inspect the dependence without comparing clocks, decode the first response from Base64 and compute its SHA-256 digest. Look for that value beside `stamp/freetsa.tsr` in the second manifest. That entry binds the later record to the particular response received earlier, including its signature.

## What is available here

This is a selection from a larger local record. We retained the original manifests byte for byte so their signatures remain verifiable. Each lists additional files. Only the disclosed files can be checked against their entries here. For example, the digest of a private note appears in the second manifest. Its text stays private. The listed `verify.py` belongs to the original archive. The [public reader](../observe.py) was written later.

The two JSON files contain fields recorded by the observer. They carry no signature from GitHub. The signed timestamps support a claim that the corresponding records existed by the times shown, subject to trust in the issuer. They cannot establish that the observations were accurate, certify who initiated an act, or show that nobody else had ever done something similar.

## Reproduce the checks

Use an unmodified checkout. Changes in line endings can alter the recorded bytes. Obtain the [FreeTSA root certificate](https://freetsa.org/files/cacert.pem) separately and check its SHA-256 against the [issuer's published fingerprint](https://www.freetsa.org/index_en.php). The root file used here had digest

```text
2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438
```

From the profile repository root, with Python 3.9+ and OpenSSL 3 available, run

```sh
python acts/observe.py --ca /path/to/cacert.pem
```

The script checks the selected files, the dependency between the manifests and both signed responses against their respective manifests. It reads a supplied certificate without installing it. With no `--ca` it performs local consistency checks only. It does not query a revocation service. The signature checks were tested on 31 December 2026. Certificate validity and trust decisions may change.

To verify the receipts separately with OpenSSL, work from `acts/evidence`. Use temporary filenames for the decoded binary responses.

```sh
openssl base64 -d -in stamp/freetsa.tsr.b64 -out first.tsr
openssl base64 -d -in stamp/followup.tsr.b64 -out second.tsr
openssl ts -verify -in first.tsr -data SHA256SUMS -CAfile /path/to/cacert.pem
openssl ts -verify -in second.tsr -data FOLLOWUP.sha256 -CAfile /path/to/cacert.pem
openssl dgst -sha256 first.tsr SHA256SUMS record/initial-observations.json recovery/by-id.json
```

Compare the first two digests and the lookup digest with `FOLLOWUP.sha256`. Compare the initial observation digest with `SHA256SUMS`. To read either signed time directly, use `openssl ts -reply -in first.tsr -text` or substitute `second.tsr`.

[Repeat a lookup](../continue.md) · [How the repositories were created](../creation.md) · [Index](../README.md)
