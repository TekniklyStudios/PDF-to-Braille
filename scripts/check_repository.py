"""Check this source checkout using only Python's standard library."""

import ast
import base64
import hashlib
import json
import lzma
import re
import sys
import zlib
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
APPLICATION = ROOT / "FlexBraille_Studio.py"
DEMO_BUNDLES = (
    ("_FB_CLASSROOM_EXAMPLE_PAYLOAD", "_FB_CLASSROOM_EXAMPLE_PAYLOAD_SHA256", zlib.decompress),
    ("_FB_GRAPH_EXAMPLE_PAYLOAD", "_FB_GRAPH_EXAMPLE_PAYLOAD_SHA256", lzma.decompress),
    ("_FB_ORDER_EXAMPLE_DATA", "_FB_ORDER_EXAMPLE_SHA256", lzma.decompress),
    ("_FB_ANSWER_EXAMPLE_DATA", "_FB_ANSWER_EXAMPLE_SHA256", lzma.decompress),
)
LOCAL_USER_PATH = re.compile(r"(?:[A-Za-z]:[\\/](?:Users|Documents and Settings)[\\/]|/(?:Users|home)/)")


def source_constants(tree):
    names = {"_FB_SETUP_PACKAGES"}
    names.update(name for bundle in DEMO_BUNDLES for name in bundle[:2])
    constants = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in names:
                    constants[target.id] = ast.literal_eval(node.value)
    missing = names.difference(constants)
    if missing:
        raise ValueError("Missing application declarations: " + ", ".join(sorted(missing)))
    return constants


def check_demo_values(value):
    if isinstance(value, dict):
        for nested in value.values():
            check_demo_values(nested)
    elif isinstance(value, list):
        for nested in value:
            check_demo_values(nested)
    elif isinstance(value, str) and LOCAL_USER_PATH.search(value):
        raise ValueError("A bundled demo contains a local user-directory path.")


def check_links():
    count = 0
    for document in sorted(ROOT.rglob("*.md")):
        if ".git" in document.parts:
            continue
        for target in re.findall(r"\]\(([^\s)]+)\)", document.read_text(encoding="utf-8")):
            parsed = urlsplit(target.strip("<>"))
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            destination = (document.parent / unquote(parsed.path)).resolve()
            if not destination.is_relative_to(ROOT) or not destination.exists():
                raise ValueError("Broken local link in " + str(document.relative_to(ROOT)) + ": " + target)
            count += 1
    return count


def main():
    application_bytes = APPLICATION.read_bytes()
    source = application_bytes.decode("utf-8")
    tree = ast.parse(source, filename=APPLICATION.name)
    compile(tree, APPLICATION.name, "exec")
    constants = source_constants(tree)

    declared_requirements = [package[2] for package in constants["_FB_SETUP_PACKAGES"]]
    requirements = [
        line.strip()
        for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    if requirements != declared_requirements:
        raise ValueError("requirements.txt differs from the application's setup declarations.")

    for payload_name, checksum_name, decompress in DEMO_BUNDLES:
        payload = decompress(base64.b64decode(constants[payload_name], validate=True))
        if hashlib.sha256(payload).hexdigest() != constants[checksum_name]:
            raise ValueError("Demo checksum mismatch: " + payload_name)
        check_demo_values(json.loads(payload))

    publication = json.loads((ROOT / "PUBLICATION.json").read_text(encoding="utf-8"))
    application_sha256 = hashlib.sha256(application_bytes).hexdigest()
    if publication["application_sha256"] != application_sha256:
        raise ValueError("PUBLICATION.json needs the current application hash and validation scope.")

    for path in sorted((ROOT / "scripts").glob("*.py")):
        compile(path.read_text(encoding="utf-8"), str(path.relative_to(ROOT)), "exec")

    links = check_links()
    print("Application syntax passed.")
    print(str(len(requirements)) + " dependency declarations match setup.")
    print(str(len(DEMO_BUNDLES)) + " demo bundles passed checksums and portable-path checks.")
    print("Publication identity matches " + application_sha256[:8] + ".")
    print(str(links) + " local documentation links resolve.")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, SyntaxError, ValueError) as error:
        print("Repository check failed: " + str(error), file=sys.stderr)
        raise SystemExit(1)
