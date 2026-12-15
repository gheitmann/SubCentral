# SubCentral 1.2.7 — Port-Worksheet (MediaPortal 1.39)

Stand: fertig. Repo `gheitmann/SubCentral`, Release v1.2.7.999.

## Quelle

| | |
|---|---|
| Repo | `github.com/Mediaportal-Plugin-Team/subcentral` (Fork von bitbucket.org/sekotin/subcentral), HEAD `a6ac193` |
| Version | 1.2.7.0 (Release/SubCentral.xmp2), SilentException, seco |
| Installer | `Release/SubCentral.xmp2` (58 Dateien: Skins Default/DefaultWide, 11 Provider, 10 Sprachen, 2 Thumbs, Plugin-DLL, NLog) |

## Buildhuerden und Fixes

1. `packages\SubtitleDownloader.3.1.3` fehlte (NuGet-Paket nicht mehr vorhanden, 404) -> DLL 3.1.4 von `ov2\Packages\SubtitleDownloader.3.1.4\lib\net40\` als 3.1.3-Pfad gelegt, Referenz in `SubCentral.csproj` auf 3.1.4.0 gehoben, sonst `MSB3245` (Verweis nicht aufgeloest) -> CS0246.
2. NuGet-Pakete MediaInfo.Native 21.9.1, MediaInfo.Wrapper 21.9.3, NLog 3.1.0, System.ValueTuple 4.5.0 von nuget.org (v3-flatcontainer) geladen; ILMerge 2.13.0307 gibt es dort nicht (404), ILMerge 2.14.1208 aus `w2_MP1-AudioSwitcher\packages` verwendet.
3. `app.config` fehlte im Repo (MSB3249) -> minimale runtime-config angelegt.
4. Build x64/x86: 0 Fehler, `SubCentral.dll` AnyCPU, 285.696 B.
5. Laufzeittest ohne ILMerge: `Error initializing window:SubCentral.GUI.SubCentralGUI Der Typ "NLog.Layouts.Layout" in der Assembly "NLog, Version=1.0.0.505" konnte nicht geladen werden` (MP 1.39 bringt NLog 1.x in Base und Plugins\Windows mit). Fix: ILMerge `/internalize` SubCentral.dll + NLog 3.1.0 -> 755.712 B, keine NLog-Referenz mehr (`3.1.0.0` nicht mehr im Image).
6. Laufzeittest mit Merge: x64 (End loading 527 ms) und x86 (453 ms), `SubCentral.log`: `SubCentral (1.2.7.0)`, `Plugin launched`, `Initializing GUI`; keine Fehler.
   Hinweis im Log: `Cannot find translation file ...\language\SubCentral\en.xml` - Paket liefert `en-US.xml`, Fallback greift.

## Paket

- Template aus `Release/SubCentral.xmp2` (`tools/xmp2_to_template.py`): Version 1.2.7.999, MediaPortal-Dependency 1.4.0.0-1.999 WarnOnly; zusaetzlich `SubtitleDownloader.dll` + `MediaInfo.Wrapper.dll` in die Plugin-Gruppe (`ExtraDeps\`).
- MpeIndex `installable=59`, `package.py` -> 60 Dateien, 2.051.832 B, SHA-256 `e6817d3fd627d5faf9b84af79fdfa2f5ff89eef78650f388d619b381e06c4e18`.
- `mpei_install.py` x64: 114 Dateien geschrieben, 0 Fehler; anschliessender Clientlauf laedt die DLL aus dem Paket (file version 1.2.7).
