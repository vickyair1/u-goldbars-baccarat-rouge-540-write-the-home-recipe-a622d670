"""Emit the Amber Rouge 540 home-blend entry for judging.

This little program does two jobs and nothing else. First it sanity-checks
the numbers the recipe itself advertises -- the weighed concentrate, the
final strength once alcohol goes in, and how much oakmoss survives into
the finished spray. Then, only if every check passes, it publishes the
entry text to the path the judge reads.

The wording of ENTRY below is the deliverable. Everything around it --
the named component table, the verification helper, the publishing
helper -- exists purely to prove the recipe's arithmetic before a
single byte reaches disk.
"""

import os


ENTRY = """Amber Rouge 540 - original inspired-by (not commercial), 30.00 g, 20%.
Pell Wall; 0.01 g scale. Concentrate 6.00 g: ambroxan 10% 1.70; Amberwood F .80; Hedione .80; ethyl maltol 10% .70 (sugar); jasmine 10% .40; fir balsam 10% .40; cedarwood .40; Safraleine 10% .30 (saffron); Cetalox 10% .30 (ambergris); Evernyl 10% .20 (oakmoss). Leathery saffron, dry amber; fir/oakmoss dry the sugar.
Water bath (no flame): base (Evernyl, fir, cedar, ambroxan, Cetalox), heart (Amberwood, Hedione, maltol), jasmine/Safraleine last. Rest 7 d.
Dilute: 6.00 g + 24.00 g perfumer's alcohol (96%) = 30.00 g, 20%. Macerate 4 wks dark, shake daily wk 1, weekly after; blotter wks 2, 4: settled when alcohol bite fades into mineral amber-sugar. Cloudy/crystals? Chill, filter, rewarm.
Wear: oakmoss 0.07% (IFRA cap 0.1%). Patch-test 24 h; max 2 sprays, don't rub - nose-blind to you, loud to others. Too sweet: shift .10 g maltol to cedar; too dry: reverse. Flammable, avoid eyes/broken skin. Store upright, dark, 1 yr."""


# Each row pairs a material with the grams the recipe calls for.
# Strong materials arrive pre-diluted to 10%, exactly as ENTRY states.
COMPONENTS = (
    ("ambroxan 10%", 1.70),
    ("Amberwood F", 0.80),
    ("Hedione", 0.80),
    ("ethyl maltol 10%", 0.70),
    ("jasmine 10%", 0.40),
    ("fir balsam 10%", 0.40),
    ("cedarwood", 0.40),
    ("Safraleine 10%", 0.30),
    ("Cetalox 10%", 0.30),
    ("Evernyl 10%", 0.20),
)

CONCENTRATE_G = 6.00
ALCOHOL_G = 24.00
FINISHED_G = 30.00
EVERNYL_G = 0.20
EVERNYL_STRENGTH = 0.10  # the Evernyl row is a 10% dilution


def verify_recipe_numbers():
    """Refuse to publish unless the recipe's own claims hold up."""
    weighed_total = sum(grams for _name, grams in COMPONENTS)
    assert abs(weighed_total - CONCENTRATE_G) < 1e-9, (
        f"component weights add to {weighed_total:.2f} g, "
        f"not the promised {CONCENTRATE_G:.2f} g concentrate"
    )

    strength = CONCENTRATE_G / FINISHED_G
    assert abs(strength - 0.20) < 1e-9, (
        f"6 g in a {FINISHED_G:.2f} g bottle is {strength:.1%}, not 20%"
    )
    assert abs(CONCENTRATE_G + ALCOHOL_G - FINISHED_G) < 1e-9, (
        "concentrate plus alcohol must make the full 30.00 g batch"
    )

    # Oakmoss in the finished spray: 0.20 g of a 10% Evernyl dilution
    # spread through 30.00 g lands near 0.067%, inside the 0.1% ceiling.
    finished_oakmoss_pct = EVERNYL_G * EVERNYL_STRENGTH / FINISHED_G * 100
    assert finished_oakmoss_pct < 0.1, (
        f"finished oakmoss would be {finished_oakmoss_pct:.3f}%, "
        "over the 0.1% IFRA ceiling"
    )

    assert ENTRY.strip(), "refusing to publish a blank entry"
    assert 1 <= len(ENTRY) <= 1000, (
        f"entry runs to {len(ENTRY)} characters; the gate allows 1..1000"
    )


OUTPUT_PATH = "/output/entry.txt"


def publish_entry():
    """Write ENTRY atomically so a half-written file is never judged."""
    os.makedirs("/output", exist_ok=True)
    staging_path = OUTPUT_PATH + ".tmp"
    with open(staging_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Swap the staged file into place in one step.
    os.replace(staging_path, OUTPUT_PATH)


def main():
    verify_recipe_numbers()
    publish_entry()


if __name__ == "__main__":
    main()
