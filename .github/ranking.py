"""Lets through a ranking, and nothing else: reads it, checks every field and writes only the ones the page uses."""
import datetime, json, re, sys

CLASS = re.compile(r"[a-z_]{1,32}")
NAME = re.compile(r"[A-Za-z0-9_]{1,24}")


def ranked(c, by, most):
    if not (NAME.fullmatch(c["name"]) and CLASS.fullmatch(c["class"]) and type(c[by]) is int and 1 <= c[by] <= most):
        raise ValueError("a character that is none")
    return {"name": c["name"], "class": c["class"], by: c[by]}


def lists(of, by, most):
    if "all" not in of or len(of) > 20 or any(len(v) > 100 or not CLASS.fullmatch(k) for k, v in of.items()):
        raise ValueError("lists that are not as they should")
    return {k: [ranked(c, by, most) for c in v] for k, v in of.items()}


try:
    r = json.load(sys.stdin)
    updated = datetime.datetime.strptime(r["updated"], "%Y-%m-%dT%H:%M:%SZ")
    out = {"updated": f"{updated.isoformat()}Z", "level": lists(r["level"], "level", 1000), "playtime": lists(r["playtime"], "minutes", 2**31 // 60)}
except (ValueError, KeyError, TypeError, AttributeError) as e:
    sys.exit(f"not a ranking: {type(e).__name__}")
json.dump(out, sys.stdout, separators=(",", ":"))
