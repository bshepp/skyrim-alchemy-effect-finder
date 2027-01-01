# v1.2.1 release material - DRAFT, nothing here is live

Prepared 2027-01-01. The zip is `dist/Alembic-1.2.1.zip` (15,989,308 bytes),
built from a clean clone.

## Order

1. Push `main`, then cut the GitHub release. It is the canonical download, and
   the Nexus text links to it.
2. Upload the same zip to Nexus and send the review request.
3. Update the Nexus description from `docs/nexus-mod-page.md` (new checksum
   and release link).

Every Nexus upload is quarantined until reviewed. Uploading 1.1.0 also took the
approved 1.0.1 off the file list, so the page may have no download until 1.2.1
clears. 1.2.0 took three days.

## What was checked

- 129 tests pass on Windows and Linux, Python 3.12 and 3.14 (CI), and again on
  the clean clone with the version bump.
- The exe from the zip and the 1.2.0 exe gave the same answers on 132 of 620
  real saves. Discovery Plan and Best Potions were left out of the comparison
  for six saves with large inventories, to save time.
- Packs on the test saves match the 1.2.0 record: apothecary + the-cause with
  183 carried, bruma + the-cause with 307.
- 80 overlapping edits all succeeded, and an edit was still there after a
  restart. A request with a foreign Host header was refused.
- Sampled while loading saves, the app's only connections were to 127.0.0.1.
- Save files checked before and after loading were unchanged (18 files).
- Defender: no threats in the folder or the zip, signature 1.469.58.0.
- Not checked: the page by eye in a browser. No web file changed since 1.2.0.

## GitHub Release body - v1.2.1 (title: "Alembic 1.2.1 - Fixes")

```
Fixes only. Mod support and results are the same as 1.2.0.

## Fixed

- **Manual edits are saved more safely.** A crash or power cut while the app was saving could lose every count and effect you had entered by hand. The old file now stays in place until the new one is complete.
- **Quick edits no longer fail.** On Windows, two edits saved at the same moment could make one of them fail with a permission error.
- **Websites can't reach the app.** While the app was running, a malicious website could in principle have used a trick called DNS rebinding to read your save names and inventory, or change your manual edits. The app now answers only to your own computer's address. I know of no case of this happening.
- **For people running from source:** a plain `pip install .` left out the ingredient data and the web page, so the app crashed on start. It works now.

## Good to know

- The app still makes no internet connections and has no telemetry. The folder now contains a library called `opentelemetry-api` because FastAPI, the web framework the app uses, started requiring it. Nothing in the app sets it up to collect or send anything.
- The tests now run on Windows and Linux for every change.

## Checks on this build

The exe from this zip loaded 132 real saves side by side with 1.2.0, including the Bruma and Apothecary test saves, with the same results and no read errors. Windows Defender found no threats (signature 1.469.58.0, 2027-01-01).

Folder build (PyInstaller --onedir), same as every release since 1.0.1.
SHA-256 (Alembic-1.2.1.zip): 7b785a863f31f85fd555c2eee17d10b9ec48db0017b615eb2a17c97815346446
```

## File upload form - v1.2.1

File name: Alembic 1.2.1. File version: 1.2.1. Description field (255 max):

```
Fixes only: manual edits are saved more safely, and the app now refuses requests from websites. Same mod support as 1.2.0 (CACO, Bruma, Apothecary, The Cause). Unzip anywhere, run SkyrimAlchemyEffectFinder.exe. Read-only, no plugins.
```

## Changelog block

```
- Fixed: a crash while saving could lose all manual edits. The old file now stays until the new one is complete.
- Fixed: two edits saved at the same moment could make one fail on Windows.
- Fixed: the app now refuses requests that come through a website (DNS rebinding).
- No change to mod support or results.
```

## Review request - fresh ticket to support@nexusmods.com

```
Subject: Alembic (Skyrim SE mod 189861) - review request for file 1.2.1

Mod page: https://www.nexusmods.com/skyrimspecialedition/mods/189861

Requesting manual review of the newly uploaded file, Alembic 1.2.1. It is a small fixes-only update to 1.2.0, which was approved in September.

What it is: a standalone open-source utility, not a plugin. It reads Skyrim save files and shows alchemy effects; it does not add anything to the game, touch game files, or need SKSE.

Why it trips scanners: it is a Python app frozen with PyInstaller, shipped as a folder build (--onedir) rather than a single self-extracting exe. Windows Defender scans 1.2.1 clean (signature 1.469.58.0).

Source (MIT): https://github.com/bshepp/skyrim-alchemy-effect-finder
Build: powershell -File scripts\build-exe.ps1 (the script is in the repo)
SHA-256 of the uploaded Alembic-1.2.1.zip: 7b785a863f31f85fd555c2eee17d10b9ec48db0017b615eb2a17c97815346446
Identical zip on the GitHub release: https://github.com/bshepp/skyrim-alchemy-effect-finder/releases/tag/v1.2.1

Happy to provide anything else needed.

Thanks,
Brian
```
