# `samuraisatoshi/scoop-bucket`

Official [Scoop](https://scoop.sh) bucket for [`@samuraisatoshi`](https://github.com/samuraisatoshi) command-line tools on Windows.

## 1. Add the bucket once

```powershell
scoop bucket add samuraisatoshi https://github.com/samuraisatoshi/scoop-bucket
```

## 2. Available packages

| Manifest | Description | Install command |
| :--- | :--- | :--- |
| `acvc` | Records hypotheses, trials and the frontier of an agent's work outside Git. | `scoop install samuraisatoshi/acvc` |

Update with `scoop update acvc`.

## 3. Repository governance

1. Protected `main` blocks direct pushes, force-pushes and deletions.
2. A workflow pulls the newest **stable** release of each tool and opens a pull request checked by `audit-manifests`; release candidates never reach the bucket.
3. The bucket holds no secret and no token. The owner approves each manifest pull request.
4. Report supply-chain or checksum defects privately via [`SECURITY.md`](SECURITY.md).
