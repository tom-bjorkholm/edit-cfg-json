#! /usr/bin/env python3
"""Detect a Tk too old for the operating system, and warn the user.

macOS 27 changed a behaviour in a way that makes Tk older than 9.0.5 randomly
hang in menus and in some button presses, and sometimes when it first shows a
window after the computer has started. Tk comes with the Python installation,
so the cure is to install a newer Python. It is the version of Tk that counts
and not the one of Tcl, which differs: Tcl 9.0.4 often comes with Tk 9.0.5.

`bad_tk_version_for_os` tells whether the Tk in use is too old for the
operating system, and `warn_if_bad_tk_version` tells the user so, once per
process. Every way of opening this editor calls the latter with a widget it
already has, and any other program using Tkinter can call either.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from tkinter import messagebox
from typing import Optional
import platform
import re
import sys
import threading
import tkinter
from edit_cfg_json_tk.tk_child import child_pop_up, child_tk_level

FIRST_DARWIN_OF_MACOS_27 = (26,)
"""Darwin kernel release of macOS 27, the first system needing a newer Tk."""

MIN_TK_ON_MACOS_27 = (9, 0, 5)
"""Oldest Tk patch level that works reliably on macOS 27 and later."""

OLD_TK_TITLE = 'Tk version too old'
"""Title of the pop-up that warns about a Tk too old for the system."""

_REPORTED = threading.Event()
"""Set once the user has been warned, since once per process is enough."""


def bad_tk_version_for_os(widget: Optional[tkinter.Misc] = None) -> bool:
    """Return whether the Tk in use is too old for the operating system.

    Only macOS 27 and later needs a minimum Tk version, 9.0.5. On any other
    system this returns False without loading Tk.

    The exact Tk version is only known once Tk is loaded, so give any widget
    when the program already has one. Without a widget a child process builds
    a Tk to read the version, so that no Tk is built and destroyed in this
    process; the answer of the child is remembered. When no display can be
    opened, Tk shows no window that could hang, and False is returned.

    Args:
        widget: Any widget of the Tk to check, or None.

    Returns:
        Whether the Tk in use is too old for the operating system.
    """
    return _old_tk_level(widget) is not None


def warn_if_bad_tk_version(widget: Optional[tkinter.Misc] = None, *,
                           pop_up: bool = True) -> bool:
    """Warn the user, once per process, when Tk is too old for the system.

    The warning goes to stderr first, since a Tk that may hang cannot be
    trusted to show it, and then, when pop_up is True, to a warning pop-up
    over widget. Without a widget the pop-up is shown by a child process, for
    the same reason as in `bad_tk_version_for_os`. Later calls only return the
    answer. A test suite passes pop_up=False so the warning cannot block it.

    Args:
        widget: Any widget of the Tk to check, also the parent of the pop-up,
            or None; see `bad_tk_version_for_os`.
        pop_up: Whether to show the warning in a pop-up after stderr.

    Returns:
        Whether the Tk in use is too old for the operating system.
    """
    level = _old_tk_level(widget)
    if level is not None and not _REPORTED.is_set():
        _REPORTED.set()
        _report_old_tk(_old_tk_message(level), widget, pop_up)
    return level is not None


def _old_tk_level(widget: Optional[tkinter.Misc]) -> Optional[str]:
    """Return the Tk patch level if too old for the system, else None."""
    if not _is_macos_27_or_later():
        return None
    level = _tk_patch_level(widget)
    if level is None or _numbers(level) >= MIN_TK_ON_MACOS_27:
        return None
    return level


def _is_macos_27_or_later() -> bool:
    """Return whether this is macOS 27 or later.

    The Darwin kernel version is used rather than `platform.mac_ver()`, since
    macOS tells a program built with an older SDK an older compatibility
    version of itself, but never fakes the kernel version.
    """
    return (sys.platform == 'darwin' and
            _numbers(platform.release()) >= FIRST_DARWIN_OF_MACOS_27)


def _tk_patch_level(widget: Optional[tkinter.Misc]) -> Optional[str]:
    """Return the Tk patch level of widget, or None for no display."""
    if widget is None:
        return child_tk_level()
    return str(widget.getvar('tk_patchLevel'))


def _numbers(version: str) -> tuple[int, ...]:
    """Return the numbers of a version, so that '9.0b3' gives (9, 0, 3).

    A beta release of 9.0 thus compares as older than 9.0.5, as it is, and a
    version with no numbers at all as older than any other.
    """
    return tuple(int(number) for number in re.findall(r'\d+', version))


def _old_tk_message(level: str) -> str:
    """Return the warning to the user about Tk of that patch level."""
    minimum = '.'.join(str(number) for number in MIN_TK_ON_MACOS_27)
    return (f'This program uses Tk {level}, which is likely to hang on this '
            f'version of macOS. Tk {minimum} or newer is needed. Tk comes '
            'with Python, so install a newer Python, for example from '
            'python.org, to get a newer Tk.')


def _report_old_tk(message: str, widget: Optional[tkinter.Misc],
                   pop_up: bool) -> None:
    """Write message to stderr, and then show it in a pop-up if asked."""
    print(message, file=sys.stderr, flush=True)
    if not pop_up:
        return
    if widget is None:
        child_pop_up(OLD_TK_TITLE, message)
    else:
        messagebox.showwarning(OLD_TK_TITLE, message, parent=widget)
