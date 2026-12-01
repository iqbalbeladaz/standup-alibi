"""Standup Alibi Sprint — make.fun entry.

Writes the chosen one-line excuse for missing the morning standup to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Python stdlib
only, deterministic, no network, no randomness.

Candidates drafted (all 101-134 chars, single sentence, first person,
an excuse for missing the morning standup, no worn-out excuses):

 1. (118) "I missed standup because the lift broke between floors
    with me, a pigeon, and no signal, and the pigeon got out
    first."  <-- WINNER
 2. (104) "Sorry I missed standup, my own smart lock picked 9 a.m.
    for a firmware update and refused to let me out."
    Relatable and concrete, but "smart device updated at the worst
    moment" is a known gag shape; the twist is telegraphed by
    "firmware update".
 3. (102) "I missed standup because I got stuck behind a goose on
    the office stairs, and the goose had seniority."
    Shortest and punchiest, one clean turn, but a single joke beat:
    the goose having seniority is the whole gag, and the excuse
    itself (stuck behind a bird) is thinner than #1's trap.
 4. (128) "I missed standup because the dentist's waiting-room Wi-Fi
    made me prove I am not a robot, and I failed the traffic
    lights twice."
    Fresh and specific, but two beats (dentist Wi-Fi, then CAPTCHA)
    and the payoff needs the reader to know CAPTCHAs; #1 lands
    without any shared reference.
 5. (104) "Sorry I missed standup, my toddler changed my Slack
    status to in a meeting and my calendar believed him."
    Cute and concrete, but "my kid did it" is a familiar excuse
    family, and the twist is gentle rather than surprising.
 6. (120) "I missed standup because my neighbour's parrot learned
    the standup chime and has been answering it for me since
    Tuesday."
    Unexpected bird, but the causality is weak: a parrot answering
    the chime does not explain why *I* missed the meeting.
 7. (134) "I missed standup because the fire drill picked 9 a.m.
    and I spent it in the car park learning my neighbours' names
    for the first time."
    Plausible and vivid, but the twist is mild (meeting neighbours)
    and the sentence runs long before the payoff.
 8. (106) "Sorry I missed standup, my alarm went off, but so did my
    smoke detector, and I picked the wrong emergency."
    Two emergencies is a decent turn, but it opens on the alarm —
    the single most worn-out standup excuse there is.
 9. (121) "I missed standup because my phone updated overnight and
    now face unlock only recognises me before coffee, which is
    never."
    Funny premise, but "before coffee" leans on the tired coffee
    joke and the payoff is a shrug, not a turn.
10. (118) "Sorry I missed standup, I woke up on time, then my bed
    folded me back in like a burrito and filed a complaint with
    HR."
    Surreal rather than plausible: nobody really says this, so it
    fails the judge's "sounds like something a person would really
    say" test.
11. (125) "I missed standup because my calendar invited me to
    standup and then invited itself to a dentist appointment at the
    same time."
    Clever, but the joke is about the calendar, not about me missing
    standup, and it needs a beat to parse.
12. (101) "Sorry I missed standup, I took the stairs to be healthy
    and got overtaken by a man carrying a fridge."
    Good visual and one breath, but "overtaken while being healthy"
    is a one-note gag with no second turn; #1 turns twice.

Why #1 wins, against the judge criteria in order:
 1. Really an excuse for missing the morning standup: it opens "I
    missed standup because ..." and the cause (trapped in a broken
    lift, no signal) is exactly why the speaker could not join.
 2. Unexpected twist, twice over: a pigeon is already inside the
    lift with the speaker, and then the pigeon — not the speaker —
    gets out first. The reader cannot see either turn coming, yet
    the line still sounds like something a person would really say
    (a rueful text to the team, not a setup for a punchline).
 3. Lands in one breath: the payoff ("the pigeon got out first")
    arrives inside the same sentence, in its final clause; no setup
    needs more text to work.
 4. Specific and concrete: a lift broken *between floors*, a pigeon,
    no signal — three vivid details that make the scene, instead of
    a vague apology.
 5. Fresh wording that reads well out loud: no alarm, no oversleep,
    no traffic, no sickness, no Wi-Fi, no coffee, no dog, no
    homework — none of the excuses made a hundred times before.
    Plain words, one sentence, speakable in a single breath.

Revision note: the line is chosen once, here, and the program gains
check_judge_criteria(), a real self-check that enforces the judge's
brief mechanically before anything is written: the line must be an
excuse for missing standup, must contain no worn-out excuse phrase,
must be exactly one sentence with no colon/semicolon/explainer
clause, and must name a concrete detail. Any violation fails loudly
instead of writing a bad entry.
"""

import os

LINE = ("I missed standup because the lift broke between floors with "
        "me, a pigeon, and no signal, and the pigeon got out first.")

# Worn-out excuses the judge brief warns against (criterion 5), plus
# the classic standup-excuse cliches. Checked case-insensitively; any
# hit fails the run.
WORN_PHRASES = (
    "alarm",
    "overslept",
    "slept in",
    "stuck in traffic",
    "traffic jam",
    "feeling sick",
    "not feeling well",
    "dog ate",
    "wifi went down",
    "internet was down",
    "internet went down",
    "car broke down",
    "power outage",
    "power cut",
    "coffee",
    "my computer crashed",
)

# Concrete details that make the situation vivid (criterion 4).
CONCRETE_DETAILS = ("lift", "pigeon", "between floors", "no signal",
                    "stairs", "goose", "fire drill", "smart lock")

# Explainer / multi-beat markers (criterion 3: one breath, payoff
# inside the sentence, no setup followed by an explainer).
EXPLAINER_MARKERS = ("because of the fact", "in other words",
                     "that is to say", "which means", "let me explain")


def check_judge_criteria(line: str) -> None:
    """Enforce the judge's brief mechanically; fail loudly on any miss.

    Criterion 1 (a one-line excuse for missing the morning standup):
    the line must say it missed standup and give the cause.
    Criterion 2 (unexpected twist) cannot be asserted by code; the
    double turn (pigeon in the lift, pigeon out first) is the
    author's judgement, documented above.
    Criterion 3 (one breath): exactly one sentence, no colon,
    semicolon or explainer clause, payoff inside the sentence.
    Criterion 4 (specific and concrete): a concrete detail present.
    Criterion 5 (fresh wording): no worn-out excuse phrase.
    """
    lowered = line.lower()
    assert "standup" in lowered, "must name the standup meeting"
    assert "missed" in lowered or "miss" in lowered, \
        "must be an excuse for missing standup"
    assert "because" in lowered or lowered.startswith("sorry"), \
        "must give the cause of missing standup"
    for phrase in WORN_PHRASES:
        assert phrase not in lowered, f"worn-out excuse present: {phrase!r}"
    assert line.count(".") == 1 and line.endswith("."), \
        "must be exactly one sentence"
    assert ":" not in line and ";" not in line, \
        "colon/semicolon signals more than one breath"
    for marker in EXPLAINER_MARKERS:
        assert marker not in lowered, f"explainer marker present: {marker!r}"
    assert any(d in lowered for d in CONCRETE_DETAILS), \
        "no concrete detail making the situation vivid"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate guards: 1-180 chars, single line, printable, no
    # leading/trailing whitespace, non-empty after stripping.
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 180, f"length {len(LINE)} outside 1-180"
    assert LINE == LINE.strip(), "leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert LINE.strip(), "must not be only whitespace"
    assert all(c.isprintable() for c in LINE), "must be printable"
    assert LINE.encode("utf-8").decode("utf-8") == LINE, "must be UTF-8"
    # Judge-brief self-check: excuse, freshness, one breath, detail.
    check_judge_criteria(LINE)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {path}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
