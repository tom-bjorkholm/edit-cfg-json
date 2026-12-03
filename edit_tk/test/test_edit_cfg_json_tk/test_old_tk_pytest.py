#! /usr/bin/env python3
"""Tests for the pytest support of the hangs_on_old_tk marker."""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import pytest
from edit_cfg_json_tk import old_tk_pytest
from edit_cfg_json_tk.old_tk_pytest import OLD_TK_MARKER, skip_on_old_tk


def test_marker_registered(pytestconfig: pytest.Config) -> None:
    """Test the conftest registered the hangs_on_old_tk marker."""
    markers = pytestconfig.getini('markers')
    assert any(line.startswith(f'{OLD_TK_MARKER}:') for line in markers)


@pytest.mark.parametrize('marked, old_tk, skipped', [(True, True, True),
                                                     (True, False, False),
                                                     (False, True, False),
                                                     (False, False, False)])
def test_skip_on_old_tk(monkeypatch: pytest.MonkeyPatch,
                        request: pytest.FixtureRequest, marked: bool,
                        old_tk: bool, skipped: bool) -> None:
    """Test only a test marked hangs_on_old_tk is skipped on an old Tk."""
    monkeypatch.setattr(old_tk_pytest, '_old_tk', lambda: old_tk)
    if marked:
        request.node.add_marker(OLD_TK_MARKER)
    try:
        skip_on_old_tk(request.node)
    except pytest.skip.Exception:
        assert skipped
    else:
        assert not skipped
