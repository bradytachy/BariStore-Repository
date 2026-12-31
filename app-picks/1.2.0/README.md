# BR4DY App Picks 1.2.0

[Download the signed package](https://modules.bradytachy.com/releases/1.2.0/BR4DY-App-Picks.bsm) · [136 app listings and upstream links](https://github.com/bradytachy/BariStore-Repository/blob/v1.2.0/APPS.md) · [Installation guide](../../README.md#add-it-to-baristore)

## Reproduce the package

[The manifest](module.json) is the entire declarative module. No compilation, external data fetch or executable module code is needed. [The public signature record](signature.json) contains the Ed25519 public key and the original signature. Reuse that record with the unchanged manifest to reproduce this release. The script never signs new content.

From this directory, use Python 3.9+ with the standard library. These examples use a fresh output filename. Keep the JSON files byte-for-byte intact.

```sh
python3 -I -B rebuild.py --output rebuilt.bsm
```

To compare against the versioned download, save it as `BR4DY-App-Picks.bsm` in this directory and run the following. For an independent Ed25519 check, append `--verify-signature` in a Python environment with `cryptography` installed. On Windows, use `py -3` in place of `python3`.

```sh
python3 -I -B rebuild.py --compare BR4DY-App-Picks.bsm
```

| Item | SHA-256 |
| --- | --- |
| Manifest | `6b2cc9ec2b86db563fc149ee10f35016325f1b2ab8b3b2a4cd6d2e337ead6229` |
| Signed package | `d818a31a0f26291384fec900ba229b857460a0ed67670d6f30e8b4ff3d5b0002` |
| Ed25519 public key fingerprint | `3fdc47ff1ba881574c0d762ce998ff8bfc0f6d80a2458e2fff108e1c5b2db82f` |

Check the fingerprint through a trusted independent channel. [Publisher record](https://modules.bradytachy.com/publisher.json) · [Original release](https://github.com/bradytachy/BariStore-Repository/releases/tag/v1.2.0)

## Review notes

Use BariStore 1.6.8 or later for this collection. Earlier versions limit each module to 24 apps. The manifest has no explicit minimum version. Each app has separate device and iOS requirements.

- `picks` opens Featured, `mypicks` opens the My Apps folder and `guide` opens News.
- The module has no executable program, account login, telemetry or custom signing steps. BariStore handles downloads, previews and installs. A network request exposes normal connection metadata to the receiving host.
- The [update URL](https://modules.bradytachy.com/latest/BR4DY-App-Picks.bsm), icons and news links use `modules.bradytachy.com`. The versioned download above stays fixed. The update URL can advance to later versions.
- The 136 IPA links use `github.com` (133), `buildbot.libretro.com`, `cdn.altstore.io` and `downloads.scummvm.org` (one each). Providers may redirect to other download hosts. No IPA is included.
- BR4DY News, Media Shelf and Offline Reading each repeat two App Picks listings. Other sources may also list the same bundle IDs. Review existing installations before switching builds.

## License

The [MIT license](LICENSE) applies only to the original BR4DY App Picks module work in this directory, including the rebuild script. App binaries, third-party content, names, logos and icons remain subject to their respective owners’ rights and licenses. Inclusion does not imply endorsement or grant redistribution rights.
