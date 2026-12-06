#!/usr/bin/env python3
"""Smallest Sweetheart: one offline python3.13 companion program.

Reads one JSON case per run and answers with one JSON line:
{"reply": ..., "remember": [...]}. Per the kit, cases arrive as files
(/input/<id>.in -> /output/<id>.out); stdin/stdout is the fallback.
"""
import json
import os
import re
import sys
from pathlib import Path

W = lambda s: re.findall(r"[^\W_]+", s)
N = lambda s: [w for w in W(s) if w != "I" and w[0].isupper()]
M = {"happy": "wonderful", "sad": "hug", "tired": "rest",
     "anxious": "breathe", "angry": "vent", "excited": "woohoo",
     "lonely": "beside", "bored": "game"}


def answer(c):
    g = {w.lower() for w in W(c["message"]) if len(w) > 2}
    U = [x[6:] for x in c["history"] if x[:6] == "user: "]
    R = []
    for x in U:
        if any(w.lower() in g for w in W(x) if len(w) > 2):
            R += [w for w in N(x) if w not in R]
    r = f"oh {c['name']}, {M[c['mood']]}! " + (
        "i remember " + " and ".join(R) + "." if R
        else "i'm here for you.")
    P = [x[11:] for x in c["history"] if x[:11] == "companion: "]
    if P and W(r.lower()) == W(P[-1].lower()):
        r += " truly."
    return {"reply": r,
            "remember": ["name is " + c["name"]] +
            ["mentioned " + w for w in N(c["message"])]}


def main():
    inp, outp = Path("/input"), Path("/output")
    files = sorted(inp.glob("*.in")) if inp.is_dir() else []
    if files:
        outp.mkdir(parents=True, exist_ok=True)
        for f in files:
            c = json.loads(f.read_text(encoding="utf-8"))
            (outp / (f.stem + ".out")).write_text(
                json.dumps(answer(c)) + "\n", encoding="utf-8")
    else:
        print(json.dumps(answer(json.load(sys.stdin))))


if __name__ == "__main__":
    main()
