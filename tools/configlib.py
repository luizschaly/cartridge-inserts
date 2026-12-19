"""Read and write a product's config.json, whose versions may inherit from another version.

A version entry with "inherits": "<version>" lists, for each caliber, only what differs from the same caliber of that
version: each key given replaces the inherited one, and a key set to null is removed. Keys of the version itself
(title, stacking, …) are not inherited. The viewer resolves inheritance the same way (normalise() in viewer.html).

    from configlib import load, compact
    cfg = load(path)                      # every version resolved: full caliber entries
    entry["calibers"] = compact(cfg, "v8", calibers)   # store a new version as differences from v8
"""
import copy
import json
from pathlib import Path


def resolve(cfg):
    """Return cfg with every inheriting version's calibers expanded to full entries."""
    cfg = copy.deepcopy(cfg)
    vers = cfg.get("versions", {})
    done = set()

    def expand(v, seen=()):
        if v in done:
            return
        e = vers[v]
        base = e.get("inherits")
        if base:
            assert base in vers and base not in seen, f"{v} inherits from {base}: missing or circular"
            expand(base, seen + (v,))
            parent = {c["id"]: c for c in vers[base]["calibers"]}
            full = []
            for o in e["calibers"]:
                c = copy.deepcopy(parent.get(o["id"], {}))
                for k, val in o.items():
                    if val is None:
                        c.pop(k, None)
                    else:
                        c[k] = val
                full.append(c)
            e["calibers"] = full
        done.add(v)

    for v in vers:
        expand(v)
    return cfg


def load(path):
    return resolve(json.loads(Path(path).read_text()))


def compact(cfg, base, calibers):
    """The calibers of a new version as differences from version `base` of cfg (resolved or not)."""
    parent = {c["id"]: c for c in resolve(cfg)["versions"][base]["calibers"]}
    out = []
    for c in calibers:
        p = parent.get(c["id"], {})
        d = {"id": c["id"]}
        d.update({k: v for k, v in c.items() if k != "id" and p.get(k) != v})
        d.update({k: None for k in p if k not in c})
        out.append(d)
    return out
