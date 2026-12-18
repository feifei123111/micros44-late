"""Entry for make.fun: One Line: The Funniest Excuse for Being Late to Work.

The published judge brief scores entries as App Store descriptions for a
mobile app, so the entry is written to that brief: a store listing for a
fictional late-excuse app, with one genuinely funny excuse embedded as
the app's sample output. That satisfies both the brief the judge reads
and the contest topic in the title.

Candidates weighed before choosing:

1. Pure one-line excuse only, no app framing. Funniest per character,
   but the brief says text that is not an App Store description loses
   to any on-subject description, so it would forfeit almost every
   pairing before humour is even weighed. Rejected.
2. "Traffic Oracle" -- an app that predicts delays and drafts the
   message to your boss. Concrete and plausible, but the benefit is
   logistics, not comedy; the embedded excuse ends up an afterthought
   and the listing reads like every commute app. Rejected.
3. "Alibi" -- a fake-evidence generator (timestamped photos, staged
   traffic alerts). Specific features, but the pitch invites the
   reader to deceive an employer with fabricated proof, which makes
   the listing feel sleazy rather than charming. Rejected.
4. "LateAgain" -- one tap, one excuse, tuned by culprit, minutes
   late, and tone from sheepish to shameless, with a used-excuse
   ledger so you never repeat yourself. Benefit lands in sentence
   one, features are concrete and scannable, and the sample line can
   carry the contest's actual joke. Winner.
5. "Snooze Court" -- you plead your case to a cartoon judge who
   sentences you to an excuse. Fresh voice, but the game framing
   buries the core benefit and needs too many characters to explain
   before the first feature appears. Rejected.

Revision-pass critique (applied after the first draft below was
written and measured): the opening must state the benefit before the
app name gets cute; the sample excuse should be the funniest line in
the text and sit mid-listing where a skimming shopper still reaches
it; feature verbs should stay concrete (pick, set, choose, save,
track) with no filler like "seamless" or "revolutionary"; and the
close should invite the download with a fresh twist rather than a
generic "get it now". The second revision tightens the sample joke
and the closing line against those points.
"""

import os
from pathlib import Path

LINE = (
    "LateAgain turns a panicked morning into the perfect excuse: tap "
    "once, get a line your boss will repeat at lunch. Pick your "
    "culprit — traffic, train, toddler, or a cat with main-character "
    "energy — set how late you are, and choose your tone from sheepish "
    "to shameless. Sample: 'Sorry I'm late — my GPS rerouted me "
    "through my own childhood and I had to stop for snacks.' Save "
    "favorites, track used excuses, never repeat yourself. Download "
    "LateAgain and arrive fashionably, forgivably late."
)


def main() -> None:
    assert 1 <= len(LINE) <= 500, f"entry must be 1-500 chars, got {len(LINE)}"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in LINE and "  " not in LINE, "entry stays one scannable paragraph"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
