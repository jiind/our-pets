# Security policy

The current beta is maintained against the latest main and release. Long-term security support for older versions is not provided.

## GLib iterator security fix

The Linux GTK 3 stack uses the crates.io release of `glib 0.22`, which includes the upstream fix for [GHSA-wrw7-89jp-8q8g / RUSTSEC-2024-0429](https://rustsec.org/advisories/RUSTSEC-2024-0429.html). The fix first shipped in `glib 0.20.0`.

CI verifies that the lockfile resolves a single patched crates.io release and runs the iterator regression tests against native GLib in an optimized Linux build.

## Private reporting

Report authentication bypasses, unauthorized message access, file-processing vulnerabilities, or exposed credentials through [GitHub private vulnerability reporting](https://github.com/jiind/our-pets/security/advisories/new). Do not publish exploit details or real tokens in ordinary issues. If private reporting is unavailable, ask publicly only for a private contact method, without disclosing details.

Include affected version, OS, minimal reproduction, expected impact, and evidence with secrets removed. Do not attack production servers or collect other people's data. Reproduction, impact assessment, fixes, and disclosure timing are coordinated with the reporter. No fixed response deadline or support commitment for old versions is implied.

## Operational boundaries

Private IPs alone do not establish access control. Configure allowed CIDRs, registration codes, TLS, and OS profile permissions as described in [deployment](docs/operations.md). Personal Slack tokens stay in the OS credential store and are not sent to the LAN server. LAN-session WebView storage and personal-source secure storage are separate boundaries.

Do not commit real environment files, keys, databases, messages, or personal-source stores, or attach them as CI artifacts. Dependency updates require review and CI; they are not automatically merged.
