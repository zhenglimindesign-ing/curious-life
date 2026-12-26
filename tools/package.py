"""Build shareable archives and the local setup guide. Needs Python 3.10+."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PR = ROOT / "plugins"
DIST = ROOT / "dist"
TIMES = {"evening-letter":"daily at 20:00", "long-view":"Sunday at 19:00",
         "personal-english":"daily at 08:00", "open-door":"Tuesday at 10:00",
         "weekend-discovery":"Thursday at 10:00", "technical-depth":"Friday at 16:00",
         "search-audit":"Saturday at 10:00", "team-scout":"Monday at 09:00",
         "role-scan":"Wednesday at 09:00"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def zipped(entries):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as z:
        for name, data in sorted(entries.items()):
            z.writestr(zipfile.ZipInfo(name), data)
    with zipfile.ZipFile(stream) as z:
        require(z.testzip() is None, "Corrupt archive")
        require(sorted(z.namelist()) == sorted(entries), "Unexpected archive members")
        for path, value in entries.items():
            require(z.read(path) == value, path)
    return stream.getvalue()


def build():
    market = read(ROOT / ".agents/plugins/marketplace.json")
    entry, = market["plugins"]
    name = entry["name"]
    require(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", name), name)
    folder = PR / name
    require(entry["source"] == {"source":"local","path":"./plugins/"+name}, "Marketplace source")
    manifest = read(folder / "plugin.json")
    require(name == manifest["name"], "Plugin identifier")
    require(manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "Schema")
    version = manifest["version"]
    title = manifest["extensions"]["com.openai"]["interface"]["displayName"]
    catalog = read(ROOT / "catalog.json")
    ids = [x["id"] for x in catalog]
    require(len(set(ids)) == len(ids), "Duplicate card")
    require(set(ids) == {p.name for p in (folder/"skills").iterdir() if p.is_dir()}, "Skill list")
    require({row["id"] for row in catalog if row["routine"]} ==
            {p.stem for p in (ROOT/"routines").glob("*.md")}, "Routine list")
    files = {"plugin.json": (folder/"plugin.json").read_bytes()}
    output = {}
    for row in catalog:
        key = row["id"]
        require(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", key) and len(key) <= 64, key)
        sf = folder / "skills" / key
        text = (sf/"SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"^---\nname: ([a-z0-9-]+)\ndescription: (.+?)\n---\n", text)
        require(match and match[1] == key and 1 <= len(match[2]) <= 1024, "Frontmatter "+key)
        single = {}
        for allowed in ("SKILL.md","agents/openai.yaml"):
            src = sf / allowed
            if src.exists():
                path = key+"/"+allowed
                single[path] = files["skills/"+path] = src.read_bytes()
        output[key+".zip"] = zipped(single)
        if row["routine"]:
            prompt = (ROOT/"routines"/(key+".md")).read_text(encoding="utf-8")
            row["once"], row["repeat"] = re.findall(r"```text\n(.*?)\n```", prompt, re.S)
            row["when"] = TIMES[key]
        else:
            row["once"] = row["ask"] + " Do this once, without scheduling anything."
    contents = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
    require(not any(p.is_symlink() for p in folder.rglob("*")), "Unexpected symlink")
    require(contents == set(files), "Review unexpected plugin files")
    output[name+".zip"] = zipped(files)
    template = (ROOT/"tools"/"starter.template.html").read_text(encoding="utf-8")
    career = name == "curious-career"
    replacements = {"TITLE":title, "VERSION":version, "ACCENT":"#79472e" if career else "#23594c",
                    "WASH":"#f3e6d6" if career else "#e1ece5",
                    "LEAD":("Start with a question about your search. A title is only one clue." if career else
                            "What happens to a good conversation after you close the chat?"),
                    "ITEMS":json.dumps(catalog,ensure_ascii=False).replace("<",r"\u003c")}
    for tag, value in replacements.items():
        template = template.replace("@@"+tag+"@@", value)
    require("@@" not in template, "Unfilled field")
    output["start.html"] = template.encode()
    output["SHA256SUMS"] = "".join(hashlib.sha256(v).hexdigest()+"  "+k+"\n" for k,v in sorted(output.items())).encode()
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check distributed files without writing")
    args = parser.parse_args()
    results = build()
    if not args.check:
        DIST.mkdir(exist_ok=True)
        for filename, payload in results.items():
            (DIST/filename).write_bytes(payload)
    require(set(p.name for p in DIST.iterdir()) == set(results), "Unexpected output files")
    for filename, payload in results.items():
        require((DIST/filename).read_bytes() == payload, "Stale output: "+filename)
    print("OK:", len(results)-3, "individual skills, plugin, offline guide and checksums")
