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

1. Projects compiled against the MediaPortal 1.39 assemblies, .NET Framework 4.7.2.
2. `SubCentral.csproj`: reference to `SubtitleDownloader` raised from 3.1.3.0 to
   3.1.4.0 (the 3.1.3 package is no longer available; 3.1.4 is the version shipped
   with OnlineVideos). `app.config` (missing in the repository although referenced
   by the project) added as a minimal runtime configuration.
3. ILMerge (2.14.1208, upstream script used 2.13.0307) merges `NLog.dll` 3.1.0 into
   `SubCentral.dll` with `/internalize`; MediaPortal 1.39 ships its own NLog 1.x in
   the program folder, which made the unmerged plugin fail with
   "NLog.Layouts.Layout ... konnte nicht geladen werden".
4. `SubtitleDownloader.dll` 3.1.4 and `MediaInfo.Wrapper.dll` (not in the upstream
   xmp2) added to the package under `%Plugins%\Windows`.
5. Package template from `Release/SubCentral.xmp2` with version 1.2.7.999 and
   widened MediaPortal dependency (1.4.0.0 - 1.999, warning only).

MediaPortal is a trademark of its respective owners. This port is not affiliated
with or endorsed by the MediaPortal team.
