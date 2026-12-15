# Mustayaluca 0.6.2.0 — Port-Worksheet (MediaPortal 1.39)

Stand: fertig. Repo `gheitmann/Mustayaluca`, Release v0.6.3.0, Paket `Mustayaluca-0.6.3.0-MP139.mpe1`.

## Quelle

| | |
|---|---|
| Paket | `Mustayaluca.zip` (MPE1, 4375 Dateien unter `%Skin%\mustayaluca`) |
| Version | 0.6.2.0, 12.01.2014, Psycho Reptile, Trevor, ltfearme, dlarge500 (Idee: macardi) |
| Forum | https://forum.team-mediaportal.com/forums/mustayaluca.665/ |
| Auflösung | 1920x1080, references.xml 1.4.0.0 |

## Audit (vorher → nachher)

| Messung | vorher | jetzt |
|---|---|---|
| XML-Dateien | 399 | 401 |
| Parse-Fehler | 0 | 0 |
| unbekannte Fonts | 14 (+font22 durch Include) | 0 |
| fehlende Includes | 4 | 0 |
| Bilder > 1920 px | 25 (u. a. 1925x1085) | 0 |
| unaufgelöste Texturen | 79 | 18 (nur Plugin-Fenster) |

## Reparaturen

1. Fonts in `fonts.xml`: `font11`, `font18`, `fontB14`, `TitanLight12`, `TitanLight20`, `mediastream10/12c/12tc/14tc/10tc`, `dingbats`, `-`, `#labelFont`, `#selectedFont`, später `font22` (Familien Scout Regular / ScoutCond Bold / Aeon Main).
2. Texturen (42 Dateien geändert): Buttons (`button[-_]focus/nofocus` → `vbutton_*`), `list_sub_*` → `playlist_sub_*`, `progress_back` → `np_progress_back`, `osd_progress_left/right` → `*_blue`, `bar_hor/vert` → `scroll_bar_background`, `settings_*`-Buttons → `settings_button`/`list_*`, `page_up/down_settings_*` → `page_up/down_*`, Checkboxen → `check-box( NF)`, Dialoge, `default*`, Overlays, `MyFilms`-Platzhalter, `Action_*` → `osd_stop_*`.
3. 25 Bilder auf ≤1920 px skaliert.
4. Includes: `common.time.settings.xml` und `titan.version.xml` aus Avalon; deren `mp_logo.png` → `logo_settings.png`, `top_separator.png` → `-`. Tote Imports `common.overlays.xml` (ARGUS_Active.xml) und `common.overlays2.xml` (movingpictures.importer.xml) entfernt.
5. Wetter-Guard in `BasicHome.xml`, `myHome.xml`, `myHomePlugIns.xml`: `#WorldWeather.*`-Blöcke an `plugin.isenabled(World Weather)` gebunden; das eigene `WorldWeatherLite.xml`-Fenster bleibt.
6. `MustayalucaConfig.dll` (x86, 92 KB) **nicht installiert**: enthält denselben `Documents\Team MediaPortal\MediaPortalDirs.xml`-Lookup wie AvalonConfig → MessageBox → Client friert ein. Liegt in `tree/_disabled`.
7. `MustayalucaEditor.dll` (x86-only, 1,6 MB) im Paket: x86 lädt sie (`End loading … 917 ms`), x64 meldet `BadImageFormatException` und überspringt sie; das BasicHome rendert auch ohne sie vollständig.
8. `MustayalucaEdit.exe`(+config), `SMPCheckSum.dll`, `SMPMediaPortalRestart.exe`, `moving-pictures.exe` → `_disabled`.

## Tests

| Lauf | Ergebnis |
|---|---|
| x64 | `Main: Skin is mustayaluca using theme Skin default`, BasicHome-Karussell MUSIC/SERIES/TV/MOVIES/VIDEOS + TV-Untermenü TV GUIDE/RECORDING/SEARCH/SCHEDULED, 0 `SKIN: Missing` |
| x86 | dito, 0 `SKIN: Missing`, Editor-Plugin geladen |

## Paket

2199 Dateien (4375 Original; Rest durch Skripte/Filter), 123.415.377 B, SHA-256 `bc29e3008c43cb5f21c25bffb854b6d28cbd5c9cb77c42ebac6648d8503ed711`.
