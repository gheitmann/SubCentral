# SubCentral for MediaPortal 1.39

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
| Version | **1.2.10.999** (upstream xmp2 1.2.7.0, assembly 1.2.9.0) |
| Package | `dist/SubCentral-1.2.10.999-MP139.mpe1` - 68 payload files, 2.78 MB |
| Plugin | `%Plugins%\Windows\SubCentral.dll` (AnyCPU, ILMerge of SubCentral + NLog 3.1.0 with `/internalize`) |
| Dependencies | `SubtitleDownloader.dll` 3.1.4, `MediaInfo.Wrapper.dll` (added to `%Plugins%\Windows`) |
| Subtitle providers | 11 files in `%Plugins%\Windows\SubtitleDownloaders` (ItalianSubs, SeriesSub, SousTitresEu, Sratim, SubsCenterOrg, Subsfactory, Titlovi.com, TitulkyCom) |
| Skin files | Titan (9 files), Default and DefaultWide (16 files each), 10 languages, 2 thumbs |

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
- Titan 1920x1080 skin files added (`SubCentral.xml`, `SubCentral.Main.xml`,
  `SubCentral.Search.xml`, `SubCentral.ModifySearch.xml` plus media) for the
  default MediaPortal 1.39 skin. The package installs them to `%Skin%\Titan`;
  the stock DefaultWideHD skin files of MediaPortal 1.39 are used unchanged.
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

## Open items

- The search result view requires Moving Pictures or MP-TVSeries as data source;
  the manual search view requires a configured download folder. Both views are
  included in the Titan skin files and all controls required by the plug-in are
  resolved (`CheckAndTranslateSkin` passes), but they are not opened in the clean
  test clients.

Origin and licence: see `NOTICE.md`.
