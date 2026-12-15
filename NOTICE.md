# NOTICE

Mustayaluca for MediaPortal 1.39 is an unofficial community port.

## Original project

- Name: Mustayaluca (MediaPortal 1 skin)
- Version used as the base: 0.6.2.0 (12.01.2014), repository package `Mustayaluca.zip`
- Authors: Psycho Reptile, Trevor, ltfearme, dlarge500; started by macardi
- Homepage: http://code.google.com/p/mustayaluca/ (archived)
- Forum: https://forum.team-mediaportal.com/forums/mustayaluca.665/
- Licence: the repository package ships no licence file. No licence is claimed;
  all rights in the design, artwork and XML remain with the authors. This
  repository carries only the changes needed for MediaPortal 1.39 and the
  packaging metadata.

## Changes made for this port

1. Undefined font names added to `fonts.xml` (aliases of Scout Regular,
   ScoutCond Bold, Aeon Main).
2. About 50 missing textures mapped to Mustayaluca's own artwork; 25 oversized
   images scaled down to 1920 px.
3. `titan.version.xml` and `common.time.settings.xml` added from Avalon; dead
   imports (`common.overlays.xml`, `common.overlays2.xml`) removed.
4. Weather labels bound to `plugin.isenabled(World Weather)`.
5. `MustayalucaConfig.dll`, `MustayalucaEdit.exe`, `SMPCheckSum.dll`,
   `SMPMediaPortalRestart.exe` and `moving-pictures.exe` are not redistributed
   (kept in `tree/_disabled` for reference).
6. Packaging metadata for MediaPortal 1.39 (extension id, English description,
   sections).

## Third-party rights

- MediaPortal is a trademark of its respective owners. This port is not affiliated
  with or endorsed by the MediaPortal team.
- The plugin windows in the skin belong to their respective plugin authors.
