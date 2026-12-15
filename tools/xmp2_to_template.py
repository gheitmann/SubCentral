# -*- coding: utf-8 -*-
"""SubCentral: Release/SubCentral.xmp2 -> packaging/template.xml (MpeIndex-Schema)."""
import copy
import os
import uuid
import xml.etree.ElementTree as ET

ROOT = r"C:\OpenCode\SubCentral"
SRC = os.path.join(ROOT, "Release", "SubCentral.xmp2")
OUT = os.path.join(ROOT, "packaging", "template.xml")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
NS = uuid.UUID("f5a1c2e9-7b34-4d8e-9a51-2c6f0b7d8e19")
EXTRA = ["SubtitleDownloader.dll", "MediaInfo.Wrapper.dll"]

tree = ET.parse(SRC)
root = tree.getroot()
print("Kinder:", [c.tag for c in root])
for tag in ("ProjectSettings", "PluginDependencies", "IsSkin"):
    el = root.find(tag)
    if el is not None:
        root.remove(el)

ver = root.find("GeneralInfo/Version")
for k, v in zip(("Major", "Minor", "Build", "Revision"), (1, 2, 7, 999)):
    e = ver.find(k)
    if e is None:
        e = ET.SubElement(ver, k)
    e.text = str(v)

v = root.find("Version")
if v is not None:
    v.text = "2.0"

for dep in root.findall("./Dependencies/Items/DependencyItem"):
    if (dep.findtext("Type") or "") == "MediaPortal":
        mv = dep.find("MinVersion")
        for k, val in zip(("Major", "Minor", "Build", "Revision"), (1, 4, 0, 0)):
            mv.find(k).text = str(val)
        xv = dep.find("MaxVersion")
        for k in ("Major", "Minor", "Build", "Revision"):
            xv.find(k).text = "*"
        dep.find("WarnOnly").text = "true"

# Abhaengigkeiten (nicht im Original-xmp2 enthalten) in die Plugin-Gruppe aufnehmen
groups = root.find("./Groups/Items")
plugin_group = None
for g in groups.findall("GroupItem"):
    if (g.get("Name") or "").lower() == "plugin":
        plugin_group = g
        break
if plugin_group is None:
    plugin_group = groups.findall("GroupItem")[0]
items = plugin_group.find("./Files/Items")
template_item = copy.deepcopy(items.findall("FileItem")[0])
for name in EXTRA:
    it = copy.deepcopy(template_item)
    it.find("UpdateOption").text = "AlwaysOverwrite"
    it.find("LocalFileName").text = "..\\ExtraDeps\\" + name
    it.find("ZipFileName").text = "Installer{CopyFile}\\{%s}-%s" % (uuid.uuid5(NS, name), name)
    it.find("DestinationFilename").text = "%Plugins%\\Windows\\" + name
    items.append(it)

tree.write(OUT, encoding="utf-8", xml_declaration=True)
print("geschrieben:", OUT, os.path.getsize(OUT))
r2 = ET.parse(OUT).getroot()
print("Gruppen:", [(g.get("Name"), len(g.findall("./Files/Items/FileItem"))) for g in r2.findall("./Groups/Items/GroupItem")])
print("Version:", [c.text for c in r2.find("GeneralInfo/Version")])
