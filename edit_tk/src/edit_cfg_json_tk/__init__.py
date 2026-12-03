#! /usr/bin/env python3
"""Library for editing config-as-json with Tkinter.

Every name a user of this package needs is re-exported here, so
that nothing has to be imported from an internal module.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from edit_cfg_json_tk.tk_panel import TkEditor, TkEditorPanel, edit
from edit_cfg_json_tk.tk_version import TkVersionReporter
from edit_cfg_json_tk.tk_ui import TK_UI, tk_can_run
from edit_cfg_json_tk.old_tk import bad_tk_version_for_os, \
    warn_if_bad_tk_version

__all__ = ['TK_UI', 'TkEditor', 'TkEditorPanel', 'TkVersionReporter',
           'bad_tk_version_for_os', 'edit', 'tk_can_run',
           'warn_if_bad_tk_version']
