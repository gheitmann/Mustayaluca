# Mustayaluca for MediaPortal 1.39

## Original project

- Original repository: http://code.google.com/p/mustayaluca/
- Original author(s): Psycho Reptile, Trevor, ltfearme, dlarge500 (started by macardi)
- Licence: No licence file in the repository package; no licence is claimed. All rights remain with the authors.
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

Unofficial port of the **Mustayaluca** skin (Psycho Reptile, Trevor, ltfearme,
dlarge500; based on the work started by macardi) to MediaPortal 1.39, x86 and x64.
A 1920x1080 skin with a dark, modern design and fanart home layouts.

## Status

| Item | Value |
|---|---|
| Version | **0.6.4.2** (port of Mustayaluca 0.6.2.0, 12.01.2014) |
| Package | `dist/Mustayaluca-0.6.4.2-MP139.mpe1` - 2633 payload files, 131,675,694 bytes |
| Resolution | 1920x1080 (`references.xml`, skin engine 1.4.0.0) - no scaling needed |
| Verified in | MediaPortal 1.39 x64 and x86 (`Main: Skin is mustayaluca using theme Skin default`) |

## What the port changes

- **14 undefined font names** (`font11`, `font18`, `fontB14`, `TitanLight12`,
  `TitanLight20`, `mediastream10/12c/12tc/14tc/10tc`, `dingbats`, `-`,
  `#labelFont`, `#selectedFont`) added to `fonts.xml`; `font22` followed when
  `common.time.settings.xml` was added.
- **About 50 missing textures** mapped to Mustayaluca's own artwork (buttons,
  list/submenu bars, progress bars, scrollbars, settings buttons, page arrows,
  checkboxes, dialogs, defaults, overlays, MysFilms placeholders).
- **25 oversized images** (1925x1085 overlays, etc.) scaled down to fit 1920 px.
- Dead imports (`common.overlays.xml`, `common.overlays2.xml`) removed;
  `titan.version.xml` and `common.time.settings.xml` added from Avalon (logo and
  separator mapped to Mustayaluca textures).
- Weather labels in `BasicHome.xml`, `myHome.xml`, `myHomePlugIns.xml` bound to
  `plugin.isenabled(World Weather)` so "World Weather Lite" does not show raw
  `#WorldWeather.*` tokens. The skin's own `WorldWeatherLite.xml` window is kept.
- Basic Home feed ticker uses `#WorldNews.NewsTicker` so the ticker is populated
  when Info Service is not installed.
- **`MustayalucaConfig.dll` is not installed** - it carries the same blocking
  `Documents\Team MediaPortal\MediaPortalDirs.xml` lookup as AvalonConfig (frozen
  client on 1.39). The `%Mustayaluca.*` conditions keep their default fallbacks.
- **`MustayalucaEditor.dll` is x86 only.** It is installed only on x86
  (`PlatformTarget_x86` condition); on the x64 client it never loaded
  (`BadImageFormatException` in the log), and the skin renders its BasicHome
  with menu, screen profile and submenu without it (verified). On x86 it loads.
- **`WebBrowser` plugin:** `Interop.SHDocVw.dll` is built as AnyCPU, so the
  bundled `WebBrowser.dll` (GUIWindow, window 16002) loads in the x64 client;
  the x86-only copy threw `BadImageFormatException` on every action there.
- Standalone helpers `MustayalucaEdit.exe` (+config), `SMPCheckSum.dll`,
  `SMPMediaPortalRestart.exe` and the old `moving-pictures.exe` installer are not
  shipped (moved to `tree/_disabled`).
- **Plugin layouts and media are skin-owned:** 433 plugin layouts and media files
  that plugin packages used to install under `%Skin%\mustayaluca` are now shipped by
  the skin package (`movingpictures.xml` and `TVSeries.xml` carry the plugins'
  invisible compatibility stub controls). Plugin packages can drop their Mustayaluca
  copies; 4 plugins still log missing control ids from the skin's own older layouts
  (MPEIPlugin, MyFilms, ShowTimes, WorldClock).

## Included binaries

| File | Destination |
|---|---|
| `MustayalucaEditor.dll` (x86 only), `SkinTranslations.dll` | `%Plugins%\process` |
| `WebBrowser.dll` | `%Plugins%\windows` |
| `Interop.SHDocVw.dll`, `microsoft.mshtml.dll` | `%Base%` |
| `Scout Regular.ttf`, `ScoutCond Bold.ttf`, `Aeon Main.ttf`, `DroidSans.ttf`, `KasseUltraFLF.ttf` | `%Fonts%` |

## Verification

| Check | Result |
|---|---|
| Static audit against 1.39 | 401 XML, 0 parse errors, 0 unknown fonts, 1767 images, 0 images > 1920 px, 0 missing imports, 18 unresolved texture names (plugin windows only: Argus, MyFilms, movingpictures, NetflixAlpha, MyAnime3, logos) |
| Client x64 | `Main: Skin is mustayaluca using theme Skin default`, Basic Home with carousel (MUSIC, SERIES, TV, MOVIES, VIDEOS) and TV submenu (TV GUIDE, RECORDING, SEARCH, SCHEDULED), 0 `SKIN: Missing`, no skin errors |
| Client x86 | same, 0 `SKIN: Missing`; MustayalucaEditor.dll loads |
| WebBrowser window (x64, x86) | `Window: MPWebBrowser.GUIWebBrowser init`, `Webbrowser: Open webbrowser with link: http://www.google.com`, 0 errors (x64) / baseline errors only (x86) |
| Plugin window sweep (x64, x86) | 56/56 plugin windows open, 0 skin errors; 4 plugins log missing control ids from the skin's older layouts |

Credits: Mustayaluca by Psycho Reptile, Trevor, ltfearme, dlarge500 (started by
mcardi). Port and fixes by gheitmann. MediaPortal is a trademark of its
respective owners.

## Changes

- 0.6.3.4: MPEIPlugin compatibility stub controls added to the Extensions layouts where the skin's older layout lacked the bound control ids (myextensions2.xml 9/10/11, myextensions2settings.xml 3, myextensions2info.xml 9); P4 sweep after standalone install into both portable clients: MPEIPlugin window 801 opens on all 21 complete skins x64 and x86 with 0 missing controls, 0 skin errors.

## ShowTimes layout (0.6.3.5)

The skin now owns the ShowTimes layout: `tree/mustayaluca/ShowTimesGUI.xml` carries the per-skin layout ShowTimes 1.5.19 shipped, moved into the skin package. The older skin layout lacked the controls the plugin binds (listcontrol 50, headerLabel 51, detailsText 52, statusLabel 53, posterImage 55, fanartImage 56). ShowTimes 1.5.20 no longer ships skin files.

Package 0.6.3.5 rebuilt with the new layout (same payload file set). P4 sweep after standalone install into both portable clients: ShowTimes window 7111992 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-showtimes-fix-x64.log, logs/sweep-showtimes-fix-x86.log).

## MyFilms layout (0.6.3.6)

The skin carries the controls the MyFilms plugin binds (MyFilmsGUI.MyFilms [SkinControl] ids): `tree/mustayaluca/MyFilms.xml` now has invisible compatibility stubs for the bound ids the layout lacked (BtnGlobalUpdates 8, loadingImage 22, logos 2001, 2002, 2003, m_SearchAnimation 2080). The stubs are 1x1 at -10,-10, visible no; no design changes. MyFilms 6.1.5.1 no longer ships skin files.

Package 0.6.3.6 rebuilt with the replaced layout member(s) (tree/mustayaluca/MyFilms.xml); bytes otherwise identical to the previous package. P4 sweep after standalone install into both portable clients: MyFilms window 7986 opens on x64 and x86, 0 missing controls, 0 skin errors; no MyFilms layout or control type errors in MediaPortal.log (logs/sweep-myfilms-final-x64.log, logs/sweep-myfilms-final-x86.log).

## WorldPlaces layout (0.6.3.7)

WorldPlaces 2.1.22 no longer installs skin files; the skin owns its WorldPlaces layouts. `tree/mustayaluca/WorldPlaces.xml` now carry WorldPlaces 2.1.22 layouts from the plugin repository Skins/mustayaluca: status label id 8, list facade view, map image id 51 (#WorldPlaces.LocationItemMapImage), zoom button id 5 (#WorldPlaces.TranslationZoomMap), overlay #WorldPlaces.OverlayImage/#WorldPlaces.OverlayFooter.

Package 0.6.3.7 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: WorldPlaces window 7981 opens on all 21 selectable skins x64 and x86, 0 missing controls, 0 skin errors (logs/sweep-wp-fix-x64.log, logs/sweep-wp-fix-x86.log).

## WorldClock layout (0.6.3.8)

WorldClock 2.0.4 no longer installs skin files; the skin owns its WorldClock layout. `tree/mustayaluca/WorldClock.xml` now carry the invisible compatibility stub controls for the WorldClock plugin's [SkinControl] bindings (4 headerLabel, 5 footerLabel, 6 profileLabel).

Package 0.6.3.8 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep after tree sync and after standalone install in both portable clients: WorldClock window 7978 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-worldclock-fix-x64.log, -x86.log, logs/sweep-worldclock-final-x64.log, -x86.log).

## MyFilms detail layout compatibility (0.6.3.9)

MyFilms 6.1.5.1 no longer installs skin files; the skin owns its MyFilms layouts. `MyFilmsDetail.xml`, `MyFilmsDialogRating.xml` now carry the invisible MyFilms compatibility stubs the plugin binds ([SkinControl] fields of MyFilmsDetail / MyFilmsDialogSetRating: facadePersons 50, facadeMovieThumbs 51, ImgMovieThumbsDir 1002, dummyFacadeMovieThumbsAvailable 45, BtnMaj/BtnFirst/BtnLast 107/106/105, BtnTraktMenu 110, ImgDetFilm/ImgDetFilm2 2024/2023, ImgID2001/2002/2003/2012, ImgDD 2072, m_SearchAnimation 2080, ImgFanart/ImgFanartDir 1000/1001; rating dialog LblRating 5) and the rating heading (id 2) is a fadelabel like the plugin's own layout. Stubs are 1x1 at -10,-10 with `visible no`; no design changes. 

Package 0.6.3.9 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: MyFilmsDetail window 7987 and MyFilmsDialogRating window 7988 open on all 21 selectable skins x64 and x86, 0 missing controls, 0 type errors, 0 skin errors (logs/sweep-myfilms-detail-x64.log, logs/sweep-myfilms-detail-x86.log).

## MediaPortal 1.39 plugin layout fixes (0.6.4.0)

Round-2 plugin layout fixes for MediaPortal 1.39: `SleepControl.xml`, `mpNZB.xml`. Control types in the plugin-owned [SkinControl] layouts match the classes the plugins cast to, missing textures are shipped by the skin, SleepControl (window 3360) and HTPCInfoSummary carry the controls the plugins bind.

Package 0.6.4.0 rebuilt with the replaced/added payload members; bytes otherwise identical to the previous package. Retested in both portable clients after the round-2 fixes; see mp-tools/final-verification for the per-case evidence.

<!-- final-verification-screenshots -->
## Screenshots

Curated fullscreen screenshots from the MediaPortal 1.39 end-to-end verification (Mustayaluca, x64, 1920x1080):

| Skin | View | Screenshot |
| --- | --- | --- |
| Mustayaluca | WorldWeather main window | ![Mustayaluca - Mustayaluca - WorldWeather main window](docs/screenshots/x64-Mustayaluca-main-01.png) |
| Mustayaluca | WorldWeather interaction state | ![Mustayaluca - Mustayaluca - WorldWeather interaction state](docs/screenshots/x64-Mustayaluca-interact-02.png) |

## MediaPortal 1.39 REVIEW baseline fixes (0.6.4.1)

MediaPortal 1.39 skin layout fix.

* Add `SkinInfo.xml` (window 7982, MediaPortal.Plugins.mySkinInfo.GUISkinInfo) with the contract controls 0, 1, 2 and 3 (skin info page with Back control). The skin previously had no layout for window 7982, so the plugin window fell back to the missing-skin-file screen.
* Package 0.6.4.1 rebuilt with the added payload member; all other bytes unchanged.
* Retested in both portable MediaPortal 1.39 clients (x64/x86); the SkinInfo window opens with the skin info page and Escape returns to Basic Home.

## MediaPortal 1.39 REVIEW baseline fixes (0.6.4.2)

MediaPortal 1.39 skin fixes.

* VolumeControl.xml: show a Muted state label while #VolumeControl.Muted is true.
* Package 0.6.4.2 rebuilt with the replaced/added payload members; all other bytes unchanged.
* Retested in both portable MediaPortal 1.39 clients (x64/x86).
