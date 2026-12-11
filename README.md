# Phantom App

Minecraft Java & Bedrock launcher with modpack and content management.

## Windows downloads

- [Latest signed Windows installer](https://github.com/DEYLL2345/phantom-app/releases/latest)
- [All releases](https://github.com/DEYLL2345/phantom-app/releases)
- [Update manifest](https://raw.githubusercontent.com/DEYLL2345/phantom-app/main/updates/windows-x86_64.json)

Installers are checked against SHA-256 and signed with the Phantom App updater signing key. Each GitHub release includes a checksum file and the matching signed Windows updater manifest.

## Auto-updates

New launcher builds check GitHub for signed releases first. A GitHub release manifest and the legacy Netlify endpoint provide independent fallbacks. An app still installed from the Netlify-only channel must receive a one-time migration update before it can check GitHub automatically.

No paid hosting account is required to download GitHub Releases. GitHub service policies and platform limits still apply.
