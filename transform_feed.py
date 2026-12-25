#!/usr/bin/env python3
"""Fetch Muse's podcast feed and rewrite channel tags so Apple/Spotify accept it:
zh-tw language, itunes:author, custom cover, category, explicit flag.
Run by GitHub Actions daily; episodes/enclosures pass through unchanged."""
import urllib.request
import xml.etree.ElementTree as ET

SRC = "https://muse.ai/podcasts/feed/1299255309944093/97081b94-89e5-4eb6-acf4-dd9e057adfd4"
BASE = "https://duang0615.github.io/cb-podcast"
COVER = f"{BASE}/cover-v2.jpg"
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
set_text(f"{{{IT}}}author", "麥可鄧（鄧哥）")
set_text(f"{{{IT}}}explicit", "false")
set_text(f"{{{IT}}}type", "episodic")
img = ch.find(f"{{{IT}}}image")
if img is None:
    img = ET.SubElement(ch, f"{{{IT}}}image")
img.set("href", COVER)
for cat in ch.findall(f"{{{IT}}}category"):
    ch.remove(cat)
cat = ET.SubElement(ch, f"{{{IT}}}category"); cat.set("text", "Business")
sub = ET.SubElement(cat, f"{{{IT}}}category"); sub.set("text", "Investing")
owner = ch.find(f"{{{IT}}}owner")
if owner is None:
    owner = ET.SubElement(ch, f"{{{IT}}}owner")
name = owner.find(f"{{{IT}}}name")
if name is None:
    name = ET.SubElement(owner, f"{{{IT}}}name")
name.text = "麥可鄧（鄧哥）"
import re
# 2026-12-25 re-publish: first two episodes originally pointed at muse.ai
# media URLs that return 403 externally, so Apple cached broken playback.
# Give them new GUIDs + fresh pubDates so Apple treats them as new episodes
# (old GUIDs disappear from the feed = old episodes deleted). Keep this map
# permanently; removing it would write the old GUIDs back.
REPUBLISH = {
    "ep-add96da8-2fe0-490c-96ad-c34012d767bd": (
        "ep-add96da8-2fe0-490c-96ad-c34012d767bd-r2",
        "Fri, 25 Dec 2026 02:47:00 +0000",
    ),
    "ep-2c82fc6f-f8b2-4c43-8901-23f42e767adc": (
        "ep-2c82fc6f-f8b2-4c43-8901-23f42e767adc-r2",
        "Fri, 25 Dec 2026 02:46:00 +0000",
    ),
}
for item in ch.findall("item"):
    guid = item.find("guid")
    if guid is not None and (guid.text or "").strip() in REPUBLISH:
        new_guid, new_pub = REPUBLISH[guid.text.strip()]
        guid.text = new_guid
        pub = item.find("pubDate")
        if pub is None:
            pub = ET.SubElement(item, "pubDate")
        pub.text = new_pub
    enc = item.find("enclosure")
    if enc is not None:
        m = re.search(r"(ep-[0-9a-f-]+\.mp3)", enc.get("url", ""))
        if m:
            enc.set("url", f"{BASE}/episodes/{m.group(1)}")
    iimg = item.find(f"{{{IT}}}image")
    if iimg is None:
        iimg = ET.SubElement(item, f"{{{IT}}}image")
    iimg.set("href", COVER)
    ex = item.find(f"{{{IT}}}explicit")
    if ex is None:
        ex = ET.SubElement(item, f"{{{IT}}}explicit")
    ex.text = "false"

ET.ElementTree(root).write("feed.xml", encoding="UTF-8", xml_declaration=True)
print("feed.xml rewritten:", len(ch.findall("item")), "episodes")
