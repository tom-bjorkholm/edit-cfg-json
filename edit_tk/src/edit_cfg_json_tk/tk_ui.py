#! /usr/bin/env python3
"""What this package registers about itself, so that it can be chosen.

A program that opens the editor its machine can run finds this through the
`edit_cfg_json.ui` entry point group, and it is the whole of what this package
says about itself: what `--ui` calls it, how good an editor it is where a
machine can run more than one, whether it can run at all here, and how one of
its backends is made.

**Tkinter being importable is not the question**, and that is what this module
is really about: Tkinter comes with Python on the machines this library
supports, while the window it opens needs a display that a plain remote shell,
a build job and a machine with no graphical session all lack. So the question
is asked of Tk itself rather than of the import, by building a Tk and throwing
it away.

**It is asked in a process of its own**, which is the one decision here worth
writing down. A Tk that this process built and destroyed would be the first of
two in the process that goes on to open the editor, and a failed one leaves
Tcl state behind that has crashed the next Tk in this repository's own tests.
`edit_cfg_json_tk.tk_child` asks a child process instead, which takes
everything it made with it, and remembers the answer.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from edit_cfg_json import UiBackend
from edit_cfg_json_tk.tk_child import child_tk_level
from edit_cfg_json_tk.tk_panel import TkEditor

TK_PRIORITY = 10
"""How good an editor this is where the machine can run more than one.

It is the highest of the user interfaces this repository ships, because a
window is what a user of a machine with a display expects to be given: it
resizes, it scrolls with the pointer, and it is reached by whoever started the
program from somewhere that is not a terminal at all.
"""

HOME_SETTINGS = '.edit-cfg-json-tk.cfg'
"""File of the home folder that this user interface reads its settings from.

It is looked for before the file that every program of this library reads, so
that a user whose window and terminal editors want different answers writes
this one and a user who wants one answer writes only the shared file. It
belongs to the user interface and not to the program, so a session in this
editor reads it whichever program opened that session.
"""


def tk_can_run() -> bool:
    """Return whether a Tk window can be opened on this machine.

    The answer is worked out once, by `tk_child.child_tk_level`, and
    remembered afterwards. Asking is starting a Python, so a program that asks
    every installed user interface what it can do would otherwise pay for it
    more than once.

    Returns:
        Whether the child process built a Tk and destroyed it again.
    """
    return child_tk_level() is not None


TK_UI = UiBackend(ui_name='tk', priority=TK_PRIORITY, backend=TkEditor,
                  can_run=tk_can_run, home_settings=HOME_SETTINGS)
"""What this package registers in the `edit_cfg_json.ui` entry point group."""
