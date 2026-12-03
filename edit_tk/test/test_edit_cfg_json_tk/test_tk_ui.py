#! /usr/bin/env python3
"""Tests for what this package registers about itself.

**No Tk is built in this process by any test here.** Whether one can be built
is asked of a child process, which `test_tk_child` tests; here that answer is
replaced, and what is made of it is said.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from typing import Optional
import pytest
from edit_cfg_json import DUMP_UI, UiBackend, discovered_uis
from edit_cfg_json_tk import TK_UI, TkEditor, tk_can_run
from edit_cfg_json_tk import tk_ui
from edit_cfg_json_tk.tk_ui import HOME_SETTINGS


def test_registration() -> None:
    """Test this package registers the window editor as the best one.

    The priority is the answer to which editor a machine that can run both of
    them is given, and a window is what a user of such a machine expects.
    """
    assert TK_UI.ui_name == 'tk'
    assert TK_UI.priority > DUMP_UI.priority
    assert isinstance(TK_UI.backend(), TkEditor)
    assert TK_UI.interactive
    assert TK_UI.home_settings == HOME_SETTINGS


def test_registration_found() -> None:
    """Test the registration is reached through the entry point group.

    Naming it in `pyproject.toml` is what makes this package discoverable at
    all, and a program that chooses an editor finds it that way and no other.
    """
    found = [one for one in discovered_uis() if one.ui_name == 'tk']
    assert found == [TK_UI]
    assert isinstance(TK_UI, UiBackend)


def test_home_settings_named() -> None:
    """Test the settings file is the one named after the program.

    It belongs to the user interface rather than to the program, so a session
    that the launcher opens in this editor reads the same file as the program
    of this package does.
    """
    assert HOME_SETTINGS == '.edit-cfg-json-tk.cfg'


@pytest.mark.parametrize('level, can_run', [('9.0.5', True),
                                            ('8.6.13', True),
                                            (None, False)])
def test_can_run_is_a_level(monkeypatch: pytest.MonkeyPatch,
                            level: Optional[str], can_run: bool) -> None:
    """Test Tk can run wherever the child process read a patch level.

    A Tk too old for the operating system can run as well: it is warned about
    when the editor opens, and the editor then opens all the same.
    """
    monkeypatch.setattr(tk_ui, 'child_tk_level', lambda: level)
    assert tk_can_run() is can_run
