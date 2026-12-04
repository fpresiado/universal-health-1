"""Run in a full local clone on a clean migration branch. No push or deletion."""
import subprocess
import json
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args]).decode().strip()

def main():
    if git("status", "--porcelain"):
        raise SystemExit("Working tree must be clean")
    if not git("branch", "--show-current").startswith("future/"):
        raise SystemExit("Use a dedicated future/ migration branch")
    sources = {"womens-health":"46d24c2a3d9ad1bc96882ca77e1809aabcf3f0bf","pediatric-health":"5ca8ade7d3efffe66f81c5459038bd8d7c104967"}
    manifest = {}
    for name, sha in sources.items():
        prefix = "legacy/" + name
        if Path(prefix).exists() or git("ls-tree", "HEAD", prefix):
            raise SystemExit("Destination exists: " + prefix)
        manifest[name] = {"commit":git("rev-parse",sha),"tree":git("rev-parse",sha+"^{tree}"),"destination":prefix}
    for entry in manifest.values():
        subprocess.check_call(["git","read-tree","--prefix="+entry["destination"]+"/","-u",entry["tree"]])
    tree = git("write-tree")
    for entry in manifest.values():
        if git("rev-parse",tree+":"+entry["destination"]) != entry["tree"]:
            raise SystemExit("Tree mismatch; do not commit")
    Path("governance/legacy-manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    subprocess.check_call(["git","add","governance/legacy-manifest.json"])
    print("Verified staged subtree hashes. Review staged changes before committing. Original branches unchanged.")

if __name__ == "__main__":
    main()
