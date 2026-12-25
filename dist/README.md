# Distribution

`Mustayaluca-0.6.3.4-MP139.mpe1` - MediaPortal 1.39 port of the Mustayaluca skin (x86 and x64). 2632 files. SHA-256 in the `.sha256` sidecar. Package attached to the GitHub release.

0.6.3.4 ships the 433 plugin layouts and media files that plugin packages used to install under `%Skin%\mustayaluca`; `movingpictures.xml` and `TVSeries.xml` carry the plugins' compatibility stub controls.
0.6.3.1 rebuilds the bundled `Interop.SHDocVw.dll` as AnyCPU so the `WebBrowser` plugin loads in the x64 client, and installs the x86-only `MustayalucaEditor.dll` on x86 only.
