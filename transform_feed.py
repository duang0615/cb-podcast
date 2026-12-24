#!/usr/bin/env python3
import urllib.request
import xml.etree.ElementTree as ET

SRC = "https://muse.ai/podcasts/feed/1299255309944093/97081b94-89e5-4eb6-acf4-dd9e057adfd4"
BASE = "https://duang0615.github.io/cb-podcast"
COVER = BASE + "/cover-v2.jpg"
IT = "http://www.itunes.com/dtds/podcast-1.0.dtd"
ET.register_namespace("itunes", IT)
ET.register_namespace("atom", "http://www.w3.org/2005/Atom")

req = urllib.request.Request(SRC, headers={"User-Agent": "cb-podcast-feed/1.0"})
root = ET.fromstring(urllib.request.urlopen(req, timeout=60).read())
ch = root.find("channel")

def set_text(tag, text):
    el = ch.find(tag)
    if el is None:
        el = ET.SubElement(ch, tag)
    el.text = text
    return el

set_text("title", "可轉債鄧哥")
set_text("link", BASE + "/")
set_text("language", "zh-tw")
set_text("{" + IT + "}author", "麥可鄧（鄧哥）")
set_text("{" + IT + "}explicit", "false")
set_text("{" + IT + "}type", "episodic")
img = ch.find("{" + IT + "}image")
if img is None:
    img = ET.SubElement(ch, "{" + IT + "}image")
img.set("href", COVER)
for cat in ch.findall("{" + IT + "}category"):
    ch.remove(cat)
cat = ET.SubElement(ch, "{" + IT + "}category")
cat.set("text", "Business")
sub = ET.SubElement(cat, "{" + IT + "}category")
sub.set("text", "Investing")
owner = ch.find("{" + IT + "}owner")
if owner is None:
    owner = ET.SubElement(ch, "{" + IT + "}owner")
name = owner.find("{" + IT + "}name")
if name is None:
    name = ET.SubElement(owner, "{" + IT + "}name")
name.text = "麥可鄧（鄧哥）"
for item in ch.findall("item"):
    iimg = item.find("{" + IT + "}image")
    if iimg is None:
        iimg = ET.SubElement(item, "{" + IT + "}image")
    iimg.set("href", COVER)
    ex = item.find("{" + IT + "}explicit")
    if ex is None:
        ex = ET.SubElement(item, "{" + IT + "}explicit")
    ex.text = "false"

ET.ElementTree(root).write("feed.xml", encoding="UTF-8", xml_declaration=True)
print("feed.xml rewritten:", len(ch.findall("item")), "episodes")
