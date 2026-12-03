#! /usr/bin/env python3
"""What a Tk in a child process tells or shows, so that none is built here.

**A Tk built and destroyed in this process is never harmless.** A failed one
leaves Tcl state behind that has crashed the next Tk in this repository's own
tests, and Tk on macOS gives the first interpreter of a process to AppKit and
remembers it after it is destroyed. A program that goes on to open the editor
would have that throwaway Tk as its first. A child process answers and takes
everything it made with it.

`child_tk_level` is the one question: whether a Tk can be built here at all,
and if so which patch level it is. It is remembered, because the display of a
machine does not appear while one program runs and the child is the expensive
part of asking. `child_pop_up` shows a warning for a program that has no Tk of
its own yet.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from functools import cache
from typing import Optional
import subprocess
import sys

PROBE = ('import tkinter; root = tkinter.Tk(); '
         'print(root.getvar("tk_patchLevel")); root.destroy()')
"""What the child process runs to find the display and the Tk patch level.

Building the Tk is what asks the question, because that is what connects to
the display and what raises where there is none. Nothing is drawn: a window is
mapped when the event loop runs or the window is updated, and this does
neither. The exact patch level is only known once Tk is loaded, which is why
it is read here rather than from `tkinter.TkVersion`.
"""

POP_UP = ('import sys; from tkinter import messagebox; '
          'messagebox.showwarning(sys.argv[1], sys.argv[2])')
"""What the child process runs to show a warning, given title and message."""


@cache
def child_tk_level() -> Optional[str]:
    """Return the Tk patch level a child process reads, or None.

    Returns:
        The patch level, such as '9.0.5', or None when the child could not
        build a Tk, which is what a machine with no display answers, or could
        not be started at all.
    """
    try:
        done = subprocess.run([sys.executable, '-c', PROBE], check=False,
                              capture_output=True, text=True)
    except OSError:
        return None
    return done.stdout.strip() if done.returncode == 0 else None


def child_pop_up(title: str, message: str) -> None:
    """Show a warning pop-up in a child process, and wait until it is closed.

    A child that cannot be started shows nothing, which is why a warning is
    always written to stderr before it is shown here.

    Args:
        title: Title of the pop-up.
        message: What the pop-up says.
    """
    try:
        subprocess.run([sys.executable, '-c', POP_UP, title, message],
                       check=False, capture_output=True)
    except OSError:
        pass
