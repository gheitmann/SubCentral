SubCentral 1.2.10.999 for MediaPortal 1.39 (x86 + x64).

Changes since 1.2.9.999:
- Fixed subtitle provider discovery: all provider files are installed to %Plugins%\Windows\SubtitleDownloaders, next to SubtitleDownloader.dll (previously %Base%\SubtitleDownloaders). SubtitleDownloaderFactory scans AssemblyDirectory\SubtitleDownloaders, so packaged providers (SubsCenter.Org, ItalianSubs, SeriesSubs, Sous-titres.eu, Sratim.co.il, SubsFactory, Titlovi.com, Titulky.Com) are now discovered on a clean client.
- Provider search verified with a local subscenter.org fixture: SubsCenter.Org search returns the fixture subtitle item; subtitle list includes all 13 providers.
- Assembly version remains 1.2.9.0; package version 1.2.10.999.
- No changes to SubCentral.dll or skin files.

Verified on clean MediaPortal 1.39 clients (x64 and x86): plugin loads and renders on Titan; x64 log without errors, x86 baseline FilterChecker only.
