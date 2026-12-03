# Application programmer's guide to edit-cfg-json

This guide is for the programmer of an application whose users need to change
its configuration, and who wants to give them the editor of `edit-cfg-json`
for the job — a window, or the terminal.

It says **what your application has to do**, and nothing about how the editor
works inside. There are seven situations an application can be in, one section
each, and every one of them is a few lines of your code.

## What this guide is not

| Looking for | Read |
| --- | --- |
| What the person editing a configuration sees and does | [end_users_guide.md](end_users_guide.md) |
| How to write the `Config` class in the first place | [config_as_json](https://pypi.org/project/config-as-json/) |
| Every name, argument and return value | [edit-cfg-json](edit-cfg-json_api.md), [edit-cfg-json-tk](edit-cfg-json-tk_api.md), [edit-cfg-json-textual](edit-cfg-json-textual_api.md) |
| Why the library is built the way it is | [detailed_design.md](detailed_design.md) |
| Where the code lives, for maintaining the editor itself | [code_design_overview.md](code_design_overview.md) |

## What you need before you start

**One `config_as_json.Config` class.** That is the whole schema. You do not
list your members for the editor, you do not say which of them are text and
which are numbers, and you write no widget: the editor reads all of it from
the object you hand over. Whatever shape your configuration has — nested
objects, lists, dicts, enums, optional members — is a shape the editor
already shows.

**Which editor, or none of your choosing.** `edit-cfg-json-tk` is a window
and needs a display. `edit-cfg-json-textual` fills the terminal and needs a
terminal. The third answer is to choose neither and let the editor open in
whichever one the machine your application runs on can run, which is case 7 of
Part 2 and what most commands with no user interface of their own want.

## Installing, and what to depend on

```sh
pip install edit-cfg-json-tk        # the window editor
pip install edit-cfg-json-textual   # the terminal editor
pip install edit-cfg-json           # the core, and no editor of its own
```

Declare in your own project whichever ones you actually import:

| You import | Depend on | Brings in |
| --- | --- | --- |
| `edit_cfg_json_tk` | `edit-cfg-json-tk` | `edit-cfg-json`, and Tkinter comes with Python |
| `edit_cfg_json_textual` | `edit-cfg-json-textual` | `edit-cfg-json` and `textual` |
| `edit_cfg_json` only | `edit-cfg-json` | no user interface library at all |

`edit-cfg-json` on its own gives you the model, the non-interactive backend
and the choosing of section 2.7, so an application that depends on it alone
still opens an editor — whichever one its own users installed. Depend on it
alone for that, when you write a backend of your own, or when a part of your
application only needs to read a configuration file the same way the editor
does.

Python 3.12 or newer, for all three.

---

# Part 1 — Before you write any code

You do not have to build the editor into your application to see your own
configuration class in it. Each of the two editor packages installs a program
that opens **any** `config_as_json.Config` class it is told the name of, so
your class can be edited on the day you write it.

This is the fastest way to answer "what will my users actually see?", and it
is the right place to try out descriptions, key combinations, file naming and
your validators before any of that is wired into an application.

## 1.1 Open your own class

```sh
edit-cfg-json --module myapp.config --class AppConfig
edit-cfg-json-tk --module myapp.config --class AppConfig
edit-cfg-json-textual --module myapp.config --class AppConfig -i app.json
```

**Three programs, one command line.** The first opens the editor the machine
you are on can run — a window where there is a display, the terminal editor
where there is none — and `--ui` names one instead. The other two are the
window editor and the terminal editor whatever else is installed.

`--module` names an importable module; `--file` names a Python file instead,
for a class that is not on the import path yet:

```sh
edit-cfg-json-tk --file ./scratch/new_config.py --class DraftConfig
```

All three are also reachable as `python3 -m edit_cfg_json`,
`python3 -m edit_cfg_json_tk` and `python3 -m edit_cfg_json_textual`, for a
machine whose script folder is not on `PATH`.

**Importing a module runs it.** That is the same exposure as
`python3 somefile.py`, and it is worth knowing when the module you name has
work at import time.

## 1.2 The whole command line

All three programs take the same options, and so does the utility of section
1.5.

| Option | What it says |
| --- | --- |
| `--ui NAME` | Which editor to open. `edit-cfg-json` only, and its values are the user interfaces that can run on this machine. |
| `--module MODULE` | Importable module holding the class. |
| `--file PATH` | Python file holding the class. |
| `--edit-settings` | Edit a settings file of the editor itself, rather than a class of yours. |
| `--version` | Report the installed versions and whether newer ones exist. |
| `--class CLASS` | Name of the `config_as_json.Config` class. |
| `--loader NAME` | Name of an `edit_cfg_json.ConfigLoader` in that module. |
| `--descriptions NAME` | Name of an `edit_cfg_json.Descriptions` mapping in that module. |
| `--policy` | `strict`, `defaults` or `strict-then-defaults`. |
| `-i`, `--input` | Configuration file to read. |
| `-o`, `--output` | Configuration file to write, or the input file. |
| `-c`, `--cfg PATH` | Settings file this run of the program behaves according to. |

Exactly one of `--module`, `--file`, `--edit-settings` and `--version` is
required. `--class`, `--loader` or both go with the first two: a class alone
is constructed on the values it declares, a loader alone is asked for a
configuration and the class it answers with is the class of the session, and
the two together mean the loader has to answer with that class.

**The command line never says how the editor behaves** — no option for key
combinations, no option for the file extension. Every one of those is a
setting, and section 1.4 is where a run gets them.

## 1.3 Trying out the parts only your application knows

Two of the things your application will pass in code can be named on the
command line, so both can be tried before they are wired in.

**Descriptions.** Put the mapping in the module beside the class and name it:

```python
# myapp/config.py
from edit_cfg_json import Descriptions

DESCRIPTIONS: Descriptions = {
    ('name',): 'What this pipeline is called in the logs.',
    ('workers',): 'How many jobs run at the same time.'}
```

```sh
edit-cfg-json-tk --module myapp.config --class AppConfig \
    --descriptions DESCRIPTIONS
```

**A loader**, for a class the editor cannot construct on its own because its
constructor needs an argument this library knows nothing about:

```python
# myapp/config.py
from functools import partial
from edit_cfg_json import derived_loader

team_config = derived_loader(partial(TeamConfig, KNOWN_TEAMS))
```

```sh
edit-cfg-json-tk --module myapp.config --loader team_config \
    --class TeamConfig -i teams.json
```

## 1.4 Trying out settings without writing a program

Everything an application decides about the editor — its key combinations,
the extension of its configuration files, how a file that is overwritten is
looked after — is a setting, and every setting can be written in a file:

```sh
edit-cfg-json-tk --edit-settings -o myeditor.cfg
edit-cfg-json-tk --module myapp.config --class AppConfig -c myeditor.cfg
```

The first line edits the settings themselves in the editor and writes a file;
the second runs with that file. A settings file need name only what it
changes.

Without `-c`, a program looks in five places and uses the first that answers:

1. the file `-c/--cfg` names,
2. the file the `CFG_EDIT_CFG_JSON` environment variable names,
3. `$HOME/.edit-cfg-json-tk.cfg` or `$HOME/.edit-cfg-json-textual.cfg`,
4. `$HOME/.edit-cfg-json.cfg`,
5. nothing at all, which is the defaults.

A file that was **named** must exist — a name no file answers to stops the
run. A file that was **looked for** need not.

Section 4.4 is the other half of this: how to let the person running your
*application* own the same settings.

## 1.5 Checking a configuration file from a script

The core package ships a non-interactive backend that prints the model once
and returns, behind the same command line:

```sh
python3 -m edit_cfg_json.dump --module myapp.config --class AppConfig \
    -i app.json
```

It needs no display and no terminal, and it answers with an exit code, which
makes it something a build job can run. It has two options the editors do not:
`--save`, because there is no Save to press, and `--unfold`, because there is
no fold control to press.

| Code | What it means |
| --- | --- |
| 0 | Everything asked for was done. |
| 1 | The input file cannot be opened for editing. |
| 2 | The command line itself is wrong. |
| 3, 4, 5, 6 | The module, the file: not importable, not readable, not Python, needs its package. |
| 7, 8 | That name is not there, or is not a `Config` class. |
| 9 | The editor cannot construct that class on its own — it needs a loader. |
| 10 | The configuration is not one your application would accept. |
| 11 | The output file was asked for and was not written. |
| 12 | That class cannot write its own values as JSON, so there is nothing to show. |
| 13, 14, 15 | The loader cannot be called, needs arguments a command line cannot give, or answered with the wrong class. |
| 16 | The `--descriptions` name is no mapping. |
| 17 | The settings of the program itself cannot be read. |
| 18 | There is no user interface here that can open an editor. |

Exit code 10 is the one worth building a job around: **a configuration file
your application would refuse is a failed run**, not a remark in the output.

---

# Part 2 — The seven ways to open the editor

Find your situation in the first column. Everything else in this part follows
from that one row.

| Your application | You call | It blocks | The outcome is | Example |
| --- | --- | --- | --- | --- |
| **1.** No user interface at all, wants a window | `edit_cfg_json_tk.edit` | yes | the return value | [a01_tk_for_no_gui.py](../examples/src/example/a01_tk_for_no_gui.py) |
| **2.** Already runs Tk, wants a new window | `TkEditorPanel(..., parent=)` | no | `on_close` + `saved_config` | [e15_window_tk.py](../examples/src/example/e15_window_tk.py) |
| **3.** Already runs Tk, wants an area of a window it has | `TkEditorPanel(..., area=)` | no | `on_close` + `saved_config` | [e13_embedded_tk.py](../examples/src/example/e13_embedded_tk.py) |
| **4.** No user interface at all, wants the terminal | `edit_cfg_json_textual.edit` | yes | the return value | [a02_textual_for_no_gui.py](../examples/src/example/a02_textual_for_no_gui.py) |
| **5.** Already runs Textual, wants the whole interface | `push_screen(EditorScreen(...))` | no | `on_close` + `saved_config` | [e16_screen_textual.py](../examples/src/example/e16_screen_textual.py) |
| **6.** Already runs Textual, wants an area it has | `mount(EditorPanel(...))` | no | `on_close` + `saved_config` | [e14_embedded_textual.py](../examples/src/example/e14_embedded_textual.py) |
| **7.** No user interface at all, and no preference | `edit_cfg_json.edit_in_ui` | yes | the return value | [a03_chosen_ui.py](../examples/src/example/a03_chosen_ui.py) |

**The one rule behind the split.** Cases 1 and 4 create the toolkit's own
top object — a `tkinter.Tk`, or a Textual `App` — and run its event loop.
An application that already has one cannot use them, and not because of a
policy of this library:

- a second `tkinter.Tk` in a process is a second Tcl interpreter, and no
  widget, variable, font or image crosses between two of them;
- `App.run` calls `asyncio.run`, so calling it from inside a running Textual
  application raises or deadlocks.

So cases 2, 3, 5 and 6 are non-blocking entry points that mount the editor in
something you own, and they take exactly the same keywords about the session
(Part 3). Neither toolkit offers a supported way to ask whether one is already
running, so the editor is told and never guesses.

## The class the seven programs share

Every program below edits this one class, which is an ordinary
`config_as_json.Config` and knows nothing about the editor:

```python
# myapp/config.py
from typing import Optional, TextIO
import sys
from config_as_json import Config, IntFloatValidator, \
    MemberValidationStep, PathOrStr, ValidationPlan
from edit_cfg_json import Descriptions


class AppConfig(Config):
    """How this application runs its pipeline."""

    def __init__(self, from_json_data_text: Optional[str] = None,
                 from_json_filename: Optional[PathOrStr] = None,
                 stderr_file: TextIO = sys.stderr,
                 member_name: Optional[str] = None, *,
                 ok_to_use_defaults: bool = False) -> None:
        """Initialize the configuration with its default values."""
        self.name: str = 'nightly'
        self.workers: int = 4
        super().__init__(from_json_data_text=from_json_data_text,
                         from_json_filename=from_json_filename,
                         stderr_file=stderr_file, member_name=member_name,
                         ok_to_use_defaults=ok_to_use_defaults)

    def get_validation_plan(self, stderr_file: TextIO) -> ValidationPlan:
        """Return the rules this application has for its own values."""
        _ = stderr_file
        return [MemberValidationStep(
            member_names=['workers'],
            validator=IntFloatValidator[int](min_value=1, max_value=64,
                                             allowed_values=None))]


DESCRIPTIONS: Descriptions = {
    ('name',): 'What this pipeline is called in the logs.',
    ('workers',): 'How many jobs run at the same time.'}
```

`get_validation_plan` is `config_as_json`'s and not this library's: every
class derived from `Config` has to have one, and `return []` is what a class
with no rules of its own answers. The editor has no rules at all — it hands
the values to your class and reports what your class says about them, so this
is where the rule that refuses 500 workers lives.

`member_name` is the fourth of the keyword arguments `config_as_json`
expects, and passing it on is what makes a diagnostic about a value inside a
nested object name the whole path to that value, such as
`outputs[1].width`. It is `None` for the configuration itself, which is a
member of nothing. A class written before that argument existed is
constructed without it and warns that it should be changed, in the editor
exactly as in your own program; the editor needs nothing else of you for
this.

`ok_to_use_defaults` is keyword-only, and it says whether the default values
may fill in what a file leaves out. Taking it and passing it on is a habit
`config_as_json` recommends, and the editor makes use of it: it hands the text
of a file to such a constructor together with the load policy, so your
validators run once, on the values of the file. A class without it is
constructed with its default values first and then given the file, which
validates the default values as well and works just the same otherwise.

**A `factory_function` in `nested_configs()` has to take it.** There it is
more than a habit. `config_as_json` calls a factory that does not accept
`ok_to_use_defaults` without it, with a `DeprecationWarning`, and the nested
object the factory builds then reads its part of the file strictly. A file
that leaves a value out of that object cannot be completed from the default
values, so the editor refuses it even under a policy that fills in: *This
file does not hold every value, and this configuration cannot fill in what it
lacks.* The path of the missing value is in the diagnostics below that
message. Accepting `ok_to_use_defaults: bool = False` in the factory and
passing it on to the class it constructs is the whole fix. A nested class
declared without a factory needs no such change.

Three notes on reading the programs below.

- `run_the_pipeline` and `reconfigure` are **your** code and no part of this
  library: they stand for whatever your application does with a
  configuration.
- A `...` in an argument list is this guide being brief.
- Only cases 1 and 4 show the `ConfigLoadError` handling. The other four
  raise it from the constructor in the same way and need the same `try`;
  section 4.1 is where that belongs, and leaving it out here keeps each
  program about the one call it is for.

## 2.1 Case 1 — a command with no user interface, in a window

```python
"""configure.py — a command that has no user interface of its own."""

import sys
from edit_cfg_json import ConfigLoadError
from edit_cfg_json_tk import edit
from myapp.config import DESCRIPTIONS, AppConfig


def main() -> None:
    """Edit the configuration in a window, then run with what was saved."""
    try:
        saved = edit(AppConfig(), descriptions=DESCRIPTIONS,
                     in_file='app.json')
    except ConfigLoadError as refusal:
        sys.exit(str(refusal))
    if saved is None:
        sys.exit('Nothing was saved.')
    run_the_pipeline(saved)


if __name__ == '__main__':
    main()
```

**What your application does:** nothing but this call. `edit` creates the
`tkinter.Tk` of the process, runs its event loop, and returns when the user
closes the editor.

**What your application must not have done:** created a `tkinter.Tk` of its
own, before this call or after it.

**Blocking is the point.** Nothing of your command runs while the editor is
open, and nothing needs to — the user is editing. That is what lets the
outcome be a return value rather than a callback.

Worked example, with a display that is not there handled as well:
[a01_tk_for_no_gui.py](../examples/src/example/a01_tk_for_no_gui.py).

## 2.2 Case 2 — an application that runs Tk, in a new window

```python
"""A Tk application that opens the editor over its own window."""

from typing import Optional
import tkinter
from edit_cfg_json_tk import TkEditorPanel
from myapp.config import DESCRIPTIONS, AppConfig


class AppWindow:
    """The application's own window, with an entry that configures it."""

    def __init__(self, root: tkinter.Tk) -> None:
        """Build the application's own content and its editor button."""
        self._root = root
        self._panel: Optional[TkEditorPanel] = None
        tkinter.Button(root, text='Configure...',
                       command=self._configure).pack()

    def _configure(self) -> None:
        """Open the editor in a modal window of its own over this one."""
        if self._panel is None:
            self._panel = TkEditorPanel(AppConfig(), parent=self._root,
                                        descriptions=DESCRIPTIONS,
                                        in_file='app.json',
                                        on_close=self._editor_gone)

    def _editor_gone(self) -> None:
        """Take up the new configuration, if the user saved one."""
        assert self._panel is not None
        saved = self._panel.saved_config
        self._panel = None
        if saved is not None:
            self.reconfigure(saved)


root = tkinter.Tk()
AppWindow(root)
root.mainloop()
```

**`parent` is the whole of it.** The editor creates the `tkinter.Toplevel`
itself, names it after your configuration class, makes it transient for your
window, routes its close button through its own Close, and destroys it again
when the session ends. Your window is left exactly as it was.

**Constructing it returns at once**, because your own `mainloop` is already
running. There is no moment at which it could return what was saved, so
`on_close` says the session has ended and `saved_config` says what came of it.

**`modal` defaults to `True`**, which holds your application until the user
has finished with the editor — including your own controls. Pass
`modal=False` for an editor your application answers beside. The grab is
taken once the editor's window has reached the screen, because Tk refuses one
for a window that is not viewable yet, so your own controls answer for the
moment between the call returning and the window being shown.

Worked example: [e15_window_tk.py](../examples/src/example/e15_window_tk.py).

## 2.3 Case 3 — an application that runs Tk, in an area it already has

```python
"""A Tk application with an area of its window given to the editor."""

from typing import Optional
import tkinter
from edit_cfg_json_tk import TkEditorPanel
from myapp.config import DESCRIPTIONS, AppConfig


class SplitWindow:
    """A window with the application's own panel and an editor area."""

    def __init__(self, root: tkinter.Tk) -> None:
        """Build the application's own panel and the empty editor area."""
        self._panel: Optional[TkEditorPanel] = None
        left = tkinter.Frame(root)
        left.pack(side='left', fill='y')
        tkinter.Button(left, text='Configure',
                       command=self._configure).pack()
        self._area = tkinter.Frame(root)
        self._area.pack(side='left', fill='both', expand=True)

    def _configure(self) -> None:
        """Build the editor into the area, beside the application's own."""
        if self._panel is None:
            self._panel = TkEditorPanel(AppConfig(), area=self._area,
                                        modal=False,
                                        descriptions=DESCRIPTIONS,
                                        in_file='app.json',
                                        on_close=self._editor_gone)

    def _editor_gone(self) -> None:
        """Take up the new configuration, if the user saved one."""
        assert self._panel is not None
        saved = self._panel.saved_config
        self._panel = None
        if saved is not None:
            self.reconfigure(saved)


root = tkinter.Tk()
SplitWindow(root)
root.mainloop()
```

**`area` in place of `parent`** is the only difference from case 2. The editor
builds one frame inside the widget you named and fills it, and destroys that
frame again when the session ends. It never gets a window of its own.

**Give exactly one of `parent` and `area`.** Neither, or both, is a
`ValueError`: an application with no Tk of its own is case 1, and one that
named both has answered one question twice.

**`modal=False` is what embedding is usually for.** The default `True` would
hold your own controls while the editor filled part of your own window, which
is rarely what an application that chose to embed wants.

**The keys of the editor reach the editor and nothing else** — the frame it
built and everything inside it. Your own keys, everywhere else in that window,
are untouched.

**The editor takes the keyboard focus when it appears**, and puts it in the
first value of the configuration, so that a user who opens it and types sees
what they typed. It does that in your window too, once the frame it built is
on the screen. Give the focus back to a widget of your own afterwards if your
application wants it elsewhere.

**The size of your window stays yours.** Nothing in the editor scrolls
sideways, so there is a size below which its rows and its buttons are cut off
by the edge, and `EditorWidgets.least_size` is that size. A window the editor
opened for itself is not allowed below it; yours is untouched, because the
editor never touches a window it did not create. Ask it for that size and pass
it to `minsize` if you want your window to behave the same way.

**`panel.close()` is your own way out**, for a menu entry or a button of your
own. It asks about anything unsaved, in the same words the editor's own Close
uses; pass `close(ask_about_unsaved=False)` when your application is already
putting a question of its own. Calling it again after the session has ended
does nothing, so you need not track whether the user closed it first.

Worked example:
[e13_embedded_tk.py](../examples/src/example/e13_embedded_tk.py).

## 2.4 Case 4 — a command with no user interface, in the terminal

```python
"""configure.py — the same command, in the terminal."""

import sys
from edit_cfg_json import ConfigLoadError
from edit_cfg_json_textual import edit
from myapp.config import DESCRIPTIONS, AppConfig


def main() -> None:
    """Edit the configuration in the terminal, then run with what was saved."""
    try:
        saved = edit(AppConfig(), descriptions=DESCRIPTIONS,
                     in_file='app.json')
    except ConfigLoadError as refusal:
        sys.exit(str(refusal))
    if saved is None:
        sys.exit('Nothing was saved.')
    run_the_pipeline(saved)


if __name__ == '__main__':
    main()
```

**Only the import differs from case 1.** `edit` runs a Textual application of
its own, which takes the terminal on the alternate screen and gives it back
when the user closes the editor. Whatever your command printed before is still
there afterwards, and what it prints after the call goes to the ordinary
terminal again.

**What your application must not have done:** run a Textual `App` of its own
around this call.

**This one needs a terminal**, in the way case 1 needs a display. A command
whose output is redirected, or that runs from a job with no terminal at all,
has nowhere to put this editor; `sys.stdout.isatty()` is what a command that
might be run either way asks before it chooses.

Worked example:
[a02_textual_for_no_gui.py](../examples/src/example/a02_textual_for_no_gui.py).

## 2.5 Case 5 — an application that runs Textual, over its whole interface

```python
"""A Textual application that pushes the editor as a screen of its own."""

from typing import Optional
from textual.app import App, ComposeResult
from textual.widgets import Button, Footer
from edit_cfg_json_textual import EditorScreen
from myapp.config import DESCRIPTIONS, AppConfig


class PipelineApp(App[None]):
    """An application that offers a configuration editor."""

    def __init__(self) -> None:
        """Start with no editor showing."""
        super().__init__()
        self._editor: Optional[EditorScreen] = None

    def compose(self) -> ComposeResult:
        """Create this application's own widgets."""
        yield Button('Configure')
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Push the editor on top of this application's own screen."""
        _ = event
        if self._editor is None:
            self._editor = EditorScreen(AppConfig(),
                                        descriptions=DESCRIPTIONS,
                                        in_file='app.json',
                                        on_close=self._editor_gone)
            self.push_screen(self._editor)

    def _editor_gone(self) -> None:
        """Take up the new configuration, if the user saved one."""
        assert self._editor is not None
        saved = self._editor.saved_config
        self._editor = None
        if saved is not None:
            self.reconfigure(saved)


PipelineApp().run()
```

**Textual has no second window to open, so a window of its own is a screen.**
`EditorScreen` is the editor with a header, a footer and command palette
entries of its own around it, which is what a widget cannot have.

**The screen pops itself.** By the time `on_close` runs, your own screen is
back on top and there is nothing for you to pop. Pushing it returns at once,
because your event loop is already running.

**`screen.close()` is your own way out**, and it is worth having: `ctrl+q` is
both the editor's key for closing and Textual's key for quitting an
application, and Textual gives your own binding the key first. An application
that wants the editor's close key to work gives the editor another one with
`Settings(actions=ActionSettings(quit=...))`.

Worked example:
[e16_screen_textual.py](../examples/src/example/e16_screen_textual.py).

## 2.6 Case 6 — an application that runs Textual, in an area it already has

```python
"""A Textual application with an area of its screen given to the editor."""

from typing import ClassVar, Optional
from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual.widgets import Button, Footer
from edit_cfg_json import ActionSettings, Settings
from edit_cfg_json_textual import EditorPanel
from myapp.config import DESCRIPTIONS, AppConfig

ORDINARY_KEYS = Settings(priority_keys=False,
                         actions=ActionSettings(quit=('ctrl+w',)))
"""What this application has already decided about the editor's keys."""


class SplitScreenApp(App[None]):
    """An application whose screen has an area the editor is mounted in."""

    CSS: ClassVar[str] = '#area { height: 1fr; }'

    def __init__(self) -> None:
        """Start with no editor mounted."""
        super().__init__()
        self._panel: Optional[EditorPanel] = None

    def compose(self) -> ComposeResult:
        """Create this application's own widgets and the empty area."""
        yield Button('Configure')
        yield Vertical(id='area')
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Mount the editor in the area of this application's own screen."""
        _ = event
        if self._panel is None:
            self._panel = EditorPanel(AppConfig(), descriptions=DESCRIPTIONS,
                                      in_file='app.json',
                                      settings=ORDINARY_KEYS,
                                      on_close=self._editor_gone)
            self.query_one('#area', Vertical).mount(self._panel)

    def _editor_gone(self) -> None:
        """Take up the new configuration, if the user saved one."""
        assert self._panel is not None
        saved = self._panel.saved_config
        self._panel = None
        if saved is not None:
            self.reconfigure(saved)


SplitScreenApp().run()
```

**`EditorPanel` is an ordinary Textual widget**, so it goes wherever you mount
a widget, and you keep your own header, your own footer and your own command
palette. Mounting returns at once.

**The editor brings its own style sheet.** The one thing your application says
about it is where it goes, which is the `CSS` line above.

**Textual offers a key from the focused widget upwards**, so the editor's keys
act while the focus is inside the editor and yours act everywhere else. Your
footer names the editor's actions while the focus is in there.

**`priority_keys=False` is the one setting only an embedded editor has a
reason to change.** The default `True` offers the key to the editor before the
widget that has the focus; `False` is the other way round, for an application
whose own widget inside that area has already taken one of these combinations.

Worked example:
[e14_embedded_textual.py](../examples/src/example/e14_embedded_textual.py).

## 2.7 Case 7 — a command with no user interface, in whichever editor runs

```python
"""configure.py — a command with no preference about the editor either."""

import argparse
import sys
from edit_cfg_json import ConfigLoadError, NoEditorError, available_uis, \
    edit_in_ui
from myapp.config import DESCRIPTIONS, AppConfig


def main() -> None:
    """Edit the configuration in some editor, then run with what was saved."""
    parser = argparse.ArgumentParser()
    parser.add_argument('--ui', default=None, choices=available_uis())
    chosen = parser.parse_args()
    try:
        saved = edit_in_ui(AppConfig(), ui_name=chosen.ui,
                           descriptions=DESCRIPTIONS, in_file='app.json')
    except (ConfigLoadError, NoEditorError) as refusal:
        sys.exit(str(refusal))
    if saved is None:
        sys.exit('Nothing was saved.')
    run_the_pipeline(saved)


if __name__ == '__main__':
    main()
```

**This is case 1 and case 4 without the choice**, and it is the case most
commands are really in: a command with no user interface of its own has no
reason to have chosen one for its editor either. Your application imports no
toolkit and depends on neither editor package — `edit-cfg-json` alone is
enough — and the editor opens in whichever installed user interface can run on
the machine the command was run on. A user at a desk gets a window and a user
over a plain remote shell gets the terminal editor, from this one line.

**Which one, and who decides.** Every installed package that supplies a user
interface registers itself with a priority: the window editor reports the
highest of the ones this repository ships, the terminal editor the next, and
the backend that only prints reports the value that is never opened unless it
is asked for by name. Your application says nothing about any of that. What
overrules it is the person running the command, through the `ui_priorities`
setting (section 4.4), and then your own option for one run.

**`--ui` is worth adding, and its choices are asked for.**
`available_uis()` answers with the user interfaces that can run here, which is
exactly what such an option should accept: a list written out by hand would
offer the window editor on a machine with no display and would say nothing
about a user interface installed later. Leave `None` as the default, so that a
user with no opinion needs none.

**`NoEditorError` is the one new thing to catch.** It says that there is no
editor here to open, which a machine with no display and without the terminal
editor installed is. It replaces the `tkinter.TclError` of case 1, and it is
one exception whatever the machine has — which is what a command that imports
no toolkit needs, since it cannot catch the exception of a package it does not
import. It is an exception and not a `None` answer, because `None` already
means a session that saved nothing.

**Depend on `edit-cfg-json` and let your users install an editor**, or depend
on one editor package so that there is certainly one. Both are reasonable: the
first is what a command distributed to machines you do not know wants, and the
second is what makes the refusal above unlikely.

Worked example:
[a03_chosen_ui.py](../examples/src/example/a03_chosen_ui.py).

---

# Part 3 — What every one of the seven takes

All seven entry points say the same things about a session, with the same
keyword names, so moving from one to another changes where the editor is and
nothing else.

## 3.1 The session keywords

| Keyword | Default | What it says |
| --- | --- | --- |
| `config` | required | A configuration object saying which class to edit and what its declared defaults are. **Never modified.** |
| `descriptions` | `None` | What your application says about the members it declares, as `Mapping[ConfigPath, str]`. |
| `in_file` | `None` | File to read, or the declared defaults when there is none. |
| `loader` | `None` | How your application constructs its class, for one the editor cannot construct on its own. |
| `out_file` | `None` | File to write, or the input file when there is none. |
| `policy` | `STRICT_THEN_DEFAULTS` | What to do about declared keys the input file does not hold. |
| `settings` | `Settings()` | What your application has already decided about keys and file names, or a callable answering with it. |
| `stderr_file` | `sys.stderr` | Stream for user-facing diagnostics. |
| `ui_name` | `None` | `edit_in_ui` only (case 7): which user interface to open, or the best one this machine can run. |

The four mounting entry points take these after their own first arguments —
`parent`/`area`/`modal` for Tk, and `on_close` for all four.

**`descriptions` explains the members; the class explains itself.** The
docstring of your configuration class labels the whole object, and the
docstring of each nested object's class labels that object, both without you
passing anything — the classes already have them. Individual members need
this mapping, because a member docstring does not exist at run time. A member
no description reaches is simply shown without one.

A path is the absolute `config_as_json.ConfigPath` of what it is about, so
a value inside a list, a dict or a nested object needs no second way of being
named. The `'['` step means every element or every value at that point:

```python
DESCRIPTIONS: Descriptions = {
    ('name',): 'What this pipeline is called in the logs.',
    ('outputs', '['): 'One output file of the pipeline.',
    ('outputs', '[', 'width'): 'Page width in millimetres.'}
```

**`loader` is only for a class the editor cannot construct.** Most
applications need none: the editor reads the constructor signature and passes
every parameter it knows the meaning of. Say it when your class needs an
argument this library knows nothing about, and `derived_loader` is the
shortest way to say it:

```python
from functools import partial
from edit_cfg_json import derived_loader

loader = derived_loader(partial(TeamConfig, KNOWN_TEAMS))
```

A loader written by hand is the door for anything `derived_loader` cannot
express — a class chosen by looking at the JSON, in practice.

**`policy`** is one of `LoadPolicy.STRICT`, which refuses a file that does not
hold every declared key, `LoadPolicy.DEFAULTS`, which fills in what the file
leaves out, and `LoadPolicy.STRICT_THEN_DEFAULTS`, which loads strictly and on
failure fills in and says so. The last is the default, because whether a
partly specified file is acceptable is your decision and the answer that suits
most applications is to open it and tell the user it was incomplete.

**`out_file`** defaults to the input file, which is what an editor is normally
asked to do. With neither, there is nowhere to write and the editor asks the
user for a destination when they press Save. A destination you name that has
no extension gets the one your application uses (section 4.3); the input file
never does.

## 3.2 What you get back

**Cases 1 and 4** answer with the return value of `edit`:

```python
saved = edit(AppConfig(), in_file='app.json')
```

**Cases 2, 3, 5 and 6** have no moment at which they could return anything, so
they answer through `on_close` and `saved_config`:

```python
panel = TkEditorPanel(AppConfig(), area=area, on_close=session_ended)
...
saved = panel.saved_config
```

Either way the value is **the configuration object that was written, or
`None` when the session ended without a save**. Both are ordinary outcomes and
neither is an error.

`on_close` may be `None` for an application that reads `saved_config` some
other way.

## 3.3 Your own object is never modified

The editor works on a copy. The `AppConfig()` you handed over is still holding
the values it started with, even after the user has saved. What reached the
file is the object you are given back, and that is the one to go on with.

This is why the outcome is handed to you rather than expected to be found in
the object you passed.

## 3.4 The other three things a panel offers

| Member | For |
| --- | --- |
| `close(ask_about_unsaved=True)` | Your own way out — a menu entry, a button, a step of your own workflow. |
| `saved_config` | What the session wrote, `None` until it writes something. |
| `model` | The `EditModel` of the session, for an application that wants more than the outcome. |

`EditorScreen` adds `panel`, which is the editor widget inside it.

---

# Part 4 — Reference

## 4.1 What can go wrong, and what you have to catch

| Raised by | When | What to do |
| --- | --- | --- |
| `edit_cfg_json.ConfigLoadError` | All seven, when `in_file` cannot be read as this class: not there, not JSON, or refused by the class. | Catch it and say so. Never let the user get an editor quietly showing defaults instead of the file they asked for. |
| `ValueError` | `TkEditorPanel`, when `parent` and `area` are both or neither given. | Fix the call; it is a programming mistake, not a run-time condition. |
| `ValueError` | `Settings(...)`, for an extension or backup suffix that names no file, a backup count below one, or one key combination given to two actions. | Fix the settings; the refusal names what is wrong. |
| `tkinter.TclError` | Case 1, on a machine with no display. | Catch it where a command may run over a plain remote shell or from a build job. A message beats a traceback. |
| `edit_cfg_json.NoEditorError` | Case 7, on a machine where no installed editor can run, and for a `ui_name` that cannot run here. | Catch it for the same reason, and note that it is the one refusal you can catch without importing a toolkit. |

`ConfigLoadError` carries the message in `str(error)` and whatever the
configuration class itself said in `error.diagnostics`.

**Everything after the load is not an exception.** A value the user types that
your validators refuse is shown at the member it is about; a save that cannot
be written says so in the editor. Your application hears about none of it, and
does not have to.

## 4.2 Keys

Every action of the editor has an attribute of its own on
`edit_cfg_json.ActionSettings`, holding every combination that runs it:

| Action | Default keys |
| --- | --- |
| `quit` | `ctrl+q` |
| `validate` | `ctrl+r`, `f5` |
| `save` | `ctrl+s` |
| `save_as` | `ctrl+shift+s`, `f12` |
| `cancel` | `escape` |
| `explain` | `f1`, `ctrl+g` |
| `fold` | `f2`, `ctrl+t` |
| `find` | `ctrl+f` |
| `find_next` | `f3` |
| `choose` | `f4` |

```python
from edit_cfg_json import ActionSettings, Settings

SETTINGS = Settings(actions=ActionSettings(quit=('ctrl+w',),
                                           explain=('f1', 'ctrl+e')))
```

- The **first** combination of a tuple is the one a footer or a menu names;
  the rest work without being named.
- An **empty tuple** takes the key away and not the action — a button and a
  command palette entry still reach it.
- Combinations are written the way Textual names keys, in lower case:
  `ctrl`, `shift`, `alt`, `meta` joined with `+`, then one character, `f1` to
  `f12`, or a name such as `escape`, `enter`, `tab`, `space`, `home`, `end`,
  `pageup`, `up`. The Tk backend translates them.
- **One combination cannot be given to two actions.** Doing so is a
  `ValueError` where the settings were built.
- A **single unmodified letter cannot be used** for any of them: the value of
  a member is edited in a field, and a user who typed a letter expects to see
  it appear.

Two things to check when you embed:

**`ctrl+q` is Textual's own quit** (cases 5 and 6). Textual gives your
application's binding the key first, so give the editor another one, or give
your users a Close of your own with `close()`.

**`priority_keys`** decides who is offered a key first. `True`, the default,
is the editor before the widget that has the focus. `False` is the other way
round, for an application whose own widget inside the editor's area has
already taken one of these combinations.

## 4.2.1 How a value with a known set of values is edited

A member holding `bool`, a member annotated with a `Literal` whose values are
all text, all whole numbers or all booleans, and a member whose
`parse_converters()` names an `Enum` hold one of a set of values that the
editor reads from the type, so the editor offers those values to be chosen
from rather than leaving the user to spell one. It is still a field
underneath, and the user switches between the two with the `choose` action
above.

```python
from edit_cfg_json import Settings

SETTINGS = Settings(choose_values=False)
```

| Setting | Default | What it says |
| --- | --- | --- |
| `choose_values` | `True` | Whether such a member **opens** as a pull-down of those values rather than as a field to type in. |

It says how the editor opens and nothing more: the user switches whenever
they like, and this answer is not asked again once they have. You need do
nothing at all to get it — the editor reads the type of the member, not
anything you declare — and `False` is for an application whose users would
rather type.

**A pull-down offers the values of that member and nothing else, and holds one
of them at every moment.** There is no unselected state and no blank entry, so
your validators will never be handed a name that is no member of your enum or
a value that is neither true nor false from one. The field is where a value is
typed, and switching back to the pull-downs is what answers for what was
typed: a beginning that only one of the values has becomes that value, and
anything else is given the value it most likely meant, which the editor tells
the user about. Most likely meant is four questions asked in this order — the
one value that a changed, added or dropped character turns the text into; the
first of the values it is the beginning of; the first of the values it is the
beginning of once a character is allowed to be wrong; and failing all three
the first value the member takes. So where your enum has `ELECTRIC`,
`MECHANIC` and `MECHATRONIC` in it, both `MEC` and `MEK` reach `MECHANIC`.
Nothing of this is a validator and none of it can produce a value that is not
one of the ones your own type declares.

**A `Literal` is checked by the editor, and by nothing else.**
`self.layout: Literal['compact', 'wide'] = 'compact'` is typed as an enum name
is — the case ignored and a beginning only one value has enough, so `wi` is
`wide` — except that a number is matched only as the number it is written as,
so `80` is never `8080`. A text that is none of the values is refused at the
member, as `tall is not one of: compact, wide`, which is a refusal the editor
makes itself, as it does for a `bool`: `config_as_json` checks no value against
an annotation. That has a consequence you may want a validator for. Your class
reads a file holding `"layout": "tall"` without a word, so the editor opens it
and refuses `tall` at the member, and while values are chosen it gives the
member the value it most likely meant and tells the user; an application that
reads the file itself is told nothing. A `Literal` whose values are of more
than one kind, such as `Literal['auto', 0]`, is a type the editor can make
nothing of, below.
A properly designed class deriving from `config_as_json.Config` with
a `Literal` attribute has a validator defined to validate the value of the
`Literal`.

One thing is worth knowing if your application writes into the model between
building it and showing it, which `EditModel.set_text` allows: such a value is
settled the same way when the editor builds its widgets, silently, because
there was no user action to attribute it to.

## 4.2.2 The type every row says

Every row says the type it holds, between its name and its value, in the words
of a Python type hint: `str`, `int`, `list[str]`, `Colors`, `None`. It is read
from the annotations of your class — `self.retries: int = 3` inside `__init__`
is read from the source of the class, and a dataclass or a class level
annotation is read with `typing.get_type_hints` — and the value answers only
where nothing usable is annotated. So annotate every member: a member with no
annotation, one whose annotation will not resolve at runtime (a name imported
under `if TYPE_CHECKING`), and one annotated with a type the editor can make
nothing of (`tuple`, `set`, `Any`, a `Literal` of mixed kinds) all show the
type their value happens to have, with a line below them saying that is where
it came from.

The column shows the one type a row holds and is cut at 40 characters, so a
union such as `Optional[str]` or a long type such as
`dict[str, StageConfig | str | dict[str, int]]` is said whole on the line below
the row.

**Where a member is offered more than one type and the editor can make a value
of at least one of them besides `None`, the user chooses between them.**
`self.width: int | str = 80` takes either a number or a text, and the column
is a pull-down of the two: the text in the field is read as a value of the
type chosen. `Optional[str]` is `str | None` and `Optional[list[str]]` is
`list[str] | None`, so `None` is chosen in the same pull-down. A plain value is
a text, a number, true or false, an enum or a `Literal`.

**A nested object is chosen in the same pull-down.** What a place
`nested_configs()` puts an object at may hold is what that declaration says,
whatever the member is annotated with: an `OPTIONAL_MEMBER` and a key that
`DICT_VALUE_BY_KEY` names are `StageConfig | None`, and a `MEMBER` is
`StageConfig` alone, because `config_as_json` refuses `null` there. Choosing
the class constructs a new object of it — through the `factory_function` of
the declaration where it has one — holding the values your class declares, and
choosing `None` takes it away; there are no add and remove controls for it. A
class the editor cannot construct is offered only while the place holds an
object of it. Every other key of a `DICT_VALUE_BY_KEY` member is not offered
the class at all, because `config_as_json` makes one only at the keys you
declared.

**A type the editor cannot make a value of is offered only where it must be.**
A class of your own whose JSON kind only its converters know, such as `Path`,
is left out beside a type the editor can make, unless the member holds a value
of it: `Optional[int | Path]` holding `5` is offered `int | None`. Where
nothing else could be chosen, as in `Optional[Path]`, the member stays an
ordinary field, as it always was. Switching keeps what still fits — the number `80`
becomes the text `80` — and gives the empty value of the new type otherwise,
which a list or a dict on either side of the switch always is. The choice lasts
until a validation pass leaves a value it does not fit, so a validator of yours
that turns `"7"` into `7` makes the row an `int` again, and the editor shows the
type your validator chose.

**A container chosen is what its elements are made of.**
`self.jira_column_map: dict[str, list[str] | list[list[str]]]` lets each entry
be a list of text or a list of lists of text, and `[]` is both: the type the
user chose is what decides whether **Add** on an empty entry adds a text or a
list of text, so it is kept for as long as the value fits it. A new element is
still copied from what you declared or what the container holds (section 4.9 of
the design), but only where that is a value of the type chosen, so a default
you wrote for a `list[str]` entry is not copied into a `list[list[str]]` the user
chose for it instead. Worked example:
[e20_union_types.py](../examples/src/example/e20_union_types.py).

**A type your class would refuse is not offered either.** `Config.check_dict_parse`
matches a file against the object your class parses it into, and refuses a
dict where that object holds something else and anything else, `None` among
it, where it holds a dict. So `Optional[dict[str, int]]` is offered `None`
alone where your object holds no dict, and the dict alone where it holds one.
That check does not reach inside a member you name in `_unchecked_dicts`, a
member `nested_configs()` names or anything below a list, and there every
declared type is offered. Separately, `config_as_json` hands every
value of a member with a parse converter that is not already of the type the
converter makes to that converter, and `Config.get_converter_dict` refuses
anything that is not text. So `Colors | int` is offered `Colors` alone, and
`Optional[Colors]` is offered `None` only where `_omit_none_from_json()` names
the member, because `config_as_json` converts nothing for a member it leaves
out. The line below the row says which type was left out and why. If your
application really accepts more, give the member a converter that takes it:
the editor runs your converter, exactly as it does for a field losing the
focus, and offers what it accepts.

`edit_cfg_json.TypeOption`, `MemberRow.types`, `MemberRow.chosen_type`,
`MemberRow.type_choosable`, `row_type_text`, `row_type_texts`,
`row_type_choices`, `row_chooses_type`, `type_column_widths` and
`EditModel.set_type` are what a user interface of your own reads it from and
chooses with (section 4.6).

## 4.3 The files a save writes

The editor is asked to write your application's files, so the naming is
yours to decide:

```python
from edit_cfg_json import Settings

SETTINGS = Settings(file_extension='.cfg', extension_enforced=True,
                    backup_suffix='.bak', backup_count=3,
                    confirm_overwrite=True)
```

| Setting | Default | What it says |
| --- | --- | --- |
| `file_extension` | `None` | What a configuration file of your application is called. `cfg` and `.cfg` mean the same thing. `None` is no opinion. |
| `extension_enforced` | `False` | Whether a file name with another extension is refused. Says nothing while `file_extension` is `None`. |
| `backup_suffix` | `.bak` | What the file about to be overwritten is kept as. Added to the whole name, so `x.cfg` becomes `x.cfg.bak`; `~` and `.old` are the other shapes. `None` keeps nothing. |
| `backup_count` | `1` | How many are kept, newest first. Two or more are numbered from `_1` and rotate. |
| `confirm_overwrite` | `True` | Whether the user is asked before an existing file is overwritten — once per destination per session, at the moment the previous content would stop existing. |

A session that has already written a destination is not asked about it again:
that is the user's own earlier save being overwritten.

## 4.4 Letting the person running your application decide

Everything in 4.2 and 4.3 is also a configuration class,
`edit_cfg_json.SettingsConfig`, so it can be written in a file and edited in
this editor like anything else. There are two ways to offer that.

**As a member of your own configuration**, which is what an application with
one configuration file wants:

```python
from config_as_json import Config, ConfigNesting, ConfigNestingKind, \
    NestedConfigs
from edit_cfg_json import Descriptions, SettingsConfig, described_below


class AppConfig(Config):
    """How this application runs its pipeline."""

    def __init__(self, ...) -> None:
        """Initialize the configuration with its default values."""
        self.name: str = 'nightly'
        self.editor: SettingsConfig = SettingsConfig()
        super().__init__(...)

    def nested_configs(self) -> NestedConfigs:
        """Say that the `editor` member holds one object of that class."""
        return {'editor': ConfigNesting(kind=ConfigNestingKind.MEMBER,
                                        config_type=SettingsConfig)}


DESCRIPTIONS: Descriptions = {
    ('name',): 'What this pipeline is called in the logs.',
    ('editor',): 'How the configuration editor of this application behaves.',
    **described_below(('editor',))}
```

and then hand `config.editor.as_settings()` to the editor as its `settings`.
`described_below` puts what `SettingsConfig` says about its own members under
the member holding it, so your users get the explanations without you writing
a sentence per setting and keeping it up to date with a library you do not
own.

[e17_settings_config.py](../examples/src/example/e17_settings_config.py) is
this written out in full.

**As a settings file of its own**, which is what section 1.4 already
described: `edit_cfg_json.load_settings` and `edit_cfg_json.settings_file`
are the same five-place lookup the programs use, available to your
application.

A settings **file** of its own need name only what it changes, and so may a
settings **block** inside your own configuration, unless you load it with
`LoadPolicy.STRICT`. What a block leaves out is then filled in from what
`SettingsConfig` declares, and marked.

**One of these settings is not about the editor's behaviour but about which
editor.** `ui_priorities` is what case 7 and the `edit-cfg-json` program read
before anything is opened: an entry per `--ui` name, over what the user
interface reports about itself, so a user who prefers the terminal on a
machine with a display writes one line and every program of this library opens
the one they meant. Zero takes an editor out of the choosing without
uninstalling it, and a name that is not installed here is ignored, because the
same file is read on more than one machine.

```json
{"ui_priorities": {"textual": 20}}
```

**`settings` may be a callable** rather than a `Settings`, and is then asked
again at each point where an answer is used. What that is really for is an
application that has not got its settings ready at the moment it builds the
editor — key combinations are read once, when a backend builds its bindings,
the file name settings at every save, and `choose_values` until the user
switches for themselves.

## 4.5 Testing an application that embeds the editor

The two things worth knowing, both of which the examples in this repository do
in [examples/test/test_example/](../examples/test/test_example/):

**Tk.** Replace `Tk.mainloop` with what a user would do next. The editor's
widgets are ordinary Tkinter widgets below the frame or window it built, so a
button is found by its text and pressed with `invoke()`. Skip on
`tkinter.TclError` for a machine with no display, and stub out `grab_set` and
`grab_release` — a real grab in a test suite holds the machine it runs on.

**A Tk too old for the operating system** — older than 9.0.5 on macOS 27 and
later — is warned about whenever the editor opens, first on stderr and then in
a pop-up, once per process. A pop-up in a test run blocks it, and some Tk
tests hang on such a Tk, so `edit_cfg_json_tk.old_tk_pytest` gives a test
suite both cures: a conftest.py that imports its `pytest_configure` and
`pytest_runtest_setup` (or calls `register_old_tk` and `skip_on_old_tk` from
hooks of its own) gives the warning on stderr only, before the first test,
and skips every test marked `@pytest.mark.hangs_on_old_tk` on such a Tk. The
conftest.py of
[examples/test/test_example/](../examples/test/test_example/conftest.py) is
the whole of it. The same check is `edit_cfg_json_tk.bad_tk_version_for_os`
and `edit_cfg_json_tk.warn_if_bad_tk_version`, for an application of your own
that wants to ask or warn before it opens anything.

**Textual.** Replace `App.run`, or drive your own application with
`app.run_test()` and a `Pilot`. The editor's own widgets carry identifiers, so
a field is reached by query and a key by `pilot.press`.

**Neither needs the editor at all** for the parts of your application that are
about the configuration rather than about editing it.
`python3 -m edit_cfg_json.dump` (section 1.5) exercises a load, a validation
and a save with no display and no terminal, which is what a build job can run.

## 4.6 If you want a user interface neither package gives you

`edit_cfg_json.editor_model` builds the session — read the input file, build
the model — on the same keywords as Part 3, and answers with an `EditModel`.
`edit_cfg_json.EditorBackend` is the one-method protocol that
`edit_cfg_json.edit` runs it in, and `edit_cfg_json.DumpEditor` is a small
backend that prints the model once and returns. Between them they say what a
backend really is, which is anything with a `run_editor` method.

**Registering it is what makes it findable.** A package naming one
`edit_cfg_json.UiBackend` in the `edit_cfg_json.ui` entry point group is
discovered by the `edit-cfg-json` program and by `edit_in_ui`, with nothing
added to the core, and that registration says what `--ui` calls your user
interface, whether it can run here, how good an editor it is where a machine
can run more than one, and how one of its backends is made:

```toml
[project.entry-points."edit_cfg_json.ui"]
qt = "edit_cfg_json_qt:QT_UI"
```

That is a bigger job than the seven cases above and is not what this guide is
about; [detailed_design.md](detailed_design.md) section 8 is.

---

# Part 5 — A checklist

1. Write the `config_as_json.Config` class, annotating every member. It is
   the whole schema, and the annotations are what every row says its type
   with (section 4.2.2).
2. Open it with `edit-cfg-json-tk --module ... --class ...` and look at it
   (Part 1).
3. Write the `Descriptions` mapping for the members whose purpose a name does
   not give away, and try it with `--descriptions` (section 1.3).
4. Decide the file naming and the keys, try them with `--edit-settings` and
   `-c`, and turn the answers into one `Settings` in Python (sections 4.2 and
   4.3).
5. Find your situation in the table in Part 2 and write that one call. A
   command with no user interface of its own is case 7 unless it has a reason
   to insist on the window or on the terminal.
6. Handle `ConfigLoadError`, and `NoEditorError` in case 7 (section 4.1).
7. Use the object you are given back, not the one you handed over
   (section 3.3).
8. Point your own users at [end_users_guide.md](end_users_guide.md), or lift
   the part of it that matches the editor you chose — it is written to be
   liftable, and it says what to check before you publish any of it.
