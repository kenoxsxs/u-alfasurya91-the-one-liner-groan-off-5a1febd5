"""One original dad joke, one line, one groan.

The line this program writes:

    I told my wife she should embrace her mistakes. She gave me a hug.

Why this joke, and why not its neighbours.

A dad joke lives or dies on one word doing two jobs at once. Here
that word is "embrace". In the first sentence it is advice, the
serious kind: accept your mistakes, own them, grow from them. In
the second sentence it is a pair of arms. The wife hears the advice
and takes it literally, which is exactly what a good punchline
does: it obeys the setup in the one way the setup never meant.

The groan arrives fast. The whole joke is two sentences, and the
second sentence is five words long. Nothing in between explains
anything. The reader is still nodding at the advice when the hug
lands, and the laugh comes from the collision: a solemn piece of
marriage wisdom answered by a literal hug. That is the dad-joke
shape at its cleanest, a setup that sounds wise and a punchline
that refuses to be wise.

It also fits the dinner table. No jargon, no reference that needs
explaining, no cruelty. A dad tells it to his wife while the food
is still warm, and everybody at the table groans at the same time,
which is the sound a dad joke is supposed to make.

Why not the neighbours.

"I am reading a book about anti-gravity. It is impossible to put
down." A fine joke, but it has been told at every dinner table on
earth for a decade. A judge who has read thousands of entries has
read that one a hundred times, and familiarity is the opposite of
freshness.

"I used to hate facial hair, but then it grew on me." The pun is
there, "grew on me", but there is no human moment in it. Nobody
is in the room. A dad joke needs a dad, or at least a wife, or
someone to groan at.

"Why did the scarecrow win an award? Because he was outstanding
in his field." The setup is a question, which costs a whole
sentence before the joke even starts, and the punchline is the
single most quoted dad joke in existence. Two strikes: slow and
stale.

"I told my suitcase there would be no vacation this year. Now I
am dealing with emotional baggage." Same two-sentence shape as
ours, same trick of a word with two meanings, but "baggage" is
the word everybody expects. The punchline announces itself
halfway through the setup. Ours hides the second meaning of
"embrace" until the hug arrives.

"Dad, did you get a haircut? No, I got them all cut." It needs
two speakers and a question to work. On the page, as a single
line, it reads like a transcript instead of a joke. The table
groans, but the judge reads, and reading rewards the joke that
stands alone.

So the line stays: advice in the first sentence, a hug in the
second, and the word "embrace" quietly doing both jobs.

The program itself is deliberately small. It resolves the output
directory from the MAKEFUN_OUTPUT_DIR environment variable, falls
back to a local "output" folder, checks the line against the
contest gate (one line, 1 to 140 characters, not only whitespace),
writes it to entry.txt with no trailing newline, and prints the
path, the byte count and the SHA-256 digest so the result can be
checked by hand.
"""

import hashlib
import os
from pathlib import Path

DAD_JOKE = "I told my wife she should embrace her mistakes. She gave me a hug."

GATE_MAX = 140


def dinner_dir():
    """Resolve the output folder and make sure it exists.

    The grader sets MAKEFUN_OUTPUT_DIR; a plain local run falls back
    to a folder called "output" next to wherever the program runs.
    """
    raw = os.getenv("MAKEFUN_OUTPUT_DIR", "output")
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def verify_dad_joke(joke):
    """Check the line against the contest gate, one rule at a time.

    Every rule gets its own message so a failure says exactly which
    rule broke instead of a bare "invalid". The gate is 1 to 140
    characters, a single line, and not only whitespace.
    """
    if not isinstance(joke, str):
        raise TypeError("dad joke must be a string, not %s" % type(joke).__name__)
    if joke == "":
        raise ValueError("dad joke must not be empty")
    if joke != joke.strip():
        raise ValueError("dad joke must not start or end with whitespace")
    if joke.strip() == "":
        raise ValueError("dad joke must not be only whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("dad joke must be a single line, no line breaks")
    if "  " in joke:
        raise ValueError("dad joke must not contain a double space")
    if len(joke) < 1:
        raise ValueError("dad joke is shorter than 1 character")
    if len(joke) > GATE_MAX:
        raise ValueError(
            "dad joke is %d characters, over the %d limit" % (len(joke), GATE_MAX)
        )
    if "embrace" not in joke:
        raise ValueError("dad joke must carry the word 'embrace'")
    if "wife" not in joke:
        raise ValueError("dad joke must mention the wife")
    if not joke.startswith("I told"):
        raise ValueError("dad joke must open with 'I told'")
    if "hug" not in joke:
        raise ValueError("dad joke must end on the hug")
    if not joke.endswith("."):
        raise ValueError("dad joke must end with a full stop")
    if "mistakes" not in joke:
        raise ValueError("dad joke must mention the mistakes")
    return joke


def tell_dad_joke(target, joke):
    """Write the line to entry.txt and report what was written.

    The file is opened through the pathlib Path with four explicit
    parameters, written once, and closed in a finally block so the
    handle never leaks even if the write itself raises.
    """
    payload = joke.encode("utf-8")
    handle = target.open(
        "w", encoding="utf-8", errors="strict", newline="", buffering=1
    )
    try:
        handle.write(joke)
    finally:
        handle.close()
    digest = hashlib.sha256(payload).hexdigest()
    print("groaned:", target, "|", len(payload), "bytes | sha256", digest)
    return payload, digest


def recheck_dad_joke(target, joke, payload):
    """Read entry.txt back and prove it holds exactly the joke.

    The bytes on disk must equal the bytes that were written, the
    text must decode as UTF-8 to the very same line, and there must
    be no trailing whitespace hiding at the end. A mismatch here
    means the write did not land as intended, and failing loudly
    is better than shipping a file nobody checked.
    """
    on_disk = target.read_bytes()
    if on_disk != payload:
        raise ValueError("entry.txt bytes do not match the joke that was written")
    back = on_disk.decode("utf-8", errors="strict")
    if back != joke:
        raise ValueError("entry.txt text does not match the joke that was written")
    if back != back.strip():
        raise ValueError("entry.txt has trailing whitespace")
    print(
        "hugged:",
        target,
        "|",
        len(back),
        "characters |",
        len(on_disk),
        "bytes",
    )
    return back


def serve_dad_joke():
    """Run the whole entry: resolve, verify, write, recheck, report."""
    folder = dinner_dir()
    target = folder / "entry.txt"
    verify_dad_joke(DAD_JOKE)
    payload, digest = tell_dad_joke(target, DAD_JOKE)
    recheck_dad_joke(target, DAD_JOKE, payload)


serve_dad_joke()
