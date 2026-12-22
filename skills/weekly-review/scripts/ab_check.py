#!/usr/bin/env python3
"""A/B result check. Usage: ab_check.py A:sent=10000,clicks=170 B:sent=10000,clicks=240 [--metric clicks|orders] [--split 50,50]
The first version is the baseline. --selftest runs the built-in checks."""
import math, sys

def p_two(z):
    return math.erfc(abs(z) / math.sqrt(2))

def compare(a, b, key, tests=1):
    """a, b: dicts with 'sent' and key. Returns verdict 'B higher'|'A higher'|'no clear difference'|'not enough data'."""
    na, nb, xa, xb = a["sent"], b["sent"], a[key], b[key]
    if min(na, nb) <= 0 or not (0 <= xa <= na and 0 <= xb <= nb):
        raise ValueError(f"{key} must be between 0 and sent, and sent above 0")
    pa, pb, pool = xa / na, xb / nb, (xa + xb) / (na + nb)
    out = {"rate_a": pa, "rate_b": pb}
    # same floor as iyuda.ca/research/ab-test-significance-calculator: 10 expected per version
    if min(na, nb) * min(pool, 1 - pool) < 10:
        return {**out, "verdict": "not enough data"}
    p = p_two((pb - pa) / math.sqrt(pool * (1 - pool) * (1 / na + 1 / nb)))
    half = 1.96 * math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    out.update(p=p, diff=pb - pa, low=pb - pa - half, high=pb - pa + half)
    out["verdict"] = ("B higher" if pb > pa else "A higher") if p < 0.05 / tests else "no clear difference"
    if pa != pb:  # per version, 80% power, 5% two sided
        out["needed_each"] = math.ceil(16 * pool * (1 - pool) / (pb - pa) ** 2)
    return out

def split_mismatch(sent, split):
    total, share = sum(sent), sum(split)
    chi = sum((n - total * s / share) ** 2 / (total * s / share) for n, s in zip(sent, split))
    return len(sent) == 2 and math.erfc(math.sqrt(chi / 2)) < 0.001

def main(argv):
    metric, split, arms = "clicks", None, []
    it = iter(argv)
    for arg in it:
        if arg == "--metric": metric = next(it)
        elif arg == "--split": split = [float(x) for x in next(it).split(",")]
        else:
            name, _, body = arg.partition(":")
            arms.append((name, {k: int(v) for k, v in (f.split("=") for f in body.split(","))}))
    if len(arms) < 2 or metric not in ("clicks", "orders"):
        sys.exit(__doc__)
    if split_mismatch([d["sent"] for _, d in arms], split or [1] * len(arms)):
        sys.exit("NO VERDICT: version sizes do not match the split. A winner send may be mixed in. Use test-only numbers, or pass the real split with --split.")
    base_name, base = arms[0]
    for name, arm in arms[1:]:
        for key in (metric, "orders" if metric == "clicks" else "clicks", "unsubs", "complaints"):
            if key not in base or key not in arm:
                if key == metric: sys.exit(f"missing {metric} for {base_name} or {name}")
                continue
            r = compare(base, arm, key, len(arms) - 1)
            tag = "DECIDES" if key == metric else "also"
            verdict = r["verdict"].replace("A ", base_name + " ").replace("B ", name + " ")
            line = f"[{tag}] {key}: {base_name} {r['rate_a']:.3%} vs {name} {r['rate_b']:.3%}: {verdict}"
            if "p" in r:
                line += f" (p={r['p']:.4f}, difference {r['low']:+.3%} to {r['high']:+.3%})"
            if r["verdict"] == "no clear difference" and "needed_each" in r:
                line += f"; a gap this size needs about {r['needed_each']:,} per version"
            print(line)

def selftest():
    a = {"sent": 10000, "clicks": 170}
    assert compare(a, {"sent": 10000, "clicks": 240}, "clicks")["verdict"] == "B higher"
    assert compare({"sent": 500, "clicks": 9}, {"sent": 500, "clicks": 15}, "clicks")["verdict"] == "no clear difference"
    assert compare({"sent": 1000, "orders": 1}, {"sent": 1000, "orders": 4}, "orders")["verdict"] == "not enough data"
    assert compare(a, a, "clicks")["p"] == 1
    assert split_mismatch([2500, 17500], [1, 1]) and not split_mismatch([10000, 10040], [1, 1])
    print("ok")

if __name__ == "__main__":
    selftest() if sys.argv[1:] == ["--selftest"] else main(sys.argv[1:])
