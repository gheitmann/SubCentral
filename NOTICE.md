# NOTICE

SubCentral for MediaPortal 1.39 is an unofficial community port of the SubCentral
plugin.

## Original project

- Name: SubCentral
- Source: https://github.com/Mediaportal-Plugin-Team/subcentral (fork of
  https://bitbucket.org/sekotin/subcentral)
- Version: 1.2.7.0 (upstream xmp2)
- Authors: SilentException, seco
- Licence: see the upstream repository (no separate licence file in the tree;
  plugin headers refer to the MediaPortal licence).

## Changes made for this port

1. Projects compiled against the MediaPortal 1.39 assemblies
   (`External/MediaPortal 1.39`), .NET Framework 4.7.2, AnyCPU.
2. `SubCentral.csproj`: reference to `SubtitleDownloader` raised from 3.1.3.0 to
   3.1.4.0 (the 3.1.3 package is no longer available; 3.1.4 is the version shipped
   with OnlineVideos). `app.config` (missing in the repository although referenced
   by the project) added as a minimal runtime configuration.
3. `CompatibleVersion("1.39.0.0", "1.6.100.0")` (was `1.6.100.0` for both).
4. ILMerge (2.14.1208, upstream script used 2.13.0307) merges `NLog.dll` 3.1.0 into
   `SubCentral.dll` with `/internalize`; MediaPortal 1.39 ships its own NLog 1.x in
   the program folder, which made the unmerged plugin fail with
   "NLog.Layouts.Layout ... konnte nicht geladen werden". The merged output is
   named `SubCentral.dll` so the assembly name stays `SubCentral`
   (`tools/merge.py`); the stale PostBuildEvent was removed.
5. `NLog.dll` 3.1.0 is no longer installed into `%Base%`: MediaPortal 1.39 ships
   NLog 1.0.0.505 there, which the TitulkyCom provider references.
6. `SubtitleDownloader.dll` 3.1.4 and `MediaInfo.Wrapper.dll` (not in the upstream
   xmp2) added to the package under `%Plugins%\Windows`.
7. Package template from `Release/SubCentral.xmp2` with version 1.2.8.999,
   widened MediaPortal dependency (1.4.0.0 - 1.999, warning only) and
   `Force to uninstall on update` = no.
8. Version 1.2.9.999 adds Titan 1920x1080 skin files for the default
   MediaPortal 1.39 skin (`SubCentral.xml`, `SubCentral.Main.xml`,
   `SubCentral.Search.xml`, `SubCentral.ModifySearch.xml` and media). They follow
   the plug-in control IDs and the Titan skin conventions; the background image
   is the MediaPortal Base `BH Subcentral.jpg` (1920x1080). The legacy Default and
   DefaultWide skin files are unchanged; DefaultWideHD ships its own files with
   MediaPortal 1.39.

MediaPortal is a trademark of its respective owners. This port is not affiliated
with or endorsed by the MediaPortal team.
