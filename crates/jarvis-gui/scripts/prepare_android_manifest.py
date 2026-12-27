import xml.etree.ElementTree as ET
from pathlib import Path


ANDROID_NS = "http://schemas.android.com/apk/res/android"
ET.register_namespace("android", ANDROID_NS)

manifest_path = (
    Path(__file__).resolve().parents[1]
    / "gen"
    / "android"
    / "app"
    / "src"
    / "main"
    / "AndroidManifest.xml"
)

if not manifest_path.is_file():
    raise FileNotFoundError(f"Android manifest not found: {manifest_path}")

tree = ET.parse(manifest_path)
root = tree.getroot()


def ensure_element(tag: str, attribute: str, value: str, **attributes: str) -> None:
    if any(element.get(attribute) == value for element in root.findall(tag)):
        return

    element = ET.Element(tag, {f"{{{ANDROID_NS}}}{attribute}": value})
    for name, attribute_value in attributes.items():
        element.set(f"{{{ANDROID_NS}}}{name}", attribute_value)

    application = root.find("application")
    if application is not None:
        root.insert(list(root).index(application), element)
    else:
        root.append(element)


ensure_element("uses-feature", "name", "android.hardware.microphone", required="false")
ensure_element("uses-permission", "name", "android.permission.RECORD_AUDIO")
ensure_element("uses-permission", "name", "android.permission.MODIFY_AUDIO_SETTINGS")

ET.indent(tree, space="    ")
tree.write(manifest_path, encoding="utf-8", xml_declaration=True)
