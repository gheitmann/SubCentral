# SubCentral 1.2.9 - port notes (MediaPortal 1.39)

State: released as `gheitmann/SubCentral` v1.2.9.999 (skin port on top of 1.2.8.999).

## Source

| | |
|---|---|
| Repo | `github.com/Mediaportal-Plugin-Team/subcentral` (fork of bitbucket.org/sekotin/subcentral), HEAD `a6ac193` |
| Version | 1.2.7.0 (Release/SubCentral.xmp2), SilentException, seco |
| Installer | `Release/SubCentral.xmp2` (59 payload files: Default/DefaultWide skins, 11 providers, 10 languages, 2 thumbs, plugin DLL) |

## Build fixes

1. `packages\SubtitleDownloader.3.1.3` was missing (NuGet package gone, 404) ->
   SubtitleDownloader 3.1.4 DLL placed under the 3.1.3 path, reference in
   `SubCentral.csproj` raised to 3.1.4.0, otherwise `MSB3245` (reference not
   resolved) -> CS0246.
2. NuGet packages MediaInfo.Native 21.9.1, MediaInfo.Wrapper 21.9.3, NLog 3.1.0,
   System.ValueTuple 4.5.0 fetched from nuget.org (v3-flatcontainer); ILMerge
   2.13.0307 is not on nuget.org (404), ILMerge 2.14.1208 is used.
3. `app.config` was missing in the repository (MSB3249) -> minimal runtime config added.
4. Build AnyCPU: 0 errors, `SubCentral.dll` 285,696 B unmerged.
5. Runtime test without ILMerge: `Error initializing window:SubCentral.GUI.SubCentralGUI Der Typ "NLog.Layouts.Layout" in der Assembly "NLog, Version=1.0.0.505" konnte nicht geladen werden` (MP 1.39 ships NLog 1.x in base and Plugins\Windows). Fix: ILMerge `/internalize` SubCentral.dll + NLog 3.1.0 -> 755,712 B, no NLog reference left.
6. Runtime test with merge: x64 and x86 load the plugin; `SubCentral.log`: `SubCentral (1.2.7.0)`, `Plugin launched`, `Initializing GUI`; no errors.
   Log note: `Cannot find translation file ...\language\SubCentral\en.xml` - the package ships `en-US.xml`, fallback applies.
7. Version 1.2.8: references point to `External/MediaPortal 1.39`, target framework
   4.7.2, `CompatibleVersion("1.39.0.0", "1.6.100.0")`. The merged assembly is named
   `SubCentral` again (ILMerge takes the assembly name from the output file name;
   the earlier `SubCentral_merged.dll` output broke the MP-TVSeries SubCentral
   reference). `tools/merge.py` runs the merge and copies the result to
   `build/SubCentral.dll` and `SubCentral/bin/Release/SubCentral.dll`.
8. The package no longer installs `NLog.dll` 3.1.0 into `%Base%`; MP 1.39 provides
   NLog 1.0.0.505 there, referenced by the TitulkyCom provider.

## Package

- Template from `Release/SubCentral.xmp2` (`tools/xmp2_to_template.py`): version
  1.2.8.999, MediaPortal dependency 1.4.0.0-1.999 WarnOnly, `Force to uninstall on
  update` = no; `SubtitleDownloader.dll` and `MediaInfo.Wrapper.dll` added to the
  plugin group (`ExtraDeps\`); NLog group removed.
- `tools/package.py` -> 59 payload files, 1,901,160 B, SHA-256
  `7bf123f07f92dd1105b8ab6afb0f5482e7a5d12022bb333b2eb4429383539738`.
- Preflight with dependency set: PASS; clean 1.39 target: missing optional
  MyFilms/MP-TVSeries/MovingPictures/Cornerstone assemblies as expected.
- Clean client x64/x86: plugin DLL loads (`file version: 1.2.8`), window init
  `SubCentral.GUI.SubCentralGUI`, then the plugin reports a missing skin because no
  Titan/DefaultWideHD skin files are shipped yet.

## Version 1.2.9.999 - Titan skin files

- New folder `SubCentral/GUI/Skins/Titan` with 1920x1080 skin files:
  `SubCentral.xml` (window 84623, hidden menu actiongroup with Back, Languages,
  Modify search, Delete subtitles, Sort), `SubCentral.Main.xml` (About textbox
  912), `SubCentral.Search.xml` (listcontrol 50, poster 911, detail labels),
  `SubCentral.ModifySearch.xml` (buttons 211-217, 221-226, Clear files 214,
  files textboxscrollup) and media (hover_subcentral.png 1920x1080 from
  MediaPortal Base `BH Subcentral.jpg`, defaultSubtitles*.png, Logos).
  Titan already ships `DialogMultiSelect.xml` (window 2100, IDs 3/10/11).
- Packaging: new group `Titan skin files` (9 files) in `packaging/template.xml`,
  `MpeIndex` -> `packaging/indexed.xml`, `tools/package.py` -> 68 payload files,
  2,776,293 B, SHA-256
  `cdd385d2f37301f9ae730131a2a5607427785331137554267a930c184d22f989`.
- Version 1.2.9.0 (VersionInfo.cs), package 1.2.9.999; build via
  `dotnet msbuild ... -p:Configuration=Release -p:Platform=AnyCPU
  -p:TargetFrameworkRootPath=...` and `tools/merge.py`.
- Static audit of the four Titan files against the Titan skin: 0 parse errors,
  0 unresolved textures, 0 unknown fonts, 0 missing imports.
- Clean clients audit-base-x64 and audit-base-x86: P2 pass, window 84623 renders
  `SubCentral - About` on Titan (1952x1148 screenshots show Titan header, clock,
  about text, page 1/2). x64 log errors 0; x86 baseline FilterChecker/SQLiteClient.
- Not opened in the clean clients: search results view (needs MovingPictures or
  MP-TVSeries as data source) and manual search view (needs a configured download
  folder). All controls required by `CheckAndTranslateSkin` are resolved.
