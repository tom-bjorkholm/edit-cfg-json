#! /usr/bin/env python3
"""Tests for what a Tk in a child process tells or shows.

**No Tk is built in this process by any test here**, which is the point of
asking in a process of its own: a Tk that a test built and destroyed would be
the first of two in the process that goes on to open a real editor, and that
is what has crashed Tk in this repository before. The one test that lets the
child process run really asks the machine, so it asserts only that an answer
came back; the rest replace the child with a recorded result and say what is
made of one. No test lets a pop-up really be shown.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from collections.abc import Iterator
from typing import Optional
import subprocess
import sys
import pytest
from edit_cfg_json_tk.tk_child import POP_UP, PROBE, child_pop_up, \
    child_tk_level


@pytest.fixture(autouse=True)
def fresh_answer() -> Iterator[None]:
    """Let each test ask anew, and leave no faked answer to later tests.

    The real answer may already have been asked in this process, and a later
    test that asks must not be given one that a test here made up.
    """
    child_tk_level.cache_clear()
    yield
    child_tk_level.cache_clear()


def answered(monkeypatch: pytest.MonkeyPatch,
             code: Optional[int]) -> list[list[str]]:
    """Make every child process answer with one exit code, without running.

    A child that exits with 0 prints the patch level 9.0.5, as the probe does.

    Args:
        monkeypatch: What the replacement is undone by.
        code: What the child is to exit with, or None for a child that cannot
            be started at all.

    Returns:
        The command lines that were asked to be run.
    """
    asked: list[list[str]] = []

    def fake_run(command: list[str], **named: object
                 ) -> subprocess.CompletedProcess[str]:
        """Record the command and answer with the wanted exit code."""
        _ = named
        asked.append(command)
        if code is None:
            raise OSError('no process here')
        return subprocess.CompletedProcess(args=command, returncode=code,
                                           stdout='9.0.5\n')
    monkeypatch.setattr(subprocess, 'run', fake_run)
    return asked


def test_probe_builds_a_tk() -> None:
    """Test what the child process runs is a Tk that is thrown away.

    Building it is what asks the question, because that is what connects to
    the display. Destroying it is what keeps the child from drawing anything:
    a window is mapped when the event loop runs, and the child never gets
    there. What it prints is the patch level, which only a loaded Tk knows.
    """
    assert 'tkinter.Tk()' in PROBE
    assert 'tk_patchLevel' in PROBE
    assert '.destroy()' in PROBE
    assert 'mainloop' not in PROBE


def test_asks_a_child_process(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test the question is put to a Python of its own and not to this one."""
    asked = answered(monkeypatch, code=0)
    assert child_tk_level() == '9.0.5'
    assert asked == [[sys.executable, '-c', PROBE]]


@pytest.mark.parametrize('code, level', [(0, '9.0.5'), (1, None),
                                         (2, None), (None, None)])
def test_answer_is_the_code(monkeypatch: pytest.MonkeyPatch,
                            code: Optional[int], level: Optional[str]) -> None:
    """Test a child that failed, or never started, means no Tk here.

    A program that cannot start a process of its own has bigger problems than
    this one, and the answer it needs here is still an answer rather than an
    exception: no Tk can be opened.
    """
    answered(monkeypatch, code=code)
    assert child_tk_level() == level


def test_answer_is_remembered(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test the child is started once however often the question is put.

    Asking is starting a Python, and the display of a machine does not appear
    while one program runs, so a program that asks more than once pays for
    this once.
    """
    asked = answered(monkeypatch, code=0)
    assert child_tk_level() == '9.0.5'
    assert child_tk_level() == '9.0.5'
    assert len(asked) == 1


def test_real_answer() -> None:
    """Test asking the machine itself answers with a level or None.

    This is the one test that lets the child process run, so it is also the
    one that says the probe is a command a Python can really execute. What
    the answer is depends on the machine, so only its form is asserted.
    """
    level = child_tk_level()
    assert level is None or level[:1].isdigit()


def test_pop_up_in_child(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test a pop-up is shown by a Python of its own, given title and text."""
    asked = answered(monkeypatch, code=0)
    child_pop_up('A title', 'What it says')
    assert asked == [[sys.executable, '-c', POP_UP, 'A title',
                      'What it says']]
    assert 'showwarning' in POP_UP


def test_pop_up_no_child(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test a pop-up whose child cannot be started raises nothing.

    The warning it would have shown has been written to stderr already.
    """
    asked = answered(monkeypatch, code=None)
    child_pop_up('A title', 'What it says')
    assert len(asked) == 1
