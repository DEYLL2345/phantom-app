# Phantom App

Minecraft Java & Bedrock launcher with modpack and content management.

## Windows downloads

- [Verified working Windows installer (1.2.6)](https://github.com/DEYLL2345/phantom-app/releases/tag/v1.2.6)

**Release notice:** Version 1.2.7 has a confirmed Windows startup crash on the test PC and should not be installed until a corrected build is available. The primary update feed is held at 1.2.6.
- [All releases](https://github.com/DEYLL2345/phantom-app/releases)
- [Update manifest](https://raw.githubusercontent.com/DEYLL2345/phantom-app/main/updates/windows-x86_64.json)

Installers are checked against SHA-256 and signed with the Phantom App updater signing key. Each GitHub release includes a checksum file and the matching signed Windows updater manifest.

## Auto-updates

New launcher builds check GitHub for signed releases first. A GitHub release manifest and the legacy Netlify endpoint provide independent fallbacks. An app still installed from the Netlify-only channel must receive a one-time migration update before it can check GitHub automatically.

No paid hosting account is required to download GitHub Releases. GitHub service policies and platform limits still apply.
