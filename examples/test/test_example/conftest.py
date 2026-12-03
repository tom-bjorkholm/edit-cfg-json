#! /usr/bin/env python3
"""Hooks for the tests of the examples, which open real Tk editors."""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from edit_cfg_json_tk.old_tk_pytest import pytest_configure, \
    pytest_runtest_setup

__all__ = ['pytest_configure', 'pytest_runtest_setup']
"""The hooks of `old_tk_pytest`: tests marked hangs_on_old_tk are skipped on
a Tk too old for the operating system, and no editor a test opens warns about
such a Tk in a pop-up that would block the run."""
