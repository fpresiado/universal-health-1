"""Build deterministic research-only indexes. Never authorizes retrieval."""
import json
import hashlib
import re
import unicodedata
from pathlib import Path
from tools.validate_records import validate

def tokens(text):
    return sorted(set(re.findall(r"[^\W_]+",unicodedata.normalize("NFKC",text).casefold())))

def build(root):
    if validate(root):
        raise ValueError("Invalid records")
    records=[]
    terms={}
    statuses={}
    for path in sorted((root/"records").rglob("*.json")):
        raw=path.read_bytes()
        record=json.loads(raw)
        rid=record["id"]
        statuses[record["status"]]=statuses.get(record["status"],0)+1
        claims=[]
        for claim in record["claims"]:
            cid=claim["id"]
            claims.append({"id":cid,"source_ids":claim["source_ids"],"population":claim["population"],"jurisdiction":claim["jurisdiction"]})
            for token in tokens(record["title"]+" "+claim["text"]):
                terms.setdefault(token,[]).append([rid,cid])
        records.append({"id":rid,"title":record["title"],"path":path.relative_to(root).as_posix(),"sha256":hashlib.sha256(raw).hexdigest(),"status":record["status"],"claims":sorted(claims,key=lambda c:c["id"])})
    return {"scope":"research_only","record_count":len(records),"claim_count":sum(len(r["claims"]) for r in records),"status_counts":statuses,"records":sorted(records,key=lambda r:(r["title"].casefold(),r["id"])),"terms":{k:sorted(v) for k,v in sorted(terms.items())},"coverage_complete":False}

if __name__=="__main__":
    print(json.dumps(build(Path(__file__).resolve().parents[1]),ensure_ascii=False,sort_keys=True,indent=2))
