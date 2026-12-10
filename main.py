import os

ENTRY = """Rouge Ember 540 — inspired-by extrait, 22%. Spine: saffron-jasmine spark, amberwood-ambroxan heart, fir-cedar-sugar-oakmoss base.
Materials (aromachemical supplier; 0.01 g scale): Ambroxan (ambergris) 1.80 g, Amberwood F 1.40 g, Hedione 2.20 g, jasmine abs. 10% 0.60 g, saffron accord 0.40 g, fir balsam 0.90 g, Atlas cedarwood 1.10 g, ethyl maltol 10% (sugar) 1.20 g, low-atranol oakmoss 10% 0.40 g = 10.00 g conc.
Method: dissolve Ambroxan + ethyl maltol warm in 3 g perfumer's alcohol. Add base (cedar, fir, oakmoss), then heart (Amberwood, Hedione), saffron-jasmine last. Rest 48 h.
Dilute: 10 g + 35.5 g alcohol = 45.5 g at 22%. Macerate 5 weeks, shake weekly; blotter-test weeks 2 and 4 — settled when alcohol bite fades and saffron melts into warm amber-sugar.
Wear/store: patch-test 24 h. Max 2 sprays, chest/neck: this style goes nose-blind on you while others still smell it. Too sweet? Add 0.2 g cedar, rest a week. Store upright, cool, dark, away from flame; not on broken skin."""


WEIGHTS_G = [1.80, 1.40, 2.20, 0.60, 0.40, 0.90, 1.10, 1.20, 0.40]


def main():
    # The formula arithmetic is part of the entry's claim: 9 weights = 10.00 g.
    assert abs(sum(WEIGHTS_G) - 10.00) < 1e-9, "weights must sum to 10.00 g"
    # Guard the gate: the entry must stay inside 1..1000 chars, non-blank.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
