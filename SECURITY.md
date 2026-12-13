# Security Policy (`samuraisatoshi/scoop-bucket`)

## Supported Scope

This repository distributes official Scoop manifests (`bucket/*.json`) for [`@samuraisatoshi`](https://github.com/samuraisatoshi) software releases.

## Supply-Chain Controls

1. Every change to `main` enters through a Pull Request verified by the `audit-manifests` status check.
2. Direct pushes, force-pushes and branch deletions on `main` fail for everyone; only the repository owner's admin role can bypass the code owner approval.
3. Every manifest pins `https://github.com/samuraisatoshi/...` release archives with `64`-character `sha256` digests.
4. Manifests contain no installer or install-hook scripts; the audit refuses them.

## Reporting a Vulnerability

Do not open a public GitHub issue for security defects.

1. Open the **Security** tab on GitHub and click **Report a vulnerability**.
2. Provide the affected manifest file, expected SHA-256 digest and reproduction steps.
