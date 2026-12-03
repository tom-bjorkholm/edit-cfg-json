## A Tk too old for macOS 27

macOS 27 changed a behaviour in a way that makes Tk older than 9.0.5 randomly
hang in some user interaction, and sometimes when it first shows a window
after the computer has started. Tk comes with Python, so the cure is to
install a newer Python. It is the Tk version that counts, not the Tcl version:
Tcl 9.0.4 often comes with Tk 9.0.5.

Every way of opening this editor — `edit`, `TkEditor`, `TkEditorPanel`, the
`{{dist_name}}` program and `edit-cfg-json` choosing this editor — checks
this, and the first time in a process it finds a too old Tk it warns the user:
first on stderr, since a Tk that may hang cannot be trusted to show the
warning, and then in a pop-up window. The editor then opens all the same.

Any program using Tkinter can do the same through two functions:

| Function | What it does |
| -------- | ------------ |
| `bad_tk_version_for_os(widget=None)` | Returns whether the Tk in use is too old for the operating system. Always `False` on other systems than macOS 27 and later. |
| `warn_if_bad_tk_version(widget=None, *, pop_up=True)` | Warns the user as above, once per process, and returns the same answer. |

Give any widget the program already has: reading the exact Tk version needs
Tk loaded. Without a widget a child process reads it, and shows the pop-up,
so that no Tk is built and destroyed in the calling process before it builds
its own.

A test suite can skip a test known to hang on a too old Tk by marking it
`@pytest.mark.hangs_on_old_tk`, after hooking up
`{{import_name}}.old_tk_pytest` in its `conftest.py`:

```python
from {{import_name}}.old_tk_pytest import pytest_configure, \
    pytest_runtest_setup

__all__ = ['pytest_configure', 'pytest_runtest_setup']
```

A `conftest.py` with hooks of these names of its own calls
`register_old_tk(config)` from its `pytest_configure` and `skip_on_old_tk(item)`
from its `pytest_runtest_setup` instead. Either way the warning is given on
stderr only, before the first test, so no editor a test opens blocks the run
with a pop-up.
