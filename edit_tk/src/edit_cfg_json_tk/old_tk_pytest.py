#! /usr/bin/env python3
"""Pytest support for skipping tests that hang on a too old Tk.

A test known to hang on a Tk too old for the operating system (see
`edit_cfg_json_tk.old_tk`) is marked ``@pytest.mark.hangs_on_old_tk``, and is
then skipped there. A conftest.py gets this support by calling
`register_old_tk` from its `pytest_configure` and `skip_on_old_tk` from its
`pytest_runtest_setup`. A conftest.py that has neither hook of its own imports
the two hooks of this module instead, and lists them in its `__all__`.

This module imports pytest, so only a test suite imports it, and it is not
among the public names re-exported by `edit_cfg_json_tk`.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from functools import cache
import pytest
from edit_cfg_json_tk.old_tk import warn_if_bad_tk_version

OLD_TK_MARKER = 'hangs_on_old_tk'
"""Name of the marker of a test known to hang on a too old Tk."""

OLD_TK_REASON = 'Tk is too old for this operating system and likely to hang'
"""Why a test with that marker was skipped."""


def register_old_tk(config: pytest.Config) -> None:
    """Register the hangs_on_old_tk marker; call from pytest_configure.

    Args:
        config: The pytest configuration the marker is registered in.
    """
    config.addinivalue_line(
        'markers', f'{OLD_TK_MARKER}: test is known to hang on a Tk too '
        'old for the operating system, so it is skipped there')


def skip_on_old_tk(item: pytest.Item) -> None:
    """Skip a test marked hangs_on_old_tk when Tk is too old for the OS.

    Call it from pytest_runtest_setup. Its first call also gives the
    once-per-process warning about a too old Tk, on stderr only, so no editor
    opened by a later test blocks the run with a pop-up. That is why the
    version is checked before the marker, for every test.

    Args:
        item: The test about to be set up.
    """
    if _old_tk() and item.get_closest_marker(OLD_TK_MARKER) is not None:
        pytest.skip(OLD_TK_REASON)


@cache
def _old_tk() -> bool:
    """Return whether Tk is too old for the OS, warning on stderr once.

    The answer is kept, so that a test which fakes the version or resets the
    warning does not change what later tests are skipped for.
    """
    return warn_if_bad_tk_version(pop_up=False)


def pytest_configure(config: pytest.Config) -> None:
    """Register the hangs_on_old_tk marker, for a conftest to import."""
    register_old_tk(config)


def pytest_runtest_setup(item: pytest.Item) -> None:
    """Skip a marked test on a too old Tk, for a conftest to import."""
    skip_on_old_tk(item)
