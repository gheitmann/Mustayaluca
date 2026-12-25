# -*- coding: utf-8 -*-
"""Builds the MediaPortalExtension.xml for the Mustayaluca 0.6.3.0 (MP 1.39) port."""
from __future__ import annotations

import copy
import os
import uuid
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIN = os.path.join(ROOT, "tree", "mustayaluca")
OTHER = os.path.join(ROOT, "tree", "_other")
ORIGINAL = os.path.join(ROOT, "_incoming", "Mustayaluca.zip")
OUT = os.path.join(ROOT, "packaging", "template.xml")
NS = uuid.UUID("c3e1a7d2-4b58-4f69-9a0d-2e7c1b5f8d64")
SKIN_DEST = r"%Skin%\mustayaluca"
VERSION = (0, 6, 3, 4)
X86_ONLY = {"mustayalucaeditor.dll"}


def relpath(path: str) -> str:
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def version(parent: ET.Element, major: int, minor: int, build: int, revision: int) -> ET.Element:
    for tag, value in (("Major", major), ("Minor", minor), ("Build", build), ("Revision", revision)):
        ET.SubElement(parent, tag).text = str(value)
    return parent


def dependency(items: ET.Element, kind: str, minimum, maximum, warn_only: bool, message: str) -> None:
    item = ET.SubElement(items, "DependencyItem")
    ET.SubElement(item, "Type").text = kind
    ET.SubElement(item, "Id")
    version(ET.SubElement(item, "MinVersion"), *minimum)
    version(ET.SubElement(item, "MaxVersion"), *maximum)
    ET.SubElement(item, "WarnOnly").text = "true" if warn_only else "false"
    ET.SubElement(item, "Message").text = message
    ET.SubElement(item, "Name").text = kind
    ET.SubElement(item, "Condition").text = "None"


def original_sections() -> ET.Element:
    with zipfile.ZipFile(ORIGINAL) as archive:
        root = ET.fromstring(archive.read("MediaPortalExtension.xml"))
    secs = copy.deepcopy(root.find("Sections"))
    for param in secs.iter("SectionParam"):
        if param.findtext("ValueType") == "File":
            v = param.find("Value")
            if v is not None:
                v.text = ""
    return secs


def main() -> None:
    files = []
    for dirpath, _, names in os.walk(SKIN):
        for name in sorted(names):
            full = os.path.join(dirpath, name)
            files.append((relpath(full), SKIN_DEST + "\\" + os.path.relpath(full, SKIN)))
    # _other enthaelt Ordner, die schon so heissen wie die MPEI-Platzhalter
    for dirpath, _, names in os.walk(OTHER):
        for name in sorted(names):
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, OTHER).replace(os.sep, "\\")
            files.append((relpath(full), rel))
    files.sort(key=lambda f: f[1].lower())

    root = ET.Element("PackageClass")
    ET.SubElement(root, "Version").text = "2.0"

    deps = ET.SubElement(ET.SubElement(root, "Dependencies"), "Items")
    message = ("Mustayaluca 0.6.3 targets MediaPortal 1.39. Other MP1 releases are unverified; "
               "continue only if the skin engine is available.")
    dependency(deps, "MediaPortal", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Installer", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Skin", (1, 4, 0, 0), (1, 4, 0, 0), False, "Requires MP skin engine 1.4.0.0.")

    root.append(original_sections())

    general = ET.SubElement(root, "GeneralInfo")
    ET.SubElement(general, "Name").text = "Mustayaluca 0.6.3.4 (MP 1.39)"
    ET.SubElement(general, "Id").text = str(NS)
    ET.SubElement(general, "Author").text = "Psycho Reptile, Trevor, ltfearme, dlarge500; 1.39 port by gheitmann"
    ET.SubElement(general, "HomePage").text = "https://github.com/gheitmann/Mustayaluca"
    ET.SubElement(general, "ForumPage").text = "https://forum.team-mediaportal.com/forums/mustayaluca.665/"
    ET.SubElement(general, "UpdateUrl")
    version(ET.SubElement(general, "Version"), *VERSION)
    ET.SubElement(general, "ExtensionDescription").text = (
        "Mustayaluca - a 1920x1080 skin with a dark, modern design, fanart home layouts and "
        "screen profiles. Unofficial MediaPortal 1.39 port (x86 and x64), original by "
        "Psycho Reptile, Trevor, ltfearme and dlarge500.")
    ET.SubElement(general, "VersionDescription").text = (
        "0.6.3.4: myextensions2.xml carries the invisible MPEIPlugin compatibility stub controls (10 Show Only Stable, 11 Show Only Compatible). 0.6.3.3: plugin layouts and media that plugin packages used to install under "
        "%Skin%\\mustayaluca are now part of the skin package; the missing plugin payloads "
        "were added and two plugin layouts received the plugins' compatibility stub controls. "
        "0.6.3.1: Interop.SHDocVw.dll is built as AnyCPU so the bundled WebBrowser plugin loads "
        "in the MediaPortal 1.39 x64 client; MustayalucaEditor.dll (x86-only) is only installed "
        "on x86. "
        "0.6.3: MediaPortal 1.39 port of Mustayaluca 0.6.2.0 (12.01.2014). 14 undefined font "
        "names (font11, font18, fontB14, TitanLight12/20, mediastream*, dingbats, -, "
        "#labelFont, #selectedFont) are now defined in fonts.xml. About 50 missing core "
        "textures were mapped to Mustayaluca artwork; 25 oversized images (1925x1085) scaled "
        "down; dead imports (common.overlays.xml, common.overlays2.xml) removed; "
        "common.time.settings.xml and titan.version.xml added from Avalon. Weather blocks "
        "bound to plugin.isenabled(World Weather). MustayalucaConfig.dll is not installed "
        "(blocks MediaPortal 1.39 on a Documents lookup, like AvalonConfig). The bundled "
        "old MustayalucaEdit.exe/SMPCheckSum/SMPMediaPortalRestart/moving-pictures.exe "
        "helpers and moving-pictures installer are not shipped. "
        "0.6.2.0: last upstream release.")
    ET.SubElement(general, "DevelopmentStatus").text = "Stable"
    ET.SubElement(general, "OnlineLocation")
    ET.SubElement(general, "ReleaseDate").text = "2026-12-15T00:00:00"
    ET.SubElement(general, "Tags").text = "skin,mustayaluca,1920x1080,fanart"
    ET.SubElement(general, "Location")
    ET.SubElement(general, "PlatformCompatibility").text = "AnyCPU"

    params = ET.SubElement(ET.SubElement(general, "Params"), "Items")
    for name, value, kind in (("Icon", "", "File"),
                              ("Online Icon", "", "String"),
                              ("Configuration file", "", "Template"),
                              ("Online Screenshots", "", "String"),
                              ("Force to uninstall on update", "no", "Bool")):
        param = ET.SubElement(params, "SectionParam", Name=name)
        ET.SubElement(param, "Value").text = value
        ET.SubElement(param, "ValueType").text = kind

    items = ET.SubElement(ET.SubElement(root, "Groups"), "Items")
    for group_name, description, prefix in (
            ("Skin files", "Skin, media, logos and BasicHome layouts", SKIN_DEST),
            ("Fonts and plugin DLLs", "Mustayaluca fonts, MustayalucaEditor, SkinTranslations, WebBrowser", None)):
        group = ET.SubElement(items, "GroupItem", Name=group_name)
        ET.SubElement(group, "DisplayName").text = group_name
        ET.SubElement(group, "DefaulChecked").text = "true"
        ET.SubElement(group, "Description").text = description
        file_items = ET.SubElement(ET.SubElement(group, "Files"), "Items")
        for local, destination in files:
            if prefix and not destination.startswith(prefix):
                continue
            if prefix is None and destination.startswith(SKIN_DEST):
                continue
            name = os.path.basename(local)
            item = ET.SubElement(file_items, "FileItem",
                                 InstallType="CopyFile", SystemFile="false", Modified="true")
            if name.lower() in X86_ONLY:
                item.set("Condition", "PlatformTarget_x86")
            ET.SubElement(item, "Param1")
            ET.SubElement(item, "UpdateOption").text = (
                "NeverOverwrite" if name.lower() in ("skinsettings.xml", "mustayaluca.settings.xml")
                else "AlwaysOverwrite")
            ET.SubElement(item, "LocalFileName").text = local
            uid = uuid.uuid5(NS, local)
            ET.SubElement(item, "ZipFileName").text = "Installer{CopyFile}\\{%s}-%s" % (uid, name)
            ET.SubElement(item, "DestinationFilename").text = destination

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
    print("%d payload entries -> %s" % (len(files), OUT))


if __name__ == "__main__":
    main()
