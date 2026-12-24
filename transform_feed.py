#!/usr/bin/env python3
import urllib.request
import xml.etree.ElementTree as ET

SRC = "https://muse.ai/podcasts/feed/1299255309944093/97081b94-89e5-4eb6-acf4-dd9e057adfd4"
BASE = "https://duang0615.github.io/cb-podcast"
COVER = BASE + "/cover-v2.jpg"
IT = "http://www.itunes.com/dtds/podcast-1.0.dtd"
ATOM = "http://www.w3.org/2005/Atom"
ET.register_namespace("itunes", IT)
ET.register_namespace("atom", ATOM)

req = urllib.request.Request(SRC, headers={"User-Agent": "cb-podcast-feed/1.0"})
root = ET.fromstring(urllib.request.urlopen(req, timeout=60).read())
ch = root.find("channel")

def set_text(parent, tag, text):
    el = parent.find(tag)
    if el is None:
        el = ET.SubElement(parent, tag)
    el.text = text
    return el

set_text(ch, "title", "可轉債鄧哥")
set_text(ch, "link", BASE + "/")
set_text(ch, "description", "每日熱門可轉債分析：挑一檔最熱門的可轉債，講為什麼熱、誰在買誰在賣、溢價背後是主力布局還是散戶追價、風險在哪、明天看什麼。市場討論，非投資建議。")
set_text(ch, "language", "zh-tw")
set_text(ch, "{" + IT + "}author", "麥可鄧（鄧哥）")
set_text(ch, "{" + IT + "}explicit", "false")
set_text(ch, "{" + IT + "}type", "episodic")
atom = ch.find("{" + ATOM + "}link")
if atom is None:
    atom = ET.SubElement(ch, "{" + ATOM + "}link")
atom.set("href", BASE + "/feed.xml")
atom.set("rel", "self")
atom.set("type", "application/rss+xml")
img = ch.find("{" + IT + "}image")
if img is None:
    img = ET.SubElement(ch, "{" + IT + "}image")
img.set("href", COVER)
image = ch.find("image")
if image is None:
    image = ET.SubElement(ch, "image")
set_text(image, "url", COVER)
set_text(image, "title", "可轉債鄧哥")
set_text(image, "link", BASE + "/")
for cat in ch.findall("{" + IT + "}category"):
    ch.remove(cat)
cat = ET.SubElement(ch, "{" + IT + "}category")
cat.set("text", "Business")
sub = ET.SubElement(cat, "{" + IT + "}category")
sub.set("text", "Investing")
owner = ch.find("{" + IT + "}owner")
if owner is None:
    owner = ET.SubElement(ch, "{" + IT + "}owner")
set_text(owner, "{" + IT + "}name", "麥可鄧（鄧哥）")
for item in ch.findall("item"):
    iimg = item.find("{" + IT + "}image")
    if iimg is None:
        iimg = ET.SubElement(item, "{" + IT + "}image")
    iimg.set("href", COVER)
    set_text(item, "{" + IT + "}explicit", "false")

ET.ElementTree(root).write("feed.xml", encoding="UTF-8", xml_declaration=True)
print("feed.xml rewritten:", len(ch.findall("item")), "episodes")
