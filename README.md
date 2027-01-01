# SubCentral for MediaPortal 1.39

## Original project

- Original repository: https://github.com/Mediaportal-Plugin-Team/subcentral
- Original author(s): SilentException, seco
- Licence: See the upstream repository (no separate licence file in the tree; plugin headers refer to the MediaPortal licence).
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

SubCentral is a standalone subtitles plug-in for MediaPortal: it searches and
downloads subtitles for movies and TV shows managed by popular plug-ins
(Moving Pictures, MP-TVSeries, My Films, ...) and provides a search dialog with
multiple subtitle providers.

This repository is an **unofficial port for MediaPortal 1.39 (x86 + x64)** of the
SubCentral plug-in 1.2.7 (SilentException, seco;
`github.com/Mediaportal-Plugin-Team/subcentral`). The upstream readme is
`README-upstream.md`.

## Version and package

| Item | Value |
|---|---|
| Version | **1.2.12.1** (upstream xmp2 1.2.7.0, assembly 1.2.9.0) |
| Package | `dist/SubCentral-1.2.12.1-MP139.mpe1` - 27 payload files, 0.78 MB, no `%Skin%` entries; installs `SratimUtils.dll` to `%Plugins%\Windows` so the Sratim provider assembly resolves |
| Plugin | `%Plugins%\Windows\SubCentral.dll` (AnyCPU, ILMerge of SubCentral + NLog 3.1.0 with `/internalize`) |
| Dependencies | `SubtitleDownloader.dll` 3.1.4, `MediaInfo.Wrapper.dll` (added to `%Plugins%\Windows`) |
| Subtitle providers | 11 files in `%Plugins%\Windows\SubtitleDownloaders` (ItalianSubs, SeriesSub, SousTitresEu, Sratim, SubsCenterOrg, Subsfactory, Titlovi.com, TitulkyCom) |
| Skin files | None: the maintained MediaPortal 1.39 skins own the SubCentral layouts; 10 languages, 2 thumbs ship with the package |

## What the port changes

- Built against the MediaPortal 1.39 assemblies (`External/MediaPortal 1.39`),
  .NET Framework 4.7.2, AnyCPU, `CompatibleVersion("1.39.0.0", "1.6.100.0")`.
- `SubCentral.csproj`: `SubtitleDownloader` reference 3.1.3.0 -> 3.1.4.0 (3.1.3 is
  no longer downloadable; 3.1.4 is the version shipped with OnlineVideos);
  minimal `app.config` added (was referenced by the project but missing in the repo).
- ILMerge with `/internalize` (`NLog 3.1.0` merged into `SubCentral.dll`).
  Without it MediaPortal 1.39 resolves the core's own `NLog.dll` 1.0.0.505 and the
  plugin fails with `NLog.Layouts.Layout ... konnte nicht geladen werden`.
  The merged output must be named `SubCentral.dll`: ILMerge derives the assembly
  name from the output file name, so a different file name produced an assembly
  named `SubCentral_merged` that other plug-ins (MP-TVSeries) could not bind to.
  `tools/merge.py` runs the merge and writes `build/SubCentral.dll` and
  `SubCentral/bin/Release/SubCentral.dll`.
- The package no longer ships `NLog.dll` 3.1.0 into `%Base%`. MediaPortal 1.39
  already provides NLog 1.0.0.505 there, which the TitulkyCom provider is
  compiled against; the merged plugin needs no external NLog.
- `SubtitleDownloader.dll` and `MediaInfo.Wrapper.dll` added to the package (the
  upstream xmp2 did not list them).
- Titan 1920x1080 skin files (`SubCentral.xml`, `SubCentral.Main.xml`,
  `SubCentral.Search.xml`, `SubCentral.ModifySearch.xml` plus media) were
  previously installed to `%Skin%\Titan`.
- 1.2.12.0 removes every `%Skin%` entry (222 of 248 entries): the package
  ships only the plugin payload (DLLs, subtitle providers, 10 languages,
  2 thumbs). The maintained MediaPortal 1.39 skins carry the SubCentral
  layouts; Maya 1.0.2.1 adds the absolute numbering checkmark (control 226)
  that SubCentral 1.2.x expects.
- Package from `Release/SubCentral.xmp2` via `tools/xmp2_to_template.py`,
  `MpeIndex`, `tools/package.py`; MediaPortal dependency widened to
  1.4.0.0 - 1.999 (warning only); `Force to uninstall on update` = no.

## Verification

| Check | Result |
|---|---|
| Build against 1.39 | Release build, 0 errors (MSBuild, Build Tools 18, net472 reference assemblies) |
| Assembly identity | `SubCentral, Version=1.2.9.0`, `CompatibleVersion 1.39.0.0 / 1.6.100.0`, target framework 4.7.2, no NLog reference |
| Clean 1.39 preflight (x64/x86) | missing optional plugin assemblies MyFilms, MP-TVSeries, MovingPictures, Cornerstone (expected without those plug-ins) |
| Preflight with dependency set | PASS (MovingPictures 1.9.0.1, Cornerstone, MP-TVSeries 4.5.1.999, MyFilms) |
| MP-TVSeries preflight with dependency set | PASS - SubCentral 1.2.2.312 -> 1.2.9.0 resolved by simple name |
| Clean client x64 / x86 | `PluginManager: '...\SubCentral.dll' file version: 1.2.9`, `Window: SubCentral.GUI.SubCentralGUI init` |
| GUI window on Titan | renders in both clients (1952x1148 screenshots: Titan header `SubCentral - About`, clock/date, about text, page 1/2); x64 log errors 0, x86 baseline errors only |
| Cleaned package 1.2.12.0 | MPE1 preflight PASS (26 package files, x64); install into the portable x64/x86 clients writes only the plugin payload, 0 file changes; window 84623 opens on Maya x64/x86 and Titan x64, 0 missing controls, 0 skin errors |

## Open items

- The search result view requires Moving Pictures or MP-TVSeries as data source;
  the manual search view requires a configured download folder. Both views are
  laid out by the skin layouts and all controls required by the plug-in are
  resolved (`CheckAndTranslateSkin` passes), but they are not opened in the clean
  test clients.

Origin and licence: see `NOTICE.md`.

<!-- final-verification-screenshots -->
## Screenshots

Curated fullscreen screenshots from the MediaPortal 1.39 end-to-end verification (SubCentral, x64, 1920x1080, seeded test data):

| Skin | View | Screenshot |
| --- | --- | --- |
| Apollo | Interaction state | ![SubCentral - Apollo - Interaction state](docs/screenshots/x64-Apollo-interact-02.png) |
| Apollo | Main window | ![SubCentral - Apollo - Main window](docs/screenshots/x64-Apollo-main-01.png) |
| Ares | Interaction state | ![SubCentral - Ares - Interaction state](docs/screenshots/x64-Ares-interact-02.png) |
| Ares | Main window | ![SubCentral - Ares - Main window](docs/screenshots/x64-Ares-main-01.png) |
