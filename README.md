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
| Version | **1.2.7.999** (upstream xmp2 1.2.7.0) |
| Package | `dist/SubCentral-1.2.7.999-MP139.mpe1` - 60 payload files, 2.05 MB |
| Plugin | `%Plugins%\Windows\SubCentral.dll` (AnyCPU, ILMerge of SubCentral + NLog 3.1.0 with `/internalize`) |
| Dependencies | `SubtitleDownloader.dll` 3.1.4, `MediaInfo.Wrapper.dll` (added to `%Plugins%\Windows`), `NLog.dll` 3.1.0 (`%Base%`) |
| Subtitle providers | 11 files in `%Base%\SubtitleDownloaders` (ItalianSubs, SeriesSub, SousTitresEu, Sratim, SubsCenterOrg, Subsfactory, Titlovi.com, TitulkyCom) |
| Skin files | Default and DefaultWide (16 files each), 10 languages, 2 thumbs |

## What the port changes

- Built against the MediaPortal 1.39 assemblies, .NET Framework 4.7.2, AnyCPU.
- `SubCentral.csproj`: `SubtitleDownloader` reference 3.1.3.0 -> 3.1.4.0 (3.1.3 is
  no longer downloadable; 3.1.4 is the version shipped with OnlineVideos);
  minimal `app.config` added (was referenced by the project but missing in the repo).
- ILMerge with `/internalize` (`NLog 3.1.0` merged into `SubCentral.dll`).
  Without it MediaPortal 1.39 resolves the core's own `NLog.dll` 1.0.0.505 and the
  plugin fails with `NLog.Layouts.Layout ... konnte nicht geladen werden`.
- `SubtitleDownloader.dll` and `MediaInfo.Wrapper.dll` added to the package (the
  upstream xmp2 did not list them).
- Package from `Release/SubCentral.xmp2` via `tools/xmp2_to_template.py`,
  `MpeIndex`, `tools/package.py`; MediaPortal dependency widened to
  1.4.0.0 - 1.999 (warning only).

## Verification

| Check | Result |
|---|---|
| Build x64 / x86 against 1.39 | Release build, 0 errors (MSBuild, Build Tools 18) |
| Client x64 before merging NLog | `Error initializing window:SubCentral.GUI.SubCentralGUI Der Typ "NLog.Layouts.Layout" ... konnte nicht geladen werden` |
| Client x64 after fix | `PluginManager: '...\SubCentral.dll' file version: 1.2.7`, `End loading`, `SubCentral.log`: `SubCentral (1.2.7.0)`, `Plugin launched`, `Initializing GUI` |
| Client x86 | same, End loading 453 ms, `SubCentral.log`: `SubCentral (1.2.7.0)`, `Plugin launched` |
| Package install (mpei_install x64) | 114 files written, 5 skipped; plugin loads from the package |

Origin and licence: see `NOTICE.md`.
