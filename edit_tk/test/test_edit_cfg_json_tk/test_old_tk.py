#! /usr/bin/env python3
"""Tests for the check of a Tk too old for the operating system.

The system, the Tk patch level and the minimum are faked, so these tests say
the same on every machine. No pop-up is ever really shown: both ways of
showing one are recorded instead.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from dataclasses import dataclass, field
from typing import Optional, cast
from tkinter import messagebox
import platform
import sys
import threading
import tkinter
import pytest
from edit_cfg_json_tk import TkEditorPanel, bad_tk_version_for_os, \
    warn_if_bad_tk_version
from edit_cfg_json_tk import edit as tk_edit
from edit_cfg_json_tk import old_tk
from example.e01_flat_config import FlatConfig
from .stubs import FakeWidget


@dataclass
class PopUps:
    """The pop-ups recorded instead of shown.

    For each pop-up, its parent (None for one shown by a child process) and
    what stderr had been told before it.
    """

    parents: list[Optional[object]] = field(default_factory=list)
    told: list[str] = field(default_factory=list)


def _no_child() -> Optional[str]:
    """Fail the test, since it must not ask a child process for Tk."""
    raise AssertionError('a child process was asked')


def _run_on(monkeypatch: pytest.MonkeyPatch, system: str, darwin: str) -> None:
    """Make the check see that operating system and Darwin release."""
    monkeypatch.setattr(sys, 'platform', system)
    monkeypatch.setattr(platform, 'release', lambda: darwin)


def _fake_level(monkeypatch: pytest.MonkeyPatch, root: tkinter.Tk,
                level: str) -> None:
    """Make root tell the check that it is Tk of that patch level."""
    monkeypatch.setattr(root, 'getvar', lambda name: level)


def _child_level(monkeypatch: pytest.MonkeyPatch,
                 level: Optional[str]) -> None:
    """Make a child process tell the check that patch level, or no Tk."""
    monkeypatch.setattr(old_tk, 'child_tk_level', lambda: level)


@pytest.fixture(name='macos_27')
def fixture_macos_27(monkeypatch: pytest.MonkeyPatch) -> None:
    """Run the test as if on macOS 27, which is Darwin 26."""
    _run_on(monkeypatch, 'darwin', '26.0.0')


@pytest.fixture(autouse=True)
def fresh_process(monkeypatch: pytest.MonkeyPatch) -> None:
    """Let each test warn as if no warning was given in this process."""
    monkeypatch.setattr(old_tk, '_REPORTED', threading.Event())


@pytest.fixture(name='pop_ups')
def fixture_pop_ups(monkeypatch: pytest.MonkeyPatch,
                    capsys: pytest.CaptureFixture[str]) -> PopUps:
    """Record pop-ups, in this process or a child, instead of showing them.

    What stderr had been told before each pop-up is recorded too, and has to
    hold the message of the pop-up, which shows stderr was told first.
    """
    shown = PopUps()

    def record(parent: Optional[object], message: str) -> None:
        """Record the parent of a pop-up and the stderr written before it."""
        told = capsys.readouterr().err
        assert message in told
        shown.parents.append(parent)
        shown.told.append(told)

    def show_here(title: str, message: str, parent: object) -> str:
        """Stand in for messagebox.showwarning."""
        assert title == old_tk.OLD_TK_TITLE
        record(parent, message)
        return 'ok'

    def show_in_child(title: str, message: str) -> None:
        """Stand in for a pop-up shown by a child process."""
        assert title == old_tk.OLD_TK_TITLE
        record(None, message)
    monkeypatch.setattr(messagebox, 'showwarning', show_here)
    monkeypatch.setattr(old_tk, 'child_pop_up', show_in_child)
    return shown


@pytest.mark.parametrize('system, darwin', [('linux', '6.8.0'),
                                            ('win32', '10'),
                                            ('darwin', '25.6.0'),
                                            ('darwin', '')])
def test_os_without_minimum(monkeypatch: pytest.MonkeyPatch, system: str,
                            darwin: str) -> None:
    """Test a system before macOS 27 never has a too old Tk.

    It is answered without asking a child process, so Tk is never loaded. A
    Darwin release with no numbers is not taken for macOS 27.
    """
    _run_on(monkeypatch, system, darwin)
    monkeypatch.setattr(old_tk, 'child_tk_level', _no_child)
    assert not bad_tk_version_for_os()
    assert not warn_if_bad_tk_version()


@pytest.mark.parametrize('darwin', ['26.0.0', '26.4.1', '27.2.0'])
def test_macos_27_or_later(monkeypatch: pytest.MonkeyPatch,
                           root_or_skip: tkinter.Tk, darwin: str) -> None:
    """Test macOS 27 (Darwin 26) and later find Tk 9.0.4 too old."""
    _run_on(monkeypatch, 'darwin', darwin)
    _fake_level(monkeypatch, root_or_skip, '9.0.4')
    assert bad_tk_version_for_os(root_or_skip)


@pytest.mark.usefixtures('macos_27')
@pytest.mark.parametrize('level, too_old', [('8.6.16', True),
                                            ('9.0b3', True),
                                            ('9.0.4', True),
                                            ('9.0.5', False),
                                            ('9.0.10', False),
                                            ('9.1a0', False),
                                            ('10.0', False),
                                            ('', True)])
def test_patch_levels(monkeypatch: pytest.MonkeyPatch,
                      root_or_skip: tkinter.Tk, level: str,
                      too_old: bool) -> None:
    """Test which Tk patch levels are too old for macOS 27.

    A beta release of 9.0 is older than 9.0.5, and a patch level with no
    numbers is taken for too old rather than trusted.
    """
    _fake_level(monkeypatch, root_or_skip, level)
    assert bad_tk_version_for_os(root_or_skip) == too_old


@pytest.mark.usefixtures('macos_27')
@pytest.mark.parametrize('level, too_old', [('9.0.4', True),
                                            ('9.0.5', False),
                                            (None, False)])
def test_level_from_child(monkeypatch: pytest.MonkeyPatch,
                          level: Optional[str], too_old: bool) -> None:
    """Test the check without a widget asks a child process.

    A child that could build no Tk means no display, so no window that could
    hang, and that is not too old.
    """
    _child_level(monkeypatch, level)
    assert bad_tk_version_for_os() == too_old


@pytest.mark.usefixtures('macos_27')
def test_warn_good_tk(monkeypatch: pytest.MonkeyPatch,
                      root_or_skip: tkinter.Tk, pop_ups: PopUps,
                      capsys: pytest.CaptureFixture[str]) -> None:
    """Test a Tk new enough for the system warns nobody."""
    _fake_level(monkeypatch, root_or_skip, '9.0.5')
    assert not warn_if_bad_tk_version(root_or_skip)
    assert not pop_ups.parents
    assert capsys.readouterr().err == ''


@pytest.mark.usefixtures('macos_27')
def test_warn_bad_tk(monkeypatch: pytest.MonkeyPatch, root_or_skip: tkinter.Tk,
                     pop_ups: PopUps,
                     capsys: pytest.CaptureFixture[str]) -> None:
    """Test a too old Tk warns on stderr, then in a pop-up, only once.

    The warning tells the Tk version found, the one needed, and that a newer
    Python brings a newer Tk.
    """
    _fake_level(monkeypatch, root_or_skip, '9.0.4')
    assert warn_if_bad_tk_version(root_or_skip)
    assert warn_if_bad_tk_version(root_or_skip)
    assert pop_ups.parents == [root_or_skip]
    for part in ('Tk 9.0.4', 'Tk 9.0.5 or newer', 'newer Python'):
        assert part in pop_ups.told[0]
    assert capsys.readouterr().err == ''


@pytest.mark.usefixtures('macos_27')
def test_warn_without_pop_up(monkeypatch: pytest.MonkeyPatch,
                             root_or_skip: tkinter.Tk, pop_ups: PopUps,
                             capsys: pytest.CaptureFixture[str]) -> None:
    """Test pop_up=False warns on stderr only, and still only once."""
    _fake_level(monkeypatch, root_or_skip, '9.0.4')
    assert warn_if_bad_tk_version(root_or_skip, pop_up=False)
    assert 'Tk 9.0.4' in capsys.readouterr().err
    assert warn_if_bad_tk_version(root_or_skip)
    assert not pop_ups.parents
    assert capsys.readouterr().err == ''


@pytest.mark.usefixtures('macos_27')
def test_warn_without_widget(monkeypatch: pytest.MonkeyPatch,
                             pop_ups: PopUps) -> None:
    """Test a warning without a widget is shown by a child process.

    So that a program with no Tk yet gets none built in its own process.
    """
    _child_level(monkeypatch, '9.0.4')
    assert warn_if_bad_tk_version()
    assert pop_ups.parents == [None]


@pytest.mark.usefixtures('macos_27')
def test_editor_warns(monkeypatch: pytest.MonkeyPatch,
                      pop_ups: PopUps) -> None:
    """Test the editor that owns its window warns over that window.

    So no further Tk is built only to check its version. `Tk.mainloop` is
    replaced by closing the window at once.
    """
    monkeypatch.setattr(old_tk, 'MIN_TK_ON_MACOS_27', (99,))
    monkeypatch.setattr(tkinter.Tk, 'mainloop', tkinter.Tk.destroy)
    try:
        assert tk_edit(config=FlatConfig()) is None
    except tkinter.TclError:
        pytest.skip('No display available for Tk.')
    assert len(pop_ups.parents) == 1
    assert isinstance(pop_ups.parents[0], tkinter.Tk)


@pytest.mark.usefixtures('macos_27', 'stub_tk')
@pytest.mark.parametrize('use_area', [False, True])
def test_panel_warns(monkeypatch: pytest.MonkeyPatch, pop_ups: PopUps,
                     use_area: bool) -> None:
    """Test a panel warns over the parent or the area it was given."""
    monkeypatch.setattr(old_tk, 'MIN_TK_ON_MACOS_27', (99,))
    given = FakeWidget()
    widget = cast(tkinter.Misc, given)
    if use_area:
        TkEditorPanel(FlatConfig(), area=widget, modal=False)
    else:
        TkEditorPanel(FlatConfig(), parent=widget, modal=False)
    assert pop_ups.parents == [given]
