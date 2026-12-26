SubCentral 1.2.12.1 for MediaPortal 1.39 (x86 + x64).

Changes since 1.2.12.0:
- Fixed subtitle provider loading: Sratim.dll references SratimUtils 2.7.1.999, which the package did not ship in the MediaPortal probing path. Without it, SubtitleDownloaderFactory failed in its static initializer, SubCentral reported "Unable to load SubtitleDownloader" and the plugin window only showed the error dialog.
- The package now installs SratimUtils.dll to %Plugins%\Windows (27 payload files).
- No source or assembly version change (SubCentral.dll remains 1.2.9.0 / package build 1.2.12.1).

Verified on both portable MediaPortal 1.39 clients:
- Provider discovery lists SubsCenter.Org and Sratim.co.il; FixtureSubCentral search returns 1 item; the SubCentral window 84623 renders on Titan and the seeded window sweep case passes x64.
