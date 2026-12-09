from pathlib import Path
import xml.etree.ElementTree as ET

manifest = Path("android/app/src/main/AndroidManifest.xml")
tree = ET.parse(manifest)
root = tree.getroot()
android = "{http://schemas.android.com/apk/res/android}"

# IPTV playlists may contain HTTP URLs. Android 9+ blocks cleartext traffic by default.
root.set(android + "usesCleartextTraffic", "true")

# Ensure network access is declared.
has_internet = any(
    item.tag == "uses-permission" and item.get(android + "name") == "android.permission.INTERNET"
    for item in root
)
if not has_internet:
    permission = ET.Element("uses-permission")
    permission.set(android + "name", "android.permission.INTERNET")
    root.insert(0, permission)

# Touchscreen must not be mandatory: Android TV remotes are supported without touch.
has_touch_feature = any(
    item.tag == "uses-feature" and item.get(android + "name") == "android.hardware.touchscreen"
    for item in root
)
if not has_touch_feature:
    feature = ET.Element("uses-feature")
    feature.set(android + "name", "android.hardware.touchscreen")
    feature.set(android + "required", "false")
    root.insert(0, feature)

# Make the launcher activity discoverable by Android TV launchers too.
application = root.find("application")
if application is not None:
    for activity in application.findall("activity"):
        for intent_filter in activity.findall("intent-filter"):
            categories = [
                category.get(android + "name")
                for category in intent_filter.findall("category")
            ]
            if "android.intent.category.LAUNCHER" in categories:
                if "android.intent.category.LEANBACK_LAUNCHER" not in categories:
                    category = ET.SubElement(intent_filter, "category")
                    category.set(android + "name", "android.intent.category.LEANBACK_LAUNCHER")

tree.write(manifest, encoding="utf-8", xml_declaration=True)
