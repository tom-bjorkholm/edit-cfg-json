# Design of edit-cfg-json

This document records the design of the folding configuration editor built on
top of [`config-as-json`](https://pypi.org/project/config-as-json). It
describes what this library is and why it is built this way, as it is now. It
is a design document, not an API reference. Where it states a fact about
`config_as_json`, the source is that project's own documentation, examples and
implementation:
[github.com/tom-bjorkholm/config_as_json](https://github.com/tom-bjorkholm/config_as_json).

## 1. Purpose and scope

An application whose configuration is a `config_as_json.Config` object should
be able to hand that object to this library and get a usable folding editor,
without writing any UI code and without describing its configuration schema a
second time.

The library provides:

- a UI-agnostic core that discovers the editable structure by
  introspection and owns all editing, validation and file handling
- a Textual (terminal) editor
- a Tkinter (desktop) editor
- a very limited non-interactive backend, shipped by the core, which
  prints the model once and returns
- the choosing of the user interface an editor opens in, where the caller
  named none: every installed backend registers itself and says whether it
  can run here (section 8.1)

The application supplies its `Config` object, optionally a loader callable,
optionally an input file name, an output file name, and a mapping of
per-attribute descriptions.

The editor has no opinion about what the filename extension shall be for input
or output files. Some applications use `.cfg`, some use `.json`, and other
extensions are in use as well.

### 1.1 The two interactive editors are what this library is for

The Textual editor and the Tkinter editor are the product. Wherever this
document says what a feature does, it says what it does in a window or in a
terminal: which control the user presses, what appears below which member, and
what changes when the focus moves.

The non-interactive backend offers no field to type into, no control to press,
no focus to lose and nobody to answer a question, so a printout can show what
the model holds and never what an editor does. It is good for two things:
exercising a feature over the core and backend API on a machine with no
display, and running a short sequence of editor actions and printing what they
left behind. It is `DumpEditor` in the core, `--ui dump` in the examples of
this repository and in the launcher, and the backend of the
`python3 -m edit_cfg_json.dump` utility (section 8.3). It registers itself
under the priority that is never chosen without being asked for by name, so no
run that asked for an editor is ever given it (section 8.1).

**When describing functionality it must be described focusing only on
interactive editors**. Describing functionality using `DumpEditor` or
`python3 -m edit_cfg_json.dump` is plain wrong.

## 2. Repository and package structure

Three folder trees in this repository, each building its own package.

| Distribution | Import name | Depends on |
| --- | --- | --- |
| `edit-cfg-json` | `edit_cfg_json` | `config-as-json` |
| `edit-cfg-json-tk` | `edit_cfg_json_tk` | `edit-cfg-json` |
| `edit-cfg-json-textual` | `edit_cfg_json_textual` | `edit-cfg-json`, `textual` |

### 2.1 Why three distributions

The core is a base for third-party UI implementations, and a third party needs
a package to depend on, a version to pin, and a published API contract.
Reinforcing reasons: a Qt or web backend is a likely later extension, and a
third-party `edit-cfg-json-qt` is then symmetric with the two in-house ones;
and the Tk editor must be absent, not merely unimported, where Tk is missing.

### 2.2 Naming

Flat sibling distribution names, not a PEP 420 namespace package. A namespace
package would allow `edit_cfg_json.qt`, but flat names give the same symmetry
without the namespace-package pitfalls (no top-level `__init__.py`, so no
re-exports; a stray `__init__.py` silently breaks resolution; mypy and pylint
handling is fragile, which matters under this repository's strict checkers).

### 2.3 Versioning and build configuration

- `BuildSpec.identical_versions` stays at its default `True`, so the three
  packages release in lockstep and the compatibility matrix is one-to-one. The
  version of each package is in its `setup.py`, because `pyproject.toml`
  declares it `dynamic`, and the build refuses a build in which the three
  differ.
- The UI packages pin the core with a compatible-release constraint and not
  with an exact one, so a core patch release does not strand them.
- The three packages follow semantic versioning (section 2.5), a promise
  third-party backend authors need more than the in-house backends do.
- `BuildSpec.package_folders` stays unset; the three `pyproject.toml` files are
  auto-discovered.
- `additional_venv_packages` in `custom_build_tools/custom_spec.py` is unset
  and would be redundant: the step that creates `./venv` installs the declared
  dependencies of the discovered packages, minus the three internal ones.
- Tk tests are split into three categories with different display
  requirements. See section 10.

### 2.4 The public API contract

- Everything a UI backend needs is re-exported from
  `edit_cfg_json/__init__.py`. Everything else is internal and may change
  without a major version bump.
- The two in-house backends import only from the top-level `edit_cfg_json`,
  never from its internal modules; otherwise the public API will be
  under-designed and the first real third-party backend will discover it.
  Enforced by a test that walks the backends' imports.
- The core must never import `tkinter` or `textual`. Enforced by a test that
  imports the core with both blocked in `sys.modules`; separate wheels do not
  catch a wrong-direction import on their own, because all three packages are
  installed into the same venv at test time.
- A backend package says that it exists by registering one `UiBackend` in the
  `edit_cfg_json.ui` entry-point group (section 8.1), and that group and that
  class are as much part of the contract as the protocol is: a third-party
  backend is then discovered and opened by the launcher and by an application
  that names no toolkit, with nothing added to the core.

### 2.5 What a release promises

**The three packages follow semantic versioning**, which is the promise
section 2.3 says third-party backend authors need. What the promise is about
is exactly the public half of the split in section 2.4: a name that
`edit_cfg_json/__init__.py` or a backend's own `__init__.py` re-exports is not
removed, and what it means is not changed, without a major version. Everything
else stays internal and may change in any release.

It is written down once for whoever reads it before depending on a package:
`readme_parts/project_status.md`, which is part of all three generated readme
files and therefore of all three PyPI pages.

### 2.6 Shared type aliases

Aliases use the `type` keyword. Two rules keep them from multiplying:

1. **Never alias what `config_as_json` already exports.** `JsonType`,
   `PathOrStr`, `ConfigPath`, `ValidationPlan` and `NestedConfigs` are
   public there and are used under those names here.
2. **Each alias is declared exactly once**, in one module of the core,
   re-exported from `edit_cfg_json`, and imported from there by both
   backends. An alias for the same type declared again in another file
   is a defect, not a style preference.

The two aliases the design needs:

```python
type Descriptions = Mapping[ConfigPath, str]              # section 4.3
type SettingsSource = Settings | Callable[[], Settings]   # section 9.4
```

Buffer leaf values are `config_as_json.JsonType` under rule 1.

## 3. Design principles

1. **Validate by running validators, never by introspecting them.**
   Any application may define its own `MemberValidator` subclass with
   arbitrary rules. Reading constraints out of a known set of validator
   classes would work for those classes and silently fail for the rest.
   Running the real validation plan is correct for every validator that
   exists or will ever exist.
2. **The default instance is the schema.** A `Config` constructed with
   no JSON source holds its declared defaults. That is the same source
   the library itself uses when it checks parsed dictionaries.
3. **Ownership segments the tree.** The fold boundary, the validation
   boundary and the serialization boundary are the same line: the edge
   of a nested `Config` object.
4. **Incompleteness is safe.** Anything the introspection cannot infer
   degrades to a free-text field plus validate-on-demand. The editor
   stays correct and becomes only less pleasant. This is what makes
   principle 1 affordable.
5. **The editor never mutates the caller's `Config` object.**

## 4. The model

### 4.1 Node tree

The model is a tree of nodes segmented by config ownership. A nested `Config`
object is a first-class node with its own type, docstring and validity state;
ordinary JSON structure lives inside the ownership region of the config object
that owns it. This mirrors `child_owned_paths` and the `serialize_converters()`
ownership rule of `config_as_json`, and reusing the library's own segmentation
is what makes section 6.2 work.

Sources of structural information, in order of authority:

| Source | Provides |
| --- | --- |
| `nested_configs()` | Which members are nested configs, their `ConfigNestingKind`, their `config_type`, any `factory_function` |
| Default instance | Every attribute name and its default value |
| The declaration of each member | Which types that member may hold, one per alternative of a union and `None` among them, and which types one value inside it may hold |
| `parse_converters()` | Which keys become rich Python types, and the expected parsed type |
| `serialize_converters()` | Which values need explicit conversion on write |
| `_unchecked_dicts` | Which dict members have relaxed key policy |
| `_omit_none_from_json()` | Which members are genuinely optional |

**Ordinary JSON structure is a tree of rows.** A member holding a list or a
dict is one row, and every value inside it is a row of its own, indented once
per container, with a field at every value. The container row has no field and
says how many rows it holds instead. A change inside a container is a change of
the member whether it is folded or not.

**A value inside a container is addressed by the path to it.** A list element
is addressed by its index written out, so `('retry_delays', '0')` is a path and
`('retry_delays', '[')` is the selector for every element of that list. The
index notation is the editor's own, because `'['` is `config_as_json`'s step
for every element and it has none for one of them; a dictionary key beginning
with `'['` is reserved there and is never a path step here.

**What a container holds is shown in the order the file has it**: the order a
list holds its elements, and the sorted order of a dictionary's keys.
Declaration order applies to members only, since a dictionary key has no
declaration to read.

**A nested configuration object is a node of its own.** It serializes as a dict
and it is not one: it has a class and a docstring of its own, its members are
the rows below it in the order that class declares them, and its row says the
class rather than how many entries the dict has.

**Where those objects are is asked as a path and not as a member name.** The
ordinary shape is a *list* of nested objects each holding a dict of more of
them, which is what `ConfigNestingKind` says: `LIST_ELEMENT` and `DICT_VALUE`
declare that every value *inside* a member is an object, and
`DICT_VALUE_BY_KEY` declares one named key of it. The member holding them is an
ordinary container, and each object inside it is one node with rows of its own.
A nesting kind changes **what a nested node offers** and never **how the tree
is built**, so one walk answers for every kind; what does ask more of a node is
a container gaining and losing elements (section 4.9).

**That walk goes over the object and matches no selectors**, because
*ownership is asked of an object*: `parse_converters()`,
`_omit_none_from_json()` and the declaration order of the members belong to an
instance, while a declaration says only which class was expected. So the object
answers with the absolute path of every nested object there really is and with
the object at it — which tells the truth where a `factory_function` answered
with a subclass, and distinguishes an `OPTIONAL_MEMBER` holding an object from
one holding none. The `'['` selector keeps its meaning in the description
mapping (section 4.3).

**Ownership is the rule for everything inside such a node**: a converter
belongs to the class that owns the subtree, which members may be left out of a
file is that class's to say, and the members are ordered as that class declares
them and not as the sorted dictionary it writes. Only the description mapping
crosses the boundary (section 4.3).

**A declared member that holds no object is a row whose type says `None`.**
It cannot be edited, because no text typed into a field becomes a
configuration object; making one is choosing its class in the pull-down of its
types (section 4.12), which constructs one. **What a place where a declaration
puts an object may hold is said by that declaration**, not by the annotation of
its member, because the declaration is what `config_as_json` constructs the
object by and refuses `null` by: the class it names, and `None` beside it for
an `OPTIONAL_MEMBER` and a key `DICT_VALUE_BY_KEY` names. So an unannotated
optional member is still `StageConfig | None`, and a `MEMBER` annotated
`Optional[StageConfig]` is `StageConfig` alone. A class the editor cannot
construct is not offered at a place that holds none of it, and that row alone
says which class is missing, because nothing can be chosen there.

**A member that its class leaves out of the file has a row all the same.** A
class that lists a member in `_omit_none_from_json()` writes nothing for it
while it holds nothing, so the members it left out are added back holding
nothing. Otherwise a file with no key for such a member would be the file in
which that member could never be given a value — and that is the file the
application ships, since a member is optional because it is usually absent.

**A key that `DICT_VALUE_BY_KEY` names has a row on the same terms.** Nothing
in `config_as_json` requires the file to have that key; what it refuses is the
key holding something other than an object of the declared class. So the key is
a place holding one object or nothing, exactly as an `OPTIONAL_MEMBER` is, and
it is added back holding nothing: a key with no row could never be given an
object again. Every other key of that dict is an ordinary entry (section 4.9).

**So the tree differs from the file in one direction and the buffer in the
other.** Reading adds those members and keys holding nothing; writing them back
to the class takes them out again, so a validation pass is given the document a
save would write. Passing `null` instead would reach a verdict about a document
no save produces, and a class is free to make something of a key it does not
find — the rules of section 5.3 are given the keys of the document before
anything else looks at them.

**What a validator inside a nested object refuses is attributed by asking that
object on its own.** Such an object validates itself while the whole
configuration is parsed, so the object that could name the refused member is
one the editor never holds, and section 6.3 does not reach inside because
`parse_json` constructs the nested objects. Applying the subtree of the buffer
to the object that owns it does reach it (section 6.2).

A list of nested `Config`s, each having a dict of nested `Config`s, is the
normal case; a trivial configuration of scalars is the exception.

**Where the declared type of a member is read from.** `self.story_points: int
= 5` inside `__init__` is a PEP 526 annotation on an instance attribute, which
Python records nowhere at runtime, so `typing.get_type_hints()` returns nothing
useful for the ordinary `Config` pattern. Three sources are asked in order, and
each covers a pattern the others do not.

1. **`typing.get_type_hints()` on the class**, which answers for the dataclass
   pattern — `e04_third_party_class.py` of the
   [`config_as_json` examples](https://github.com/tom-bjorkholm/config_as_json/tree/master/example/src/example)
   is one — and for any class level annotation.
2. **The source of the class**, parsed with `ast`, taking the annotation of
   every `self.x` in the whole class and not only in `__init__`, because a
   class may declare its members in a method of its own. A class further up the
   MRO is asked in its own right, because its own module is where the names of
   its annotations mean something.
3. **The value the member held when the file was last agreed with**, which
   answers wherever the two above say nothing (section 4.2).

**Nothing is evaluated by this library.** An annotation read from source is a
text handed to `inspect.get_annotations`, the standard library's own resolver,
which does what `typing.get_type_hints` does in the namespace of the module the
class was written in. An annotation in
quotation marks is unwrapped first, so a forward reference resolves to what it
names.

**Every one of the three is optional, and that is the point of having three.**
A class defined interactively, by `exec` or inside a frozen program has no
source; an annotation naming something that exists only while a type checker
runs will not resolve; and a member can be assigned without an annotation. Each
costs that member its declaration and nothing else.

**What is made of the answer is the types it allows** (section 4.12): one
`TypeOption` per alternative of a union, a plain type being a union of one and
`Optional[X]` the union of `X` and `None`. Each says its text as a Python type
hint spells it, the kind of JSON value it is written as, what is inside it
where it is a list or a dict, the class it names and the values a `Literal`
allows. A class of the application's own says no kind — what it is written as
is its converters' business, so the value says — while an enum is written as a
member name and a configuration class as a dict. A declaration of which any
part is a type the editor can make nothing of — `tuple`, `set`, `Any`, a
`Literal` of mixed kinds — allows no types at all, and the value answers as it
does for a member with no annotation; a list or a dict is usable whatever is
inside it. Where the member holds a nested configuration object the object
answers for its members, and where it holds an enum the parse converter answers
for its names.

### 4.2 Edit buffer

The buffer holds JSON-compatible values at the leaves, typed as
`config_as_json.JsonType`. The user edits what will actually land in the file —
an enum is edited as its member name. It is not JSON text: the edit field shows
no quotation marks around a string, and shows `10` for both the string `'10'`
and the integer `10`. The buffer therefore holds type information beside each
leaf value.

**That type information is shown to the user**, in a column of its own between
the name of the member and its value, which reads as Python's `name: type =
value`. It is the vocabulary of Python type hints, which is the one the users of
this editor already know, and section 4.12 says what is in the column, how wide
it is and what the line below a row adds to it. An earlier version said the
kind of value in words on the line below the member and said explicitly that it
was not a label beside the field, so that a narrow window would not squeeze the
field for it; what reversed that was users asking for the type in the words
they program in, and the column is held to a width (section 4.12) so that the
field keeps the room it had.

The type metadata of a leaf is **what the class declared for that member**, and
failing that **the value that leaf held when the file was last agreed with** —
when the model was built, and again after every save. Section 4.1 says where a
declaration is read from and how little is made of it. The declaration wins
because the value cannot always answer: `self.threshold: float = 0` holds a
whole number while the member takes a number, and a member whose default is
`None` held nothing at all. Deriving the kind from the *current* value fails
the other way: a number member that is half typed holds text until its text is
a number, and it would stop being a number member for the rest of the session.

**Where the user chooses the type, the type chosen is what the text is read
by.** A row whose declaration allows more than one plain type, or a plain type
and `None` (section 4.12), holds the type the user chose, and that is state of
the buffer rather than a reading of the value: `5` is an `int` and a `float`,
so no value could say which of the two was chosen. It is kept by path the way
the fold state is — carried over when the rows are built again, moved with an
element that changes places, dropped with one that is taken out (section 4.9)
— and it is first read from the value, as the first type the value fits. Its
text is read by the type chosen, so `5` typed while `int` is chosen is a
number and while `str` is chosen a text, and half typing changes nothing:
`wide` typed while `int` is chosen is a value of the wrong type, not a choice
of `str`. **A validation pass that leaves a value the type chosen does not fit
makes the value say which type the row holds**, because a validator may change
the type of a value as well as the value, and the editor shows the type the
application made of it; `config_as_json` checks no value against its
annotation, so `wide` accepted by a pass is a `str` afterwards.

**Elsewhere, which of its types a row holds and what its text is read by are
two answers.** The type a row holds is the first of its types its *current*
value fits, in the order the declaration writes them, and a value that fits
none of them holds the first type that is not `None`. What its text is read by
is asked of the value it held when the file was last agreed with, for the
reason the paragraph above gives, so that half typing cannot change it. That is
every row whose type is not chosen: one of a single type, and one whose type
only its value says.

The kept value also answers whether the user changed the leaf. That comparison
is made on the JSON notation rather than with `==`, because Python considers
`True` equal to `1` and `1` equal to `1.0` while a file writes all three
differently. The one thing it ignores is **the order of the keys of a
dictionary**: `config_as_json` writes them sorted, so a file cannot hold two
orders, while the editor holds another order for the members of a nested
configuration object (section 4.1). Without that, every nested object would
report itself as changed by a validator the first time it was validated.

A successful save moves the kept value to what was written, so the editor stops
reporting unsaved changes and the *edited* mark of every leaf clears. That is
safe for the type question too, because only a validated configuration is ever
written. The *changed by validator* mark is deliberately not cleared by a save:
that a value is not literally the one the user typed stays true after it has
been written.

Text that is not JSON at all is kept as a string rather than refused, which is
what makes a value typable: it is invalid for most of the time it takes to type
it. The string a number member then holds is simply the wrong type, and section
6.1 reports it as one.

A field writes into the buffer on **every change and not when it loses the
focus**, because a commit on focus loss would lose the last edit whenever
saving is reached without leaving the field.

Losing the focus is however when the **conversion of one field** reports
itself. It arises with the leaves that `parse_converters()` turns into rich
Python types, an enum being the obvious one: its member name is not a member of
the enum for most of the time it takes to type it, so converting on every
change would report a failure that is not one yet. It is
`EditModel.check_field`, which each backend calls from its own toolkit's
focus-loss event — `<FocusOut>` in Tk and `Input.Blurred` in Textual. This is
**not** the validation of section 6: it is local, needs no candidate
configuration, and answers whether this text means a value at all. Both reach
the user through the same line below the member, and section 6.5 settles which
is shown when both have something to say. The answer is **kept per member and
cleared by the next edit of that member**, because the member alone answers it,
while what a validator refused is known only for as long as the rest of the
buffer stands still.

**The converter is run rather than read.** Whether a name is a member of an
enum is decided by calling the `ParseConverter` the class declared, so an
application with a converter of its own is answered by its own converter. That
is principle 1 of section 3 applied to conversion, and it is why nothing here
knows what an enum is.

**A conversion that fails is reported for the member and not as JSON.**
`config_as_json` reports a failed conversion inside the message it prints for
JSON it could not load, because the conversion runs inside `json.loads()` —
right for a program reading a file and wrong for a person editing a field. So
the conversion of every member is run *before* the candidate configuration of
section 6.1 is built, the candidate is not built at all where one fails, and a
member whose text means nothing is reported as that one member. The load path
of section 5.2 is deliberately left as it is, because a refusal the user cannot
act on inside the editor is not a field being edited.

**A member holding true or false is entered like an enum member, and so is
one declared as a `Literal`.** Neither has a parse converter — there is nothing
to convert `true` or `'wide'` into — so each would otherwise be a member whose
value has to be typed exactly and in the case it is written in, while
`config_as_json` accepts any unambiguous beginning of an enum member name in
any case at all. The values of both are a set the editor knows the whole of,
the two words of true and false and the values a `Literal` lists, and
`leaf_value.known_values` is that set: one rule rather than one per kind. A
text names one of them by the rules of an enum name: the case is ignored, a
text that is one of them is that one even where it begins another (`wide`
beside `wider`), and otherwise a beginning that only one of them has is that
value, while a beginning of two is none, which the empty text of a cleared
field always is where there are two. **A number is matched as the number it is
written as**, never by a beginning: in `Literal[8080, 8443]` the text `80` is
the number 80 and not 8080, because a number that happens to begin another is
far likelier to be a mistake than a word that does. It is read where every
other text becomes a value, on the change and not on the focus loss, so a
validation pass and a save are given the value the user meant, and the whole
word reaches the field with the refresh that follows a pass.

**What names none of them is refused at that member**, in the words an enum
member name that names no member is refused in: `yes is not one of: true,
false`, and `tall is not one of: compact, wide`. These are the two refusals of
a leaf the editor makes itself instead of running something the class
declared, and both are made from the type of the member rather than from a
rule of the application. A value is one of them only where it is written as
one of them, so `1` is not `true` and the text `8080` is not the number. One
consequence is deliberate: an application that would have accepted something
else in a member whose value was true or false, or in one declared as a
`Literal`, cannot be given one from the editor. The type of a member holding
true or false is what the leaf held when the file was last agreed with, so a
member that held a string is a text member and takes any text, and a member
that held nothing is one whose type nothing says, which is the last paragraph
of this section; a `Literal` is what the class declared. Which nodes take such
a set, and which values each takes, is therefore part of what a validation
pass is given: the values it is handed are JSON space values, in which nothing
says which member takes those values and only those, and the rows are where
the type of every leaf is kept. Rewriting the text a field shows belongs where
validation rewrites values (section 6.4).

Each leaf is addressed by a `config_as_json.ConfigPath`, so that a member
inside a list, a dict or a nested config needs no second way of naming it. The
mental model presented to the user centres as much as possible on the `Config`
objects; JSON encoding is only a way to show and edit individual leaf values.

Editing a live `Config` object attribute by attribute is rejected: a value
being typed passes through intermediate states that are not valid, rich Python
values exist only after `parse_converters()` runs, and a half-edited object
cannot be validated meaningfully. JSON-space leaves also make the validation
round-trip in section 6.1 exact.

Per-field flags carried by the model, not by the backends, so that the two UIs
cannot drift:

- **changed by validator** — set when a validation pass rewrote the
  value, cleared when the user next edits that field
- **filled from default** — set when a permissive load supplied a value
  the input file did not contain, at whatever depth: a member, a value inside
  a nested object, or a key of a dict
- **changed by the load** — what reading the input file did to this value
  (section 5.3). It is text rather than a flag, because the load records which
  rule put the value there and at which older key it found it, and a member
  that says it was read from `title` says more than one that says only that
  something happened. A member that only the comparison found says that much
  and no more. It is never set together with the mark above it, which says the
  same thing more precisely.

**The user chooses among the kinds the application declared, and never any
other.** This sentence used to say that the user never changes what kind of
value a leaf takes, and it is reversed here on purpose (step 31 of the plan).
What was rejected was a user choosing a kind; what is built is the user
choosing among the types the declaration allows, in the pull-down of section
4.12, with every type the class would refuse left out of it. A member declared
`str` takes text and there is nothing to choose; a member declared `int | str`
takes either, and which one is the user's to say.

**A member the class declared to allow no value has two states.** It holds a
value, or it holds nothing, and both are states of the member rather than texts
in a field:

- while it **holds a value** it is an ordinary field;
- while it **holds nothing** it has no field at all.

`None` is one of the types in its pull-down: `Optional[str]` is `str | None`,
`Optional[list[str]]` is `list[str] | None` and an optional nested object is
`StageConfig | None`. The pull-down says `None` while the member holds nothing
and the row says nothing more, and choosing `str` or `list[str]` gives it the
value of that type that says no more than which type it is — the empty text,
the empty list — while choosing `StageConfig` gives it a new object of that
class holding what the class declares. **How the class writes such a member
decides nothing about the two states**: `null` and a member that `_omit_none_from_json()` leaves out have the
same pair of states and the same way of moving between them, and what differs
is only the file. Both have a row while they hold nothing (section 4.1), and
the line under the member says which of the two kinds of optional it is,
because that is the difference there is.

**Whether a member may hold a dict is the class's to say, and it says it with
the object.** `Config.check_dict_parse` refuses a dict written for a member
whose value is not one — *Unexpected dictionary for X in JSON data* — whatever
keys it has and even where it has none, and refuses anything else, `None`
among it, written for a member whose value is a dict — *Not dictionary for X in
JSON data*. So a member declared `Optional[dict[str, int]]` that its class
holds nothing in is offered `None` alone, has no field and no control, and says
below its own row why `dict[str, int]` is not offered; and one that its class
holds a dict in is offered the dict alone, which takes away the `remove` whose
`null` that check refused. It is section 4.9's check one step up, and section
4.12 says where it reaches. A list has no such check, so a member declared to
hold one or nothing is given the empty list by choosing `list[str]`, and grown
from there.

**A field can therefore never put a member into that state.** Text that parses
as JSON `null` is kept as the text it is for such a member, exactly as any
other text of the wrong type is. Without that, four characters typed into a
field would take the field away from under the cursor that typed them, and the
state is one the user chooses rather than one they type. A member with no such
state reads `null` as the JSON it is.

**A member that holds nothing while its class does not allow it to** is an
editable field showing `null`: the two states exist only where the class said
there were two, and a value the class does not allow is a wrong value the user
has to be able to type over. **A member whose kind nothing says is that same
field**, one step further back: the two states exist only where the editor can
make a value for one of them, so a member with no annotation has one state
however its class writes it. Such a member is still reachable — the field takes
a value and takes `null` back again — and the moral is the one section 4.1 ends
with: annotate the members of a configuration class.

**Which nodes have the two states** is said by the types they are offered.
A node whose type the user chooses has them wherever `None` is one of those
types, which is `Optional[str]`, `Optional[int | str]`, `Optional[Colors]` —
an enum is a type the editor can make a value of, the name of its first member
— `Optional[list[str]]` and `StageConfig | None`, and that holds for a value
inside a list or a dict as much as for a member: an element of
`list[Optional[str]]` that holds `null` has no field, and is given one by
choosing `str`. `Optional[int | Path]` is one of them as well, because `Path`,
a class of the application's own that the editor can make no value of, is not
offered beside a type it can make while the member holds no path (section
4.12). A node offered `None` and nothing else holds nothing as the one state
its class would accept, with no field to type a refused value into. Every
other node has one state, whatever its declaration allows: `Optional[Path]`,
where the editor could make no value of anything but `None`, is the field it
always was, and takes the text of `null` as the JSON it is.

**`None` the class would refuse is not one of them.** `config_as_json` hands
`null` to the parse converter of a member it writes as `null`, and the
converter it ships for an enum refuses it, so `Optional[Colors]` written as
`null` is offered `Colors` alone and says why below its row; one that
`_omit_none_from_json()` names is never converted while it holds nothing, and
is offered both (section 4.12).

### 4.3 Descriptions and docstrings

Two complementary, independently optional sources of explanatory text, plus the
type of the member, which always says something.

**Class docstrings** label config-object nodes. They are read with
`cls.__doc__`, cleaned with `inspect.cleandoc()`, and split at the first blank
line into a summary and the full text. The summary is collapsed to a single
line, because where a docstring is broken is a fact about the width of a source
file and not about the text.

Use `cls.__doc__` and **not** `inspect.getdoc(cls)`: `getdoc()` inherits from
base classes, so a nested config class without its own docstring would silently
display `Config`'s — actively misleading in an editor. Check
`cls.__doc__ is not None` and show nothing otherwise.

**Which of the two a nested node shows is decided by its fold**: the whole
docstring while the node is open, the summary while it is folded, and both
under the explain toggle of section 4.4. The root configuration is never
folded, so its summary stays on its label line. A backend therefore writes that
text again on every fold and not only when the toggle is pressed: it is put
together by `row_description` rather than carried by the row, and
`row_describes` is what a backend asks before creating the widget at all.

**The description mapping** labels individual attributes, because per-attribute
docstrings do not exist at runtime: a string literal after an assignment is
discarded, and PEP 526 annotations are not recorded.

**The type of a member** says the rest, and most of it is said on the row
itself, in the column of the types (section 4.12): `int`, `list[str]`,
`Colors`. That answers the one question a value cannot answer about itself —
whether `10` in a field is the number or the text — and it is why the line
below a row no longer says *Text.* or *A whole number.*: the column says it in
the words the user programs in. What the line below still says is what the
column cannot:

- where the member holds an enum, `parse_converters()` says so and the enum
  class says the rest itself: the summary of its own docstring and the names
  it accepts;
- **the whole declaration**, as *Declared as str | None.*, where it allows more
  than one type — the column shows only the one the row holds — or where its
  one type is longer than the column and was cut;
- **that the type was taken from the value**, where nothing usable was
  declared, so that a user reading `int` beside a member with no annotation
  knows it is what the value happens to be and not what the class requires;
- **why each declared type that is not offered is left out** — the class would
  refuse it, or the editor cannot make a value of it (section 4.12) — because a
  pull-down cannot say what is not in it;
- that the class leaves the member out of the file while it holds nothing,
  from the `_omit_none_from_json()` of the class that owns it.

They are one line, joined in that order. *It may hold nothing at all.* is no
longer said: `None` among the declared types says it.

A nested configuration object says no names and nothing about where its type
came from, because its class is declared by `nested_configs()` whatever its
annotation says. What it may still say is that its declaration lets it hold
nothing, as *Declared as StageConfig | None.*, that its class is not offered
where the editor cannot construct one, and that the class above it can leave
it out of the file.

What a validator would have added — a range, a set of allowed values — stays
out permanently (section 11). The names of an enum are the type of the member;
a range is a rule about it, lives inside a validator, and is explained by the
application in words or not at all.

The names are **appended** to what the application said rather than used where
it said nothing, because writing them in two places is how one of the two comes
to be wrong. It is the **summary** of the enum docstring and not the whole of
it, because the rest is usually notes for whoever writes the application.

The description mapping is `Descriptions` (section 2.6), that is
`Mapping[ConfigPath, str]`; `ConfigPath` is a hashable tuple of `str`, so a
mapping is the natural type rather than a list of pairs. Absolute paths only;
no recursive plain-string key selector. The literal `'['` step keeps its
`config_as_json` meaning of "every list element or every dictionary value at
this point", which keeps repeated `LIST_ELEMENT` and `DICT_VALUE` nested
configs from forcing the application to repeat itself per index or per key.

**A selector says `'['` at each step it has to**, to the bottom of the shape
this library is written for: a list of objects each holding a dict of more of
them is reached by `('outputs', '[', 'parts', '[', 'width')`. A description
that names every step still wins where both address one node, so one element of
a repeated object can be singled out while every other keeps the general text.

Two deliberate divergences from `serialize_converters()`. Description paths
**cross nesting boundaries**: converters stop at child-owned subtrees because
each nested config serializes itself, while the application should not have to
know where the nesting boundaries fall. And overlapping selectors resolve in
favour of the more specific one rather than raising, because a wrong
description is a cosmetic bug and refusing to open the editor over one is not.

**Which of two selectors is the more specific one** has to be said, because two
selectors of the same length can both address one member. A step that names a
key is more specific than the `'['` step, and an earlier step decides before a
later one, so `('a', 'b', '[')` wins over `('a', '[', 'c')` for the member
`('a', 'b', 'c')`. Two *different* selectors can never tie. Nothing is
validated: a selector that addresses no member is never used.

### 4.4 Showing and hiding the explanations

Explanatory text costs a line per member, and a user who knows this
configuration by heart wants it back. So there is one toggle for all of it, its
state belongs to the model, and both backends read it there — the same rule
that holds for the marks, the title and the messages: two user interfaces that
disagreed about whether they were explaining themselves would be worse than
either behaviour.

What the toggle covers is everything written below a row, which
`row_description` puts together and `row_describes` answers for:

- **shown** — the whole class docstring; below each row, what the application
  said about that member, what the type of it says that the column of the
  types cannot (section 4.3), the docstring of the class of the object at it,
  and why it cannot be given an element (section 4.9)
- **hidden** — the summary of the class docstring, and nothing else

The summary survives hiding because it is one line for the whole
configuration. The editor **starts with the explanations shown**: an
application that took the trouble to write a description mapping wrote it to be
read. A class with no docstring of its own is shown without a label rather than
with an empty one, and so is a row that has nothing of the four above. That is
principle 4 of section 3, and it means the backends create no widget for what
can never hold anything. A member whose type says all there is to say about it
has nothing below it at all, because the type is on its row (section 4.12) and
is not under the toggle: it is part of what the row is, like its name.

**A refusal is not under the toggle** (section 6.5). Everything above is text
*about* a value, and what the application refused is the one thing on a row
that has to be read whatever the user asked to be shown.

**The toggle is one action, and each backend says so in its own way.** A button
that said "Explain" while the explanations were already there would offer
something that has been done. Tk has a button row, so it gets a tick-box: one
text, true in both states. Textual has a footer of key bindings and no button
row, so its action is *renamed* — "Explain" while they are hidden, "Hide
explanation" while they are shown — and the same name reaches its palette.

The switch between typing a value and choosing one (section 4.11) is the same
shape of action, for the same reasons, and is shown the same two ways.

### 4.5 Telling the kinds of text apart

Once the explanations are on the screen, most of what is there is not the
values. A value is what the user came to change, a description is text about
that value, and a refused validation is something to act on. They are told
apart by colour.

**What kind each piece of text is belongs to the core, and what colour a kind
is belongs to each backend.** `Emphasis` is that vocabulary: `MUTED` for text
about the values and for a state that has not been reached, `ATTENTION` for
something that has happened to a member, `WARNING` for a remark about the input
file, and `GOOD` and `BAD` for what the application accepted and refused. There
is deliberately no member for ordinary text: the values and their names are
left alone, which makes them the most legible thing on the screen. The pair
that earns the vocabulary is a description and a refusal sitting one below the
other under the same member (section 6.5).

The decisions that depend on the state of the model — what the validation, the
saving and what one nested object is on its own are shown as — are functions of
the core, because a backend could otherwise answer them differently. Whether a
save succeeded is not readable from its message, which is why
`EditModel.save_outcome` exists beside `save_message`. All three have the same
three states, and `MUTED` for the one not reached is what makes them read as
the same kind of answer about three different things.

Colour itself cannot be in the core: Textual names colours of its terminal's
theme and follows it into a dark mode, Tk has no theme to ask and needs colour
values, and neither can be expressed in the other. Each backend therefore has
one table from `Emphasis` to what its own toolkit understands.

**What a light or a dark background does to that** is answered for Textual and
open for Tk. Textual's theme colours are right in both, because the terminal
decides which theme is in use. Tk gets colour values chosen for the light
window it is given; a Tk that a platform has put into a dark mode would want
other values, which is a theming decision of the kind section 9 is for and is
left until an application asks for it. What is not left is the legibility of a
**field**, which states its own background, text and caret colour.

### 4.6 A configuration bigger than the window

A configuration of any interesting size does not fit a window, and with the
explanations shown it fits one even less. So the editor scrolls, and what
scrolls is **the label, the docstring, the load message and the members**. The
search of section 4.10, the validation verdict, the saving line and the buttons
or the footer stay where they are: they are what a user reaches for after
editing, and a search whose field scrolled off the window would be no use at
all to a configuration this section is about.

The size of a window is the one thing neither backend can leave to the model:
Textual gives the body the height that is left over, and Tk has no scrolling
frame at all and needs the canvas, the scrollbar and the frame on the canvas
that this amounts to. Five constraints of the Tk side, none of them obvious:

- **The part that does not scroll is packed first.** Tk gives each child the
  space it asks for in the order they were packed, so packing it last would lay
  the verdict, the saving and the buttons below the bottom edge of any window
  too short for everything, where no scrolling could reach them. It is created
  second, so that the widgets are still created in the order they are read in.
- **The size the editor opens at has to be said.** A canvas asks for a width
  and a height of its own that have nothing to do with what is on it, so the
  body is measured and the canvas asks for that, up to the size of a window.
- **The body is put on the canvas at the width it will keep.** An item of a
  canvas is as wide as it asks to be unless it is told, and it is told on the
  canvas's first `<Configure>` — which arrives once the canvas has been laid
  out, and therefore once the window is up. So a body put on untold is laid
  out twice: at the width it asked for, where the paragraphs wrap little, and
  at the width of the canvas, where each of them gains a line. The height
  follows the second wrap, and that resize lands after the window is on the
  screen. On macOS the contents of a canvas keep the places they were painted
  at, so everything on it was then drawn about fifty pixels below where Tk had
  placed it, and every click over the body was delivered to the description of
  the row above the control the user was aiming at: an editor whose values
  answer nothing until the scrollbar or anything else paints it again. Giving
  the item `BODY_WIDTH` when it is created costs one line and removes the
  second layout; following the width is still wrong, for the reason above, and
  the callback that follows the canvas is what a user's resize needs.
- **A paragraph has to be told to wrap, and told before it is laid out.** A Tk
  label neither wraps nor shrinks of its own accord: text wider than the window
  is cut off. Every text of the editor that is a paragraph follows the width it
  is given; the mark of a member is the one that does not, because it belongs
  beside its field on one line, and a narrow window squeezes the field rather
  than the mark. Following is not enough on its own, because a label learns its
  width from its own `<Configure>`: a paragraph that started unwrapped is laid
  out on one line, becomes several lines high only once that event has
  arrived, and the frame around it grows a round of idle work later, and the
  frame around that one a round later again. With a window that is shown as
  soon as it has a size, the last of those rounds lands after it is on the
  screen — the same defect as the bullet above, reached the other way, and
  measured on Tk 8.6 where the rounds are slower than on Tk 9. So a paragraph
  is *started* at `BODY_WIDTH`, which is the width it will have give or take
  the indent it sits at, and follows its real width from there.
- **A window can be made too small for the editor, so the one the editor owns
  is not allowed to be.** Nothing here scrolls sideways, and the line above
  says why a narrow window loses text rather than wrapping it: a member row is
  a name, a value and what is said about that value on one line, and the
  controls below are one line each, the last of which is the Close button.
  `EditorWidgets.least_size` is what the editor asks for in width and what the
  controls alone need in height — the height is theirs because everything above
  them is reached by scrolling — and `TkEditor` sets that as the minimum of the
  window it created. It is set there and not by the widgets for the reason the
  close button of that window is: the editor never touches a window it did not
  create, so an application that mounts the editor in a window of its own is
  told the size and decides for itself what its window allows.

Textual needs none of those five: it wraps, it shrinks, and its footer is
docked. What it needs instead is that **everything on a row is a compact
widget**: a field of Textual's own accord is three cells high and grows its
border back when given the focus, so on a row of one cell the text of the field
being typed in would be laid out under the row below it. Compact takes that
border away in every state, and what is left to say that the cursor is in this
field is its background.

**Testing this needs a window that is on the screen.** Tk lays out the widgets
*inside* a frame only once the window has been mapped, so a withdrawn window
can say where the frames are and not what is in them. The rules above are
therefore tested where they are decided — the packing order, the size the
canvas asks for, the line width a label follows — and one test that maps a real
window and measures the lot belongs to category 3 of section 10.2.

### 4.7 Folding a node away

A configuration of any size does not fit a window (section 4.6), and a list of
two hundred elements fills one on its own. So a node that holds rows can be
folded to its one summary line and opened again, and **which of them are folded
belongs to the model**, by the same rule as the explain toggle of section 4.4.
Every row carries whether it is folded and whether it is shown, so that neither
backend works out for itself what folding hides. What can be folded is **a node
that holds rows** and not "a container", which makes a nested configuration
object one of them as well.

**Folding a node also asks every configuration object at or inside it about
itself** (section 6.2), and so does opening one: changing how much of a node is
shown is the moment the user is looking at it.

**A region and not the one node that was folded.** A list and a dict have
nothing to say about themselves, so asking only the folded node would ask
nothing at all where the member holds several configuration objects. What a
fold answers is not *what is this node* but *what is being hidden*, and what
such a container hides is every object in it. What it finds is put on their
rows. A container of plain values is asked nothing.

**The editor opens with a container open unless opening it would flood the
window.** A container is folded at the start when the rows it would add are
more than `OPEN_AT_MOST`, counting everything inside it and not only its direct
children. It is a number the editor chooses for itself and not a setting, by
section 9.6.

**Two ways of asking for it, and they answer different questions.** A control
on the row of each container folds that one; one action of `Settings` folds or
opens all of them at once. The action folds while anything is open and opens
everything once nothing is, so a press always changes something, and each
backend names it for what the next press will do — Textual by renaming the
action and Tk by renaming a button rather than by a tick-box, because a partly
folded configuration is neither of the two states a tick could show.

**A configuration with nothing to fold is offered nothing**: no action, no key
and no column for the controls, because the column would be width taken from
the values for nothing.

**A backend that shows the model once asks a third thing**, and it is not the
toggle: `open_all` opens every container, because what the toggle answers —
what does the next press do — belongs to a session that goes on. It takes
`no_more_folding`, which also stops a container that appears later from being
folded away: such a program validates the buffer before it shows it, a pass can
create a container (section 4.8), and a new large one would otherwise be folded
after the one moment at which anything is shown. It is `--unfold` of section
8.3.3. Folding by hand still works afterwards.

### 4.8 A validation pass can change how many rows there are

`ListOrderingValidator` sorts a list and removes its duplicates, and a member
validator returns the value that is stored back into the member (section 6.4).
So a pass can leave the model with other rows than it had: the value the user
typed into may be gone. The model therefore **builds its rows again** from the
values the pass accepted, carrying over what each surviving row knew — what it
is compared against, what a validator did to it, and whether its container is
folded.

**Both backends check the paths and build their widgets again when they
differ**, because neither can write into a widget for a value that is not in
the buffer any more. They leave the widgets alone whenever the paths match,
which is every ordinary refresh, and that is what keeps the focus in the field
the user is typing into. It is also the machinery section 4.9 needs.

### 4.9 How many things a member holds

A member is a list or a dict because **how many** of them there are is a
decision of whoever configures the application. An editor that could change
every one of them and add none would be refusing the decision that the shape of
the member exists to allow, so a container can be given an element, one of its
elements can be taken out, and an element of a list can change places with a
neighbour.

**A new element is copied and never invented**, from one of three places, every
one of them the application's. Where the class declares that every element of
a list or every value of a dict is a configuration object, the declaration
names the class and a new element is one object of it holding the values it
declares — which works for an *empty* container. Where it declares no such
thing, the values the class declares for the member itself are the pattern: the
first element of them, and failing that the first element the member holds now.
That fallback makes a member the class declares nothing for extendable as soon
as a file has put something in it. **A container whose type the user chose
takes a copy only where it is a value of that type**: what the class declares
for a key that holds a `list[str]` is no element of the `list[list[str]]` the
user chose for it instead, and the declared type of the next paragraph answers
then. Every other container takes what the application wrote, which says more
about it than its declared kind does.

**Where no value says, the declared type of the member does.** `list[str]` says
that an element of that list is text, and the empty text is the one value of
that kind that says no more than which kind it is. It is asked last, because a
value the application wrote says more about what belongs in that list than its
kind does. It is not an element invented out of nothing: the kind is the
application's, read from the annotation it wrote, and only the *emptiest value
of that kind* is this library's. A member with none of the three is the one
case section 11 puts permanently out of scope — a list member with no
annotation at all, or one annotated with something the editor cannot make an
empty value of. Such a member says so and offers removing and moving.

**What cannot be done is said and not left to be discovered.** A dict whose
keys the configuration class checks cannot be given an entry, and it says so
below its own row: `Config.check_dict_parse` matches such a dict against the
keys the class declares for it while it parses, so one that gained or lost a
key would be refused by the configuration class itself. It is why a dict is
offered an entry or not according to the key policy of its class rather than
because it is a dict. The declared type does not change this and cannot:
`dict[str, int]` says what a new value would be and nothing about whether the
class would accept the key beside it. That is the whole difference between a
dict and a list here, and why the declared type answers for the empty list and
not for the empty dict.

**Which dicts those are is a question about where the dict sits, and not about
which member it belongs to.** `parse_json` applies that check once per member
and recurses from there into the dict values of that member, so it reaches a
dict only where it was applied to the member at all and where every step down
to that dict was into a dict that the object it checks against holds. Three
things stop it, and each leaves an ordinary container behind. `dict_check` is
where they are asked, and it is the same walk that says which types a node is
offered (section 4.12).

- **A member named in `nested_configs()`**, which `config_as_json` reads whole
  instead, so the check is never applied to it and never reaches anything
  inside it however deep: an entry of a `DICT_VALUE` member is one case, and a
  dict at any depth under a key of a `DICT_VALUE_BY_KEY` member that no
  declaration names is another.
- **A place named in `_unchecked_dicts`**, where the check returns before it
  looks at a key. It asks by the name of the last step and not by the member,
  so a key deeper inside another member that has such a name stops it as well;
  the editor does what the class does, and a dict at such a key is offered an
  entry that a pass then accepts.
- **A list between the member and the dict.** The recursion steps into a dict
  value and returns as soon as neither side is a dict, and a list is not one,
  so a dict inside an element of a `list[dict[str, int]]` really can gain a key
  and be read back. It is what the object holds along the path that answers and
  not the steps: a dict is free to have a key called `0`, and an index is an
  index only where the value holding it is a list.

Confirmed against the implementation of `config_as_json`, which is what this
has to be right about: a control offered where the check does reach would be
one whose result the application refuses. The sentence that says so is
**explanation and not a refusal to act on**: it is `Emphasis.MUTED`, it sits
below the node it is about with the description, and the toggle of section 4.4
covers it. Nothing is half-supported: a node that cannot be given an element
gets no control at all rather than one that refuses every press.

**A class that owns the key policy of a member says so, and such a member is an
ordinary container.** `_unchecked_dicts` is how a class takes the check above
away and defines the keys of one member with validators of its own instead, so
nothing in `config_as_json` matches that member against the keys the class
declares: the member takes an entry under a key the user gives and gives one up
again, and what a new entry holds is the same three questions a new element of
a list is answered by. The whole of such a member is unchecked and not only its
outermost dictionary, because the check returns at the member rather than
recursing into it, so a dict inside one is offered the same entry. What the
application's own validators then make of a key is the ordinary verdict of a
validation pass: the editor runs the application's rules and has none of its
own about keys.

**A member holding nothing is not grown: it is given a value** (section 4.2),
by choosing a type in the pull-down of section 4.12, and has it taken away by
choosing `None` there. That holds for a member declared to hold a
configuration object or none as much as for one that holds a text, a list or
a dict, and how the class writes such a member decides nothing: one that
`_omit_none_from_json()` names keeps its row (section 4.1), so taking its
value away is not a way of losing it. **The controls of this section are about
elements and entries alone**: `+` adds one to a list or a dict, `-` takes one
out, and nothing else has either of them.

**A member whose values are of two kinds is asked twice.** A
`DICT_VALUE_BY_KEY` declaration names one key of a dict as a configuration
object and leaves every other key of the same dict an ordinary value, so what
that member offers is two answers, in two places.

- **The named key is a place**, with the same pair of states and the same
  pull-down as a member declared to hold one object or none: it is
  `StageConfig | None`, choosing the class gives it an object of the class its
  own declaration names, and choosing `None` leaves the row and the file
  holding no such key (section 4.1). It is not an entry, so it has no `-`.
- **Every other key is an entry** of an ordinary container: the member takes a
  new one under a key the user gives, and each of them can be taken out.
  Nothing checks which keys such a member has, nor which keys anything inside
  it has, because `config_as_json` reads a member named in `nested_configs()`
  whole — so a dict held at one of those keys is a container of its own in the
  same way. What a new entry holds is the same three questions, asked of the
  entries that no declaration names: an object belongs at the keys that declare
  one, and `config_as_json` refuses one beside them, so the class is no type an
  entry is offered either (section 4.12). A member that has none of the three
  says so and keeps offering the objects its declarations name.

Asking for the named key as a new entry is refused as a key the dict already
holds, because its row is there whether the object is or not.

**A member the editor cannot make a value for is offered nothing**: one whose
kind nothing says stays the field it was (section 4.2), and one declared to
hold a dict or nothing, that its class holds no dict in, is offered `None`
alone and says why. The check refuses the empty dict before it reaches the
member whose keys it does not check, so a member of `_unchecked_dicts` that
holds nothing is not given a dict either.

**Where an object is added, an object is made**, whether by adding an element
of a container of objects or by choosing the class of a place (section 4.12).
The tree finds the nested configuration objects by walking the real objects
(section 4.1), so an element that existed only in the edit buffer would be
shown as the dictionary it serializes to, with the member order of nobody and
the parse converters of nobody. So the model's own configuration object, the
copy the caller never sees, gains the object as the buffer gains its values,
and loses it as the buffer does. Principle 5 of section 3
is untouched: it is the editor's copy that changes.

**What the editor holds about a node is held under the path of that node**, and
an element of a list is addressed by where it is, so a removal or a move takes
all of it along: what each row is compared against, which containers are
folded, what each object said about itself and which type the user chose.
Without that, removing the first element of a list would report every element
after it as edited by a user who touched none of them. **What was held for an
element that is taken out goes with it**: the element after it moves into its
path, and is not folded, or of the type chosen, because the one taken out
was. **What was held for the nodes inside a container whose type is changed
goes with them** in the same way: a switch gives the node the empty value of
its new type (section 4.12), so every node that was inside it is gone, and its
fold, the type chosen for it and a search that had got to it go too.

**A change of the elements is not a validation pass**, and the rows say so: a
row that a validation pass created is marked as one a validator wrote and a row
the user added is not. What the application makes of what was added is the
ordinary verdict.

**Where the new entry of a dict is named is the user**, because nothing else
knows. Each backend asks in the way its own toolkit asks a question — a dialog
in Tk, a modal screen in Textual — and a key the dict already holds is asked
about again rather than allowed to take the place of what is there. A list is
never asked, because an element of a list is addressed by where it is.

**The controls sit at the end of the line of the node**, unlike the fold
control, which keeps a column clear on every row. There is no alignment to
keep, so a node that offers none of them costs the values no width at all.

### 4.10 Looking for a member

A configuration that does not fit a window (section 4.6) is one where folding
is only half the answer: the other half is looking for the member you want. So
the editor has a search, and **what is being looked for is state of the
model**, by the same rule as the explain toggle of section 4.4 and the fold
state of section 4.7 — two user interfaces looking for different things, or
looking in different places, would each be right about a different search.

**It is a field that stays, and not a question that is asked and gone.** A
search is a text that is changed a character at a time with the answer moving
under it, and four controls beside it that change what it reaches; a dialog
would have to be reopened for each of those. It searches on every change of the
text, which is what makes the field worth its place.

**What is found is reachable, or it was not found.** A match inside a folded
container opens every container that hides it — the node itself is left as it
is, because a folded container is a row of its own and the row the user presses
— and each backend brings the row into view, which is the canvas in Tk and
`scroll_visible` in Textual. Opening a container asks every configuration
object there about itself, as folding does (section 4.7); a search that opened
nothing asks nothing.

**Typing brings the answer into view and moves nothing else.** The cursor stays
in the search field while the user is typing in it. Pressing Enter there, and
pressing the find next key, are what say *I have found it*: those put the
cursor in the field of what was found, so it can be typed into at once. A node
that is not edited in a field — a list, a dict, a nested configuration object —
is only brought into view, because there is nothing there to type into.

**Which node the search has got to is held as a path and not as a place among
the matches.** A validation pass can leave the model with other rows than it
had (section 4.8), so a place would be a different node afterwards; a path that
is gone is simply gone, and the next press starts again from the top. An
element that changed places takes the search with it, exactly as it takes its
fold state (section 4.9).

**Four independent answers say where a search looks**, and the defaults are
what a person looking for a member wants without being asked: the path *and*
the value, the case ignored, and a part of one of them enough.

- The **path** is the whole path and not the name alone, so `ports[http]`
  finds that one value and `ports` finds the member and everything in it. It
  is also the notation the verdict names a refused node in (section 6.5), so
  what a user has just read is what they can type.
- The **value** is the text the field shows. Only a node that has a value of
  its own is looked in for one: a list, a dict and a nested configuration
  object each have their value on the rows below them.
- The **case** is ignored unless matching it is asked for, which is the
  comparison `config_as_json` makes for the name of an enum member.
- The **whole** of the text has to match once that is asked for.

**What each of the four means is the core's words**, for the reason the type of
a member is: two backends explaining one control two ways would be explaining
two different controls. What each backend owns is the label on that control —
one or two characters, since the width of that row belongs to the field — and
where the explanation is put, which is a tooltip in both toolkits and the only
place a label that short has to say what it is.

**Tk has no tooltip**, so the Tk editor draws one: a label with a line round
it, put over the window the control is in and not in a borderless window of its
own. A window of its own is what a toolkit with a tooltip does, and macOS
rounds its corners and gives it a shadow — with a radius about half the height
of a line of text, those corners eat the first character and the last. A label
inside the window is drawn by Tk and by nothing else, so it is a rectangle with
sharp corners on every platform and every version of Tk, and it cannot outlive
the window it is in. What that costs is that a tooltip cannot reach outside the
window, so it is kept inside it and its text is wrapped. The control that goes
to the next member found explains itself the same way, because it carries the
arrow every editor draws for that rather than the two words it stands for.

Turning both places off is the one combination that can never reach a node, and
it is said as what it is rather than as *no member matches*: nothing was
compared with anything. That is a fourth thing the line about the search says,
beside where the search has got to, how many nodes it reaches and that it
reaches none.

**The four are session state and not `Settings`.** They are what the user is
doing now, not what the application knows and the editor cannot find out, which
is the line section 9.6 draws.

### 4.11 Choosing a value instead of typing it

Three kinds of member hold one of a set of values that the editor knows the
whole of, and it knows it from the type and not from anything the application
said. A member holding true or false takes the two words of section 4.2, a
member declared as a `Literal` whose values are of one kind takes those values,
and a member whose class declares a parse converter into an enum takes the
names of that enum. Such a member is **offered those values to be chosen from**
rather than left to a user who has to remember how a name is spelled.

`MemberRow.choices` is what a node takes, and it is read from what the row
already carries: `known_values` for the two words and for a `Literal`, which is
what its text is read by and a value refused by, and the converter for the
enum, which is the same reading `enum_text` makes for the line that lists the
names below the row. One reading each, so the list offered and the list read or
written cannot come to disagree. Every other node answers with no values at all, which is what
says that its value is typed: text and a number hold anything of their kind,
and a converter of the application's own says nothing about which values there
are.

**It is still a field underneath, and the user switches between the two.** What
the file holds is the text of a name, so the pull-down and the field are two
ways of making one edit, and which of them is on the screen is *one answer for
the whole editor* — the rule that section 4.4 states for the explanations, for
the same reason. `EditModel.choices_shown` is that answer and
`toggle_choices()` is the switch, and the action is shaped like the explain
action in both backends: a tick-box in the Tk button row, and a renamed action
in the Textual footer and palette.

**Which of the two the editor opens in is the application's**, as
`Settings.choose_values`, and choosing is the default: a member whose values are
known is one nobody should have to spell. That answer is read until the user
gives one of their own and never afterwards, which is a third thing a settings
callable can change beside the two of section 9.4: the key combinations are read
once and the file names at every save, and this one is read until it is
overruled.

**A pull-down offers the values its member takes and nothing else, and one of
them is selected at every moment.** There is no unselected state, no blank line
among the values, and no way for the user to reach either: a member holding an
enum takes the members of that enum, a member holding true or false takes those
two words, a `Literal` takes the values it lists, and an editor that offered
anything else would be offering to write
what the class cannot read back. Both backends are built to that rule rather
than left to a toolkit default: Tk's menu lists the values and nothing else,
and Textual's control is declared with `allow_blank=False`, which takes its
unselected state away and with it the blank line it would otherwise list.

**Nothing the user does can put a member outside those values while a pull-down
is shown**, because typing happens in the field and switching to the pull-downs
is the moment that answers for what was typed. That moment is
`settle_choices()`, and it is a third one beside a field losing the focus and a
validation pass. What each text means is `matched_choice`, which runs the
converter the class declared, and for the two words and a `Literal` takes the
value `text_as_value` has already read: the case is ignored, and a beginning that only
one member of *that* enum has is that member — which beginnings those are is a
fact about the enum the application declared and about nothing else. Such a
text is completed and nothing is said about it, because the row already says
the value differs from the file and the same completion is what a validation
pass would have made. A text that means none of them, or more than one of
them, and the empty text of a cleared field, are answered by `nearest_choice`
instead; that is the one change of the buffer the user did not make, so the
editor says so, in words the core owns and a dialog or a screen that each
backend puts, which is the shape of sections 7.2 and 7.3.

**What such a text most likely meant is four questions**, and the first of them
that answers decides. `nearest_choice` is where they are asked, and it runs no
converter and asks the class nothing: reading a text the class has already
refused is a different question from reading a name, and it is the one reading
here that is a rule of this editor, which is why it is kept apart from the one
above. The two assumptions behind the order are that the user typed what they
meant, and that where that finds nothing a single character was mistyped.

- Is there exactly one value that **one character change** turns the text into?
  Changing a character is changing what it is, adding one or dropping one,
  which are the three ways one is mistyped. Two values equally near the text
  are no answer at all, and the question moves on.
- Do the values the text is **the beginning of** narrow it down? The first of
  them is taken, so `MEC` means `MECHANIC` where the values are `ELECTRIC`,
  `MECHANIC` and `MECHATRONIC`: it begins two of them, and the first of those
  two is what it means.
- Do they narrow it down **once one character is changed**? That is why `MEK`
  means `MECHANIC` among those same three values.
- None of the above, so the **first value the member takes**, which is the
  whole of what this was before the three questions above it.

The case is ignored throughout, as it is by the reading asked before them, and
the space around the text is not part of what was typed. All four are
announced, because in every one of them the class itself refuses what the user
typed and the value is the editor's reading of a mistake rather than a
completion the class would have made — which is what keeps a silent change
meaning *your text really does name this value*.

**The settling is asked for wherever a pull-down is about to be shown**, and
not only when the user switches. While the values are typed it does nothing at
all, and while they are chosen every such member already holds one of its own
values, so it is a question rather than a change: each backend asks it where it
builds the widgets of the rows, and that is what makes the rule above hold by
construction rather than by the widgets tolerating a state they should never be
in. What it guards against is not a user: it is an application that wrote into
the model between building it and showing it, which `EditModel.set_text` allows
and the examples do for `--set`. A value that really was replaced drops the
verdict, for the ordinary reason that a verdict is about the values that were
there when it was reached.

**A file the editor opened cannot hold an enum or a boolean that is no such
value.** The application hands the editor a `config_as_json.Config` object, and
a file whose enum member is no member of that enum or whose boolean is neither
true nor false is a file that class refuses to parse; the load then fails and
there is nothing to edit (section 5.2). So those values the editor starts from
are members and booleans already, and the only thing that has ever been able to
make one of them anything else is a field being typed in. **A `Literal` is the
exception**, because `config_as_json` checks no value against an annotation: a
file can hold `"tall"` for `Literal['compact', 'wide']`, the class reads it,
and the editor opens it with `tall` refused at the member. Where the values are
chosen, the settling above then gives it the value it most likely meant and
says so, which is the one value of a file the editor changes on its own, and
it changes it in the words it uses for a mistyped one.
A properly designed class deriving from `config_as_json.Config` with
a `Literal` attribute has a validator defined to validate the value of the
`Literal`.

**A member whose type is chosen has the values of the type it holds.** A
member declared `bool | str` holding `true` is offered the two words, and once
`str` is chosen for it it is a field of text with nothing to choose from; a
member declared `Colors | None` is offered the names of the enum while it holds
one. A switch to such a type gives the member one of its values — its text
where that is one of them, the first otherwise — so there is nothing for
`settle_choices` to replace, and the rows are made again around the new type
(section 4.12), which gives the row the pull-down of its values or takes it
away. `rows_shape` says whether a row has such a pull-down, so a validator that
changes the type of a value is followed the same way.

### 4.12 The type of every row

Every row says the type it holds, in a column between its name and its value,
spelled in the vocabulary of Python type hints: `int`, `list[str]`, `Colors`,
`dict[str, list[str] | list[list[str]]]`. It is a pull-down in both backends,
and choosing another of the types in it is how the user changes what the row
holds, where the type is the user's to choose.

**The type is the user's to choose where a row is offered more than one type
and the editor can make a value of at least one of them besides `None`**:
`int | str`, `float | None`, `Colors | None`, `Literal['fast', 'slow'] | int`,
`list[str] | None`, `int | list[int]`, `list[str] | list[list[str]]` and
`StageConfig | None`. The editor can make a value of a plain value — one a
field holds: a bool, a whole number, a number, a text, and an enum with members
or a `Literal`, both of which are written as one of those — of a list, of a
dict, and of a configuration class at a place a declaration puts an object at,
by constructing one. The pull-down is active on such a row and disabled on
every other, which still says its type in the same place. `Path | None` is
disabled: the editor can make no value of a class of the application's own
whose kind only its value says, so `None` would be all there is to choose, and
such a member is the field section 4.2 says it is.

**An object chosen has rows of its own.** Choosing the class of an
`OPTIONAL_MEMBER`, or of a key that `DICT_VALUE_BY_KEY` names, gives that place
a new object of the class its declaration names, constructed by the factory
the declaration names where it names one and holding the values the class
declares, and the rows of its members appear below it; choosing `None` takes
the object and its rows away. The model's own configuration object gains and
loses the object as the buffer does (section 4.9), and a subtree badge of the
object, which has been asked nothing yet, is not shown until a validation pass
asks it. This is what *add* and *remove* were for such a place before step
31D, and `+` and `-` now mean an element or an entry everywhere.

**A container chosen has rows of its own.** Choosing a list or a dict for a row
that held something else, or the reverse, makes the rows below it again, as
adding an element does, and both backends make their rows again after any
choice. The type chosen is what the rows inside are read by: `[]` is a
`list[str]` and a `list[list[str]]` alike, so only the choice says whether the
control of that empty list adds a text or a list of text, and the choice is
kept for that reason as much as for `5` being an `int` and a `float`. A node
whose type is chosen is edited in a field exactly while it holds a plain value.

**Switching keeps what still fits.** A plain value keeps its text where that
text means a value of the new type, so the number `80` is the text `80` once
`str` is chosen and the number again once `int` is. Everything else — a text
that means no value of the new type, and `None` on either side of the switch
— is given the value of the new type that says no more than which type it is:
`''`, `0`, `0.0`, `false`, the name of the first member of an enum, the first
value of a `Literal`, `[]`, `{}`, or nothing at all. Whether a text means a
value of a `Literal` is read by the rules of section 4.2, so `wi` becomes `wide`
when `str` is changed to `Literal['compact', 'wide']`. A list or a dict on
either side of the switch keeps nothing, because nothing of a list of text is a
list of lists of text, and guessing which part the user meant would be a guess.
Nothing is remembered per type, and
the type chosen is kept as section 4.2 says. `EditModel.set_type` is how a
backend chooses one, and `--set-type PATH=TYPE` is how the example programs
stand in for a user choosing, as `--set` stands in for one typing.

**A type the class would refuse is not offered**, for one of three reasons.

**The dict-shape check.** `Config.check_dict_parse` matches a file against the
object the class parses it into, member by member and down through the dicts
that object holds, and refuses a dict where the object holds something else and
anything else where it holds a dict (section 4.2). Where that check reaches a
row, a dict type is offered only where the object holds a dict, and only a dict
type where it does; below a place named in `_unchecked_dicts`, inside a member
`nested_configs()` names and below a list it reaches nothing, and every
declared type is offered (section 4.9 says where it stops). The object asked is
the one the rows are built from, which is the model's own or one a validation
pass accepted, and an accepted one holds a dict at exactly the checked places
where the other does, so which rows may change between a dict and something
else does not change while the editor is open. It is asked of every row and
not only of one whose type is chosen, because a row offered `None` alone holds
nothing as a state, with no field to type a refused value into. A class of the
application's own whose kind only its value can say is never refused by it.

**The parse converter.** `config_as_json` hands every
value of a member with a parse converter that is not already of the type the
converter makes to that converter, and the converter it ships for an enum
refuses everything that is not text. So the converter of a row is run on the
value choosing each type would give, exactly as it is run on a field losing the
focus, and a type whose value it refuses is left out of the pull-down: `int`
beside `Colors`, whose `0` it refuses, and `None` beside `Colors` where the
class writes `null` for the member. `None` is offered where the class leaves
the member out of the file while it holds nothing, because nothing is
converted then, and an application whose own converter takes more is offered
more. It is asked only of a row whose type is chosen, because only there is a
value of another type something the user could give it, and never about a type
the editor cannot make a value of, because there is no value to ask about.

**The declarations of objects.** `config_as_json` makes an object of a
configuration class only where `nested_configs()` declares one: a dict written
anywhere else is read as the dict it is, and an object held anywhere else is
refused — `_validate_dict_by_key` refuses one beside the keys a
`DICT_VALUE_BY_KEY` declaration names. So a configuration class is offered
only where the tree declares an object, and an ordinary entry of `hooks`,
annotated `StageConfig | str | dict[str, int]`, is offered `str |
dict[str, int]`.

**A type the editor cannot make a value of is offered only where it must be**,
which is not quite a refusal of the class: a class of the application's own
whose kind only its value can say, an enum with no members, and a
configuration class the editor cannot construct at a place that holds none of
it. Such a type is offered where the row holds a value of it, because the
column has to say what the row holds, and where nothing besides `None` would be
left to choose instead. So `Optional[int | Path]` holding `5` is offered
`int | None`, and holding a path read from a file is offered all three, with
the path in a field read as the text it was written as; choosing `int` or
`None` is one way, because nothing is remembered per type and nothing the
editor makes is a path. `Optional[Path]` keeps both types, and is not a choice
(see above).

The line below the row names each type left out and why: the value the
converter refused, the dict the class holds or does not hold, that no object
is declared there, or that the editor cannot make one. A type left
out is not shown disabled, because Textual's `Select` cannot disable one option
and the two backends must not differ.

**The spelling is Python's, normalized from the resolved hint** and not copied
from the source text, so a declaration read from source and one read with
`typing.get_type_hints` are spelled alike. `Optional[int]` and `Union[int,
None]` are `int | None`, `List[str]` is `list[str]`, a PEP 695 alias is what it
stands for, and an enum or a configuration class is its unqualified name. The
three ways a union is spelled at runtime — `typing.Union`, `types.UnionType`,
and from Python 3.14 the two being one type — are all read as a union.

**The column shows the type the row holds, and the pull-down lists every type
it may hold.** A row holding nothing shows `None`, and so does a place declared
to hold a configuration object and holding none. What such a place may hold is
its declaration's to say and not the annotation's (section 4.1): a key that
`DICT_VALUE_BY_KEY` names is `StageConfig | None` whatever the values of the
dict are annotated with, because it is one the dict need not have. A
configuration class is held only where the tree has an object declared — an
object is written as a dict, and so is a dict, so `{"cpu": 2}` beside a named
key is a `dict[str, int]` and not the class — and a row whose declaration
names nothing usable shows the type of its value. The whole declaration is said on the line below the row
wherever the column cannot show it (section 4.3).

**The column ends in one place for the whole editor**, so that the values of
every row begin in one column: where the longest type any row may hold ends,
after the indentation of that row, counting every row and not only those on
the screen, so that folding moves nothing beside it. A row is indented once
per container it is inside and its pull-down is narrower by as much, because
the types of a deep row are the short ones inside a container whose own type
is long; a column of one width would end further to the right on every step
for nothing. Each backend measures the types in its own unit, a cell of the
terminal for Textual and a pixel of the font of the pull-down for Tk, whose
fonts are proportional: a Tk width given in characters is counted in widths of
`0`, and left a column of brackets and narrow letters nearly half empty. That
was settled when choosing a container was built and corrected in its review:
a choice or an element that adds rows can widen the column, as adding an
element always could, and folding never does. The column of the names before it is
one width for the whole editor by the same rule — the longest name of any
row, counting every row — and is never wider than 24 characters, as it always
was, because a name is often a key of the user's own data and one long key
would push the values of every row to the right; a longer name is cut off.
Tk measures it in pixels of the font of the names, and the place where a row
with nothing to fold has no control is exactly as wide as that control, so the
names of every row begin where their rows do. A type longer than 40 characters is cut to 40 with `…`,
and its whole text is
then on the line below. The limit is a constant of the core for now, and making
it follow the width the editor can have is a later step of the plan; no setting
says it, so the settings file format does not change (section 9.10).

**It is never hidden.** No key, tick-box or setting takes it away, so every row
says its type in the same place, and a nested configuration object, whose type
is its class, says nothing where its value would be: its value is its rows.

**The two backends build it alike.** Tk has a `Menubutton` per row, active
and in the colour of a value where the type is chosen, and disabled in the
muted colour of the explanations elsewhere rather than in the faint grey Tk
gives a disabled widget. Textual has a compact `Select`, disabled where the
type is not chosen, whose options are given as plain content: Textual reads a
text as markup, and `list[str]` would be shown as `list`. Each option is the
whole of its type behind the text the column shows, because two long types can
be cut to the same text, and the whole text is what the model is given. Both
are made again with the rows and shown again with the marks, so a row whose
type only its value says changes what it lists as its value changes, and both
make every row again after a type is chosen, as they do after an element is
added: a row holding nothing and one holding a value are different rows. A
Tk menu button is out of the order the Tab key goes in, as the pull-down of the
values is, so the key goes from one value to the next. The text rendering
writes the same thing as `name: type = value`, as `name: type, 2 elements` for
a row that is not edited in a field, and as `name: None` for a row whose type
is chosen and which holds nothing.

## 5. Loading

### 5.1 The loader protocol

The application may need to pass constructor arguments this library knows
nothing about. The loader protocol solves that with a **closed** signature: the
editor passes only the four things it owns, all keyword-only, and anything else
is bound before the callable reaches the editor.

```python
class ConfigLoader(Protocol):
    """Construct the application's Config object for the editor."""

    def __call__(self, *, from_json_data_text: Optional[str] = None,
                 from_json_filename: Optional[PathOrStr] = None,
                 ok_to_use_defaults: bool = False,
                 stderr_file: TextIO = sys.stderr) -> Config:
        """Construct one Config object from the given JSON source."""
```

This is `config_as_json.ConfigFactory` plus the one parameter it lacks, which
gives factory-constructed configurations the load-policy control
`ConfigFactory` cannot give them. There is no parameter for the hook that
reports automatic changes, because that hook is something every
`config_as_json` configuration object has (section 5.3).

When no loader is supplied, the editor derives one from `type(config)`, reading
`inspect.signature()` to decide what that class can be told — the name of the
JSON text above all, because more than one name for it is in use (section
8.3.4). **The derived loader is published**, as `derived_loader`, because an
application that needs a loader usually needs exactly this with one argument of
its own bound into it:

```python
loader = derived_loader(partial(TeamConfig, KNOWN_TEAMS))
```

It reads the signature of whatever it is given, and `functools.partial` over a
class has one. Writing the protocol out by hand stays the door for what this
cannot express, which in practice means a class chosen by looking at the JSON.

**Reading a file and the declared defaults are what need the loader**, which is
what makes it affordable: section 6.1 does not construct the class at all. The
second of the two is section 4.9's, where the values a class declares are one
of the three places a new element of an ordinary list is copied from, so a
class the editor cannot construct loses that one place and nothing else: a list
that already holds an element, or whose member carries an annotation, is
offered one all the same.

**A loader answers a call with no JSON source**, and that answer is the
configuration the editor edits when it was given no file. So a loader that
chooses its class by looking at the JSON has to name the class it uses for a
configuration that does not exist yet.

**A loader may choose the class**, and one rule makes that work: the class is
chosen when the file is loaded and the session then edits that class, because
the rows, the descriptions and the marks are that one class's. A value that
would select another class is caught by section 7's question at save time.

**A loader that ends the process is turned into a refusal.** `config_as_json`
ends the process for a file it cannot make sense of, so a loader written around
it does too, and inside an editor that would cost the user the whole session.
Every call the editor makes to a loader goes through one function, which turns
`SystemExit` into the `ValueError` every caller already reports.

**The derived loader hands the text to a constructor that takes the policy.**
Since `config_as_json` 1.9, `Config.__init__` takes a keyword-only
`ok_to_use_defaults`, and `config_as_json` recommends that a derived class
accept it and pass it on. A constructor that declares it and a JSON text
parameter is called with the text and the policy, so the class validates once,
on the values of the file. That is worth having: the validation of a class may
be costly, and a class whose declared values are not valid on their own can
then read a file. Any other class is constructed with no JSON source, which
leaves it holding its declared defaults, and `parse_json()` is then called
with the `ok_to_use_defaults` the policy asks for. That is the same rule
`config_as_json` follows for the nested objects it constructs. The signature is
read rather than guessed, as for every other parameter (principle 4), so a
constructor that takes the policy only through `**kwargs` is given the second
path, which works for every class.

The editor also reads the file itself rather than passing a file name to
`Config.read()`, which calls `file_must_exist()` and so ends the process with
`sys.exit(1)` when the file is missing, where an editor has to say so and stay
alive. The text read
here is also what section 5.3 compares against and what tells section 5.2 which
keys the file contained.

Nested configs need nothing from the application: `nested_configs()` provides
each nested `config_type` and its optional `factory_function`. One root loader
is the whole contract.

### 5.2 Load policy

```python
class LoadPolicy(Enum):
    """Policy for declared keys missing from the input file."""

    STRICT = auto()
    DEFAULTS = auto()
    STRICT_THEN_DEFAULTS = auto()
```

`STRICT_THEN_DEFAULTS` is the default: load strictly, and on failure retry with
`ok_to_use_defaults=True` and tell the user that defaults were needed. The
application can override, because whether a partially specified file is
acceptable is an application decision.

**Only a missing key is retried.** `ok_to_use_defaults` governs *missing*
keys only, at every depth, nested objects and checked dicts included.
`config_as_json` raises an exception of its own type for each fault of the keys
of a file: `ConfigMissingKey`, `ConfigUnknownKey` and `ConfigWrongShape`, all
three of them `KeyError` subclasses. The failure is classified by that type,
and no diagnostic text is ever read to classify it, so the classification is
unaffected by ROCF renaming a key before the check runs. A retry does not help
an unknown key and should not: an unknown key is a typo or a file from a newer
version, and discarding it would lose data.

**`STRICT` runs the retry as well**, because `config_as_json` checks for a
missing key before it checks for an unknown one: a file that lacks a key and
also holds an unknown one is refused for the unknown key, which is the worse
of its two faults and the one no policy can rescue. There the retry never
opens the file.

**A retry can still lack a key.** A nested object built by a
`factory_function` that does not accept `ok_to_use_defaults` is read strictly,
and so is a loader that ignores the policy. Such a file is refused with a
message of its own, rather than one saying that the file holds a key this
configuration does not have.

**A plain `KeyError` is a refused value.** `config_as_json` raises the three
types above for the keys of a file, so a `KeyError` of any other kind comes
from a validator or a converter, and it is reported as values the class
refuses.

The outcomes, each with a message of its own:

- missing keys → "your file was incomplete; these values were filled in
  from defaults" (plus the per-field *filled from default* flag). Under
  `STRICT` the same file is refused, with its own wording.
- unknown key → "your file contains a key I do not recognise"; the file
  cannot be opened
- a value of the wrong JSON shape, such as a single value where a list or an
  object is declared → the file cannot be opened
- missing keys that the retry cannot fill in → the file cannot be opened, and
  the message says that the configuration cannot fill in what the file lacks
- `ConfigBadJson` → the file cannot be read as configuration. This covers text
  that is not JSON *and* JSON whose values cannot be converted, an enum name
  that names no member being the case that arises in practice, since
  `parse_converters()` runs inside `json.loads()`. The diagnostics say which of
  the two it was. A field being *edited* reports the enum case for itself
  (section 4.2); a file that cannot be opened is not a field the user can
  correct.
- **values a validator refuses** → the file cannot be opened. `parse_json()`
  ends with `validate()`, so there is no valid object to build a model from,
  and a member validator returns the value stored back into the member, so a
  load that stopped part way through leaves it unknown which values were
  already rewritten. The user is told to correct the file in a text editor
  first.
- **a file that cannot be read, or that is not UTF-8 text** → the file cannot
  be opened. This is the editor's own message, because `Config.read()` would
  end the process (section 5.1).
- **a class the editor cannot construct** → the file cannot be opened, and the
  message names the class. Such an application supplies the explicit loader of
  section 5.1 instead.

The per-field *filled from default* flag is what `Config.kept_value_paths()`
of the loaded object answers. It names each value that the parse kept because
the file lacked it, at every depth, by the outermost absent key. The keys of
the file do not answer it, because ROCF may have renamed a key into a member
and the flag would then claim that a renamed member had been filled in from a
default; a value ROCF supplied is not a kept value either. Asking the loaded
object parses nothing again, so the application's own validators run once, on
the object that is really being edited. `LoadReport.filled_paths` carries the
paths, and `LoadReport.filled` keeps its meaning: the members the file left
out altogether. A row is marked when either of them names it, so a report built
with names only still marks its members.

### 5.3 Making automatic changes visible

Reading an old-format file applies `ReadOldConfiguration` rules, so the data
presented for editing can differ substantially from the file on disk. The user
must be told, or the editor looks broken.

**The comparison is the mechanism**: load the file, re-serialize the resulting
config, and compare that against the raw file text. Any difference means the
load changed something. It needs nothing of the configuration class and covers
all three sources of surprise — ROCF migration, normalization during parsing,
and values filled in by a permissive load. The second of those is recorded
nowhere, since a value a member validator rewrote is not an automatic change of
the kind `config_as_json` reports, which is why the comparison is the mechanism
and not a fallback.

**What the load recorded says why.** `Config.auto_change_hook()` is the hook of
the most recent parse, and `hook.changes` holds one `RocfChange` per automatic
change, saying what kind of change it was, which path of the file it consumed
and which path of the configuration it produced — what no comparison can know,
since a renamed key is simply gone from the file. The editor must **construct**
the configuration rather than receive an already-loaded one, because the load
policy of section 5.2 is decided while the file is read; the records reach it
whatever it constructs.

**Nothing is opted into and nothing is passed.** `Config.__init__` creates a
hook when the application names none, keeps by reference the one it is given,
and publishes both through `auto_change_hook()`. So a class that declares
`auto_ch_hook` and hands it on is reported on exactly as fully as the ordinary
three-keyword constructor shape that does not, and `ConfigLoader` has no
parameter for one (section 5.1). Keeping it by reference is what
`config-as-json` promises: a copy of the configuration carries a copy of the
hook, so a later parse cannot disturb what the load recorded.

**A record reaches a member or it reaches the message.** That one rule places
all of them. A record that produced a member explains that member and is shown
at it, so the mark says *read from the older key `title`*. A record that
produced no member consumed a key of the file that nothing here holds, and
joins the keys the message says saving leaves out — and a key a member did
receive is taken *out* of that list, because the comparison put it there and
the record knows better. A record that did neither supplied a value this
configuration does not write, and since the row of such a member says that it
holds nothing, the message names the value and it is named nowhere else.

**The records are versioned, and the fallback is text.** `config_as_json` steps
`DATA_STRUCTURE_VERSION` whenever what it records changes, and asks a reader to
declare the version it was written for. A future version that records something
else is not worth refusing a file over: the comparison still finds every
changed member, and what the records would have added is taken from
`print_changes`, which is version independent by contract and is shown as it
stands, never parsed.

**The comparison is canonical.** `config_as_json` writes the keys of a
dictionary sorted, so the values are compared with their dictionary keys
sorted. Everything else is compared as it is written, which is what tells `1`
from `1.0` and from `true`, as section 4.2 requires of the *edited* mark.

**A class that cannot write itself is left as it is.** The comparison reads
what the load would write, so such a class has nothing to compare — and cannot
be shown at all. The refusal stays where section 8.3.4 puts it.

## 6. Validation

### 6.1 Whole-configuration validation

`Config.parse_json` runs the entire chain: key matching, recursive dict-shape
checks against defaults, `parse_converters()`, nested-config construction, and
then `get_validation_plan()`. So a validation pass is:

> serialize the edit buffer to JSON text, apply it with `parse_json` to a deep
> copy of the configuration object of this session with a captured
> `stderr_file`, and catch `KeyError`, `ConfigBadJson`, `TypeError`,
> `ValueError`, `InvalidConfiguration`, `InvalidConfigurationValue` and
> `InvalidConfigurationType`.

The user sees exactly the diagnostics the application would see at load time.
There is no second validation implementation and no way for the editor to
accept something the application later rejects.

**The pass is asked for and never done for the user.** Tk has a Validate button
and Textual a key, because an editor that answered a question nobody put would
be reporting a mistake that is not one yet. The non-interactive backend has no
later moment in which to be asked, so it validates once before it prints.

**The class is not constructed, and it does not have to be.** Declaring the
members is the whole of what a constructor does before `parse_json`, and a copy
has that already. Copying is what makes two kinds of class editable at all —
one whose constructor needs an argument this library knows nothing about, and
one with no JSON text parameter — what keeps a session on one class where a
loader would choose another (section 5.1), and what gives the probe of section
6.3 the object it needs.

### 6.2 Subtree validation, and why folding is the natural trigger

A nested config subtree can be validated **in isolation**, by applying that
subtree's JSON to the nested object itself. **The object is copied and not
constructed**, for the reason of section 6.1, so a `factory_function` that
answered with a subclass is asked as the subclass it really is.

That makes folding and validating the same operation: when the user folds a
nested config away — or opens it again — the editor asks that object about
itself and shows the result as a badge on its row.

Two validity levels result, and the UI must distinguish them:

- **subtree-valid** — this nested config is internally consistent;
  cheap, local, available on fold
- **config-valid** — the whole tree passes, including
  `WholeConfigValidator` and `ProjectedWholeConfigValidator` steps on a
  parent that relate members *across* a nesting boundary; obtainable
  only at the root

A subtree can be valid while the root is not. That is the honest state and both
are shown.

**The badge is worded so that it cannot be read as the other one.** It says
*valid on its own*, and the qualification is the whole point: a rule of the
class above relating two objects across the boundary between them refuses the
configuration while saying nothing against either object. Whether the file can
be written is the verdict line of section 6.5. The other direction needs no
qualification: an object its own class refuses cannot be part of a saved
configuration.

**A pass the class accepted answers for every object at once**, so none is
asked again: `parse_json` builds and validates each nested object while it
reads the buffer, and the walk therefore runs only when the whole buffer was
refused. **The innermost object is asked first, and one holding a refused one
is not asked at all**, because asking it again would report one mistake once
per object it happens to be inside.

**What a nested object refuses about no member of itself is shown at that
object** and not in the block below the members, because it is about the object
and the object is a node with a row. The block keeps what is about no node at
all, which is where a rule relating two objects across a boundary belongs.

**A state that has not been asked for is shown as nothing**, the third state
that `verdict` and `save_outcome` also have. It is taken back whenever anything
inside that object is edited, which is a different lifetime from the verdict of
the whole configuration: that one is dropped by an edit anywhere.

**What the object refused is kept with the state and never apart from it.**
Keeping the state and throwing the sentences away would leave a folded object
saying that something was wrong with nothing saying what. That third lifetime
is why they are the buffer's and are stamped onto the rows rather than carried
by them, beside the fold state: the rows are built again after every pass, and
an answer outlives the rows it was given about. A folded object shows the state
and not the sentence, whose member is one of the rows that folding hid.

**A list or a dict of such objects carries the same state, about them.** It is
no configuration and can say nothing about itself, so the words differ: *valid
inside* and *refused inside*, refused as soon as one object in it is, valid
once every one has been asked and accepted, and unasked while any is unasked
and none refused. That row is the only one a folded container leaves on the
screen, and a user who folds a member out of the way is very much asking to be
told that something in it is wrong.

### 6.3 Field-level attribution

Whole-config validation alone would present the user with one block of
diagnostics. Better attribution is available without introspecting any
validator's constraints, because two things are public:

- `MemberValidationStep` is a dataclass with public `member_names` and
  `validator`
- `MemberValidator.validate_member(config, member_name, member_value,
  stderr_file)` is a public abstract method

So, given a complete candidate config, the editor runs an individual member's
validators and attributes each failure to a specific field, and custom
application validators work identically. `validate_member` receives the whole
`config` object and may inspect other members, so a complete candidate must be
built first: individual fields cannot be validated in isolation.

**Each validator is told what the real pass tells it.** The `member_name` a
member validator receives is the whole path to the member and not its local
name, so the sentence it prints is the sentence the application's own reading
of its own file would have printed. The walk therefore joins the local name
onto the path of the object being walked with `config_as_json.member_path`,
and the pass over one nested object (section 6.2) is given the path of that
object. A step about no single member is told the same path, and whether it
takes the argument at all is asked of
`config_as_json._deprecated_support.use_member_name`: a step of an
application written before paths existed is applied without it, exactly as
the library applies it. Asking is not optional politeness. Calling such a
step with the argument raises `TypeError`, which this editor reports as a
buffer that is no configuration, so the user would be told that these values
cannot be saved when there is nothing wrong with them.

**The candidate this needs cannot be held the ordinary way.**
`Config.parse_json()` ends in `validate()`, which raises at the first step that
refuses, so the object that could say which member was refused is exactly the
object a refusal keeps the editor from holding. A copy whose
`get_validation_plan` returns nothing is that object: everything else the parse
does still happens, and only the plan is left out for the walk to apply itself.
The plan is asked of the class, because it is the object that has none.

**The buffer is parsed and not assigned**, because the whole parse chain runs
on the way in: the keys are matched, the dict shapes are checked against the
defaults, the converters run, and the nested objects are built. Assigning
member by member would mean the editor applying the converters itself, and
would put a plain `dict` where a nested `Config` object belongs.

**The method is left out on the object and not on a class.** One attribute of
one copy rather than a throwaway subclass, for two reasons: it works for a
class the editor cannot construct, which a subclass does not, and it leaves the
real method where the walk needs it. `parse_json` does not mistake the
replacement for a member, because it counts the attributes that are not
callable.

**The walk differs from `Config.validate()` in two deliberate ways.** A refused
member is recorded and the walk goes on, so every member the user has to
correct is named at once; and a step about no single member is applied only
while no member has been refused, because that is the only case in which the
real pass would have reached it. A member already refused is left alone by a
later step that names it, so what is reported about it is what the real pass
would have reported.

### 6.4 Validation mutates

`Config.validate()` documents that "a member validator returns the value that
shall be stored back into the member, even if that returned value is `None`".
Validators such as `StrValidator(best_match=True)` and `StrCaseChangeValidator`
rewrite what the user typed.

A validation pass is therefore **not read-only**. After every pass the editor
refreshes its buffer from the validated object and sets the *changed by
validator* flag on each rewritten field. The rewrite is accepted silently but
is visibly highlighted; silently altering text the user just entered without
showing it would be the worst available behaviour.

### 6.5 Where a refusal is shown

What is refused about one member is shown **at that member**, and what is
refused about no single member stays in the block below them. The verdict line
names the members it was about, because a configuration of any size does not
fit a window (section 4.6).

**What is refused is addressed by a path and not by a name**, because a value
inside a list or a dict is a node of its own and two of them can share a name:
a dictionary key called `cpu` must not be told what the application said about
a member of that name.

**A path is written the way `config_as_json` writes one**: a member of a
configuration object comes after a dot and a value inside a list or a dict
comes in brackets, so `outputs[1].width` is the `width` of the second element
of `outputs`. Which of the two notations a step takes therefore depends on
what holds it rather than on the step, and `path_text` is given the paths that
hold a configuration object to answer it; `MemberRow.full_name` is that answer
worked out once per node. The editor writes it this way because the
application writes it this way: the sentence the user reads beside a member is
usually the application's own, and one naming `outputs[1].width` beside a line
naming `outputs.1.width` would be two names for one value. `text_path` is the
inverse, which is what the command line of the example programs takes; a
dictionary key holding a closing bracket is what it cannot express, as
`config_as_json` says of its own paths.

**What a member validator refused is about the whole member**, because the
whole member is what it is given: `validate_member` receives one member name,
and an editor that guessed which value inside it the validator meant would be
inventing. What one *value* can be refused for on its own is the conversion of
section 4.2.

The same sentence is therefore not on the screen twice: what the attribution
explained is taken out of the block, and the block keeps what it could not
explain — a whole-configuration validator, a key that does not match, text that
is not JSON, a class the editor cannot construct.

One member can have three things wrong with it: its text may mean no value at
all (section 4.2), the application may have refused the value it holds, or the
nested configuration object that owns it may have refused it (section 6.2).
**The first is preferred when more than one is there**, because a value that
does not exist yet has to be corrected first, and the verdict comes before what
one object said because it is the more recent of the two. They also live for
three different lengths of time, which is why they are kept apart: the first
stays true until that member is edited again, the second is dropped as soon as
anything in the buffer changes, and the third as soon as anything inside that
one object does.

A refusal is **not** covered by the explanations toggle of section 4.4. A
description is what a user who knows the configuration wants out of the way; a
refusal is the one thing on the row that has to be read. It is shown *below*
the description of the same member, so that a line which comes and goes moves
nothing above it, and it is `Emphasis.BAD` where the description is
`Emphasis.MUTED`.

## 7. Saving

- **An invalid configuration cannot be saved.** Saving is: validate the
  candidate, and on success call `write()` on it. It is the *same* pass the
  user asks for with Validate, so a validator that rewrites a value rewrites it
  on the way to the file too and the editor shows what was written.
- `edit()` returns the saved `Config` object, or `None` if the user cancelled.
  The caller's own object is never mutated and would otherwise be stale.
- `out_file` defaults to `in_file`. If both are `None` the editor starts from
  defaults and must obtain a destination before it can save. The model reports
  that it has none and the backends ask the user for one; the model invents
  nothing, because a file name is not something a library can guess.
- **Saving leaves the editor open.** A save is not the end of a session, so
  Save answers "is there anything to write" and the session ends only when the
  user closes it. `edit()` then returns the object that really reached the
  file, whatever was typed afterwards and not saved.
- **`Config.write()` does validate.** Confirmed against the implementation of
  `config_as_json`: `write()` calls `as_json_string()`, whose first statement
  is `self.validate(stderr_file=stderr_file)`, and it opens the destination
  only after the text exists. So the editor's own gate is belt and braces
  rather than the only guard.
- A destination that cannot be written is a message and not a crash, because
  the alternative costs the user the whole session.
- **What the destination held is kept, and overwriting it is asked about.**
  Section 7.3.
- **Where the application said how it loads, that is asked once more before
  anything is written**, with the very text the file would hold. It is the one
  question a validation pass cannot answer: the pass applies the buffer to the
  class of the session (section 6.1), and a loader that chooses its class by
  looking at the JSON may read the same text back as another class altogether.
  A file the loader refuses, and one it would read as a class the session is
  not about, are both a refused save with a message; `isinstance` is what the
  second asks. An application that supplied no loader is asked nothing.

### 7.1 No draft file

No draft file is built. The reason is the last entry of section 11.

### 7.2 Closing with something unsaved

Closing writes nothing (section 9.1: quitting is the cancel of this design), so
a session closed with something in the buffer that has not reached the file
loses it. The editor is the only thing that knows there is anything to lose, so
it asks first.

**Whether the user is asked, and what they are asked, belongs to the core**,
because it depends on the state of the model (section 4.5). **How the question
is put belongs to each backend**: Tk has a message box and Textual has a modal
screen.

It is one function and not two: `close_question` answers with the question, and
with nothing at all when there is nothing to ask, exactly as `load_text` is
empty when the load has nothing to say. Closing then reads as one sentence in
both backends.

**What it asks is `dirty`**, which is already "the buffer holds something worth
saving": a save moves the values the buffer is compared with (section 4.2), so
a session that saved and typed nothing since is not asked, and a save the
application refused leaves the buffer dirty and is.

**Every way out asks**, including the close button of the window: the button,
the quit key and the window all go through one method of the backend, because a
way out that dropped the changes without a word would be the one thing an
editor must not do. The window is only ever the one the backend created
(section 8.2.2).

**Both backends offer the answer that keeps the changes first**, as the answer
the dialog opens on and as the control the screen puts the focus on. Leaving
the question — the cancel key of section 9.1 — is the same as keeping them.

**The non-interactive backend is asked nothing.** There is no session to close
and nobody to answer, so where the core is asked, such a backend's answer is to
discard.

**No `Settings` attribute.** Whether there is anything unsaved is something the
editor knows for itself, and section 9.6 keeps `Settings` for what only the
application knows. Whether *overwriting* a file is confirmed is a different
question (section 7.3).

### 7.3 The file that a save writes over

A save writes over whatever the destination holds, and what it holds is a
configuration somebody wrote. It may be the one this session read a minute ago,
and it may be one another person wrote on another day; nothing the editor can
look at tells those apart. So the file is **kept** before it is overwritten,
and the user is **asked** before it happens. Both are the application's
decision (section 9.6).

**It is once per destination per session.** From the second save onwards the
file being written over is the first save of the same session: keeping it would
push the configuration that was really there one number further from being
found, and asking about it would be asking the user about something they did a
minute ago. The model therefore holds every destination it has written, and
Save-as onto some other existing file is asked about again.

**Kept by renaming, not by copying**, which leaves the previous content whole
under one name or the other whatever happens next. The name is the destination
plus `backup_suffix`, added to the whole name rather than put in place of the
extension: `xx.cfg` becomes `xx.cfg.bak`, and one attribute then expresses
`.old` and `~` as well. `backup_count` above one numbers them from `_1`, which
is the file overwritten last, and each save moves every one of them one number
further back until the oldest falls off the end. One is not numbered, because a
number would say that there are others when there are not.

**Where it happens in a save is the whole of what can go wrong.** It is after
the validation and after the loader has been asked, and immediately before the
write. So a save that is refused for any reason keeps nothing, and a save that
kept the previous content and then could not write says where that content is,
on the line below its own message. A save that cannot keep it writes nothing at
all: overwriting cannot be undone, so the moment at which that is found is the
last moment at which anything can be done about it. A destination that is not a
regular file, a folder being the case that arises, is left to the write to
refuse in its own words rather than renamed out of the user's way.

**The question follows section 7.2's split.** `overwrite_question` answers with
the question and with nothing when there is nothing to ask,
`EditModel.overwritten_file` is the file it is about, and each backend puts it
in a dialog or on a modal screen with the answer that leaves the file alone
offered first. The Tk file dialog is told **not** to ask this itself, although
it offers to: a question one backend put and the other did not is what the core
owning the question exists to prevent.

**A backend that prints once and returns is asked nothing**, and it writes what
it was asked to write. What it does *not* skip is keeping the previous content,
because that is the model's work and not a question.

## 8. The UI backend contract

The editor is embeddable in an application that already runs its own Textual or
Tk event loop, and the contract is what makes that additive rather than a
rewrite.

- The model is a standalone object. It does no I/O in its constructor
  and owns no event loop.
- `edit()` is a thin convenience wrapper: build the model with
  `editor_model()`, run a backend to completion, return the result.
- The backend `Protocol` is phrased against the **model**, never against
  `edit()`. Embedding is then additive: the mounting entry point of a backend
  package builds the model with the same `editor_model()` and shows it in a
  widget of the application's.

```python
def editor_model(config: Config, *,
                 descriptions: Optional[Descriptions] = None,
                 in_file: Optional[PathOrStr] = None,
                 loader: Optional[ConfigLoader] = None,
                 out_file: Optional[PathOrStr] = None,
                 policy: LoadPolicy = DEFAULT_POLICY,
                 settings: SettingsSource = Settings(),
                 stderr_file: TextIO = sys.stderr) -> EditModel:


def edit(config: Config, backend: EditorBackend, *,
         descriptions: Optional[Descriptions] = None,
         in_file: Optional[PathOrStr] = None,
         loader: Optional[ConfigLoader] = None,
         out_file: Optional[PathOrStr] = None,
         policy: LoadPolicy = DEFAULT_POLICY,
         settings: SettingsSource = Settings(),
         stderr_file: TextIO = sys.stderr) -> Optional[Config]:
```

The `config` argument serves as the schema and defaults source and is the
ergonomic front door; `loader` is the door for applications with constructor
arguments we do not know about. `config` stays required when a loader is given,
because the protocol says a loader answers a call with no JSON source (section
5.1); `load_config` and `EditModel` take the loader on the same terms.

`descriptions` is an optional keyword and not a required positional argument:
an application that describes none of its members is a perfectly good caller,
and requiring the argument would make every call site pass an empty mapping to
say nothing. The same reasoning makes `EditModel`'s arguments after the load
report keyword-only.

The `backend` argument has to be there: the core never imports a user interface
library, so it cannot name one. Each backend package therefore also exports an
`edit` of its own that supplies itself and forwards everything else. Those
wrappers are a signature and one call; if either ever grows a decision of its
own, that decision belongs here instead.

**When a backend has to make its widgets again** is one answer and not two, so
the core gives it: `rows_shape` is the path of every row, whether that row is
a value with a field and whether it has a pull-down of its values, and a
backend that finds it changed rebuilds instead of writing the values back.
Every part of it is needed. A validation pass that normalizes a list changes
how many rows there are, one that answers `None` for a member allowed to hold
nothing leaves the same rows with one of them not a field any more (section
4.2), and one that changes the type of a value can give a row the pull-down of
the two words of true and false or take it away (section 4.11). A backend
comparing the paths alone would leave a field on the screen for a member that
holds nothing, and the next key typed into it would be refused. Choosing a
type and changing the elements always make the widgets again, without asking
it.

A practical consequence of the split: the backends must stay thin. All three
packages share a single pylint invocation, and this repository forbids
file-level `duplicate-code` disables. If the Tk and Textual trees start
tripping R0801, the correct response is to move logic into the core — tree
flattening, fold state, edit dispatch, dirty tracking and diagnostic
presentation all belong there.

### 8.1 Each user interface registers itself

The `edit_cfg_json.ui` entry-point group is how a backend package says that it
exists, so that a program can open "the editor this machine can run" without
naming a package. One `UiBackend` per user interface is registered in it, and
nothing else is asked of a backend author:

```python
class UiBackend(NamedTuple):
    ui_name: str
    priority: int
    can_run: Callable[[], bool]
    backend: Callable[[], EditorBackend]
    interactive: bool = True
    home_settings: Optional[str] = None
```

**Being installed is not the question, which is why `can_run` is asked.** A
window needs a display and a terminal screen needs a terminal, and neither of
those is a fact about what was installed: Tkinter comes with Python on every
machine this library supports, and the window it opens is refused over a plain
remote shell and in a build job. So each registration answers for itself, and
the core only puts the answers in order. A registration whose package cannot be
imported at all is the other half of the same question, and it is skipped
rather than refused: a machine with one of the two editors installed has an
editor, and a refusal about the other would leave it with none.

**The Tk answer is worked out in a process of its own.** A Tk that the asking
process built and destroyed would be the first of two in the process that goes
on to open the editor, and a failed one leaves Tcl state behind that has
crashed the next Tk in this repository's own tests (section 10.2). A child
that builds a Tk, prints its patch level and destroys it again answers with its
exit code and takes whatever it made with it (`tk_child.py`). The answer is
remembered for the run, because the display of a machine does not appear while
one program runs and the child is the expensive part of asking. The patch level
it prints is what `old_tk.py` asks about a program that has no Tk of its own
yet: a Tk older than 9.0.5 is likely to hang on macOS 27 and later, and is
warned about rather than refused, by every way of opening the Tk editor, over a
widget it already has. The Textual answer is `isatty` on both ends of the
process, which costs nothing and is therefore not remembered: a process whose
output was redirected half way through gets the answer that is true now.

**The priority is the backend author's statement and the user's decision.** It
is reported by the registration, because which editor is the better one is a
fact about the user interface rather than about one machine: 10 for the window,
5 for the terminal, and `LOWEST_PRIORITY`, which is 0, for what is not an editor
at all. `Settings.ui_priorities` overrules it per `--ui` name (section 9.1), so
a user who prefers the terminal on a machine with a display says so once and
every program of this library opens the one they meant.

**Zero is never opened on its own.** `DumpEditor` registers itself so that
`--ui dump` reaches it, and it is asked for by name or not at all — it is not
even asked whether it can run, because a yes from it could not change anything.
Somebody who asked for an editor and got a printout would have been misled by
the answer rather than by anything they typed, which is the same reason the
name of the library belongs to the launcher and the printout is reached by
naming it (section 8.3).

**`interactive` and `home_settings` are on the registration and not on the
program**, because they are facts about the user interface. The first decides
`--save` and `--unfold` and what the exit code answers with, and the second is
the settings file of the home folder that section 9.9 looks for: what the two
editors differ about is their keys and their questions, so a session the
launcher opens in the window editor reads the same `~/.edit-cfg-json-tk.cfg`
that `edit-cfg-json-tk` reads. Each of the three programs of section 8.3 reads
its own two facts from its own registration as well, so there is one place that
says them.

#### 8.1.1 What a caller does with the registrations

Three functions of the core read them, and `edit_in_ui` is `edit` with the
backend found instead of named:

```python
def available_uis(settings: SettingsSource = Settings()) -> list[str]:
def chosen_ui(ui_name: Optional[str] = None,
              settings: SettingsSource = Settings()) -> UiBackend:
def edit_in_ui(config: Config, *, ui_name: Optional[str] = None,
               ...) -> Optional[Config]:   # the keywords of edit()
```

**A command with no user interface of its own has no reason to have chosen
one**, and those two are what it needs: `edit_in_ui` opens the editor this
machine can run, and `available_uis` is the list of values an option of its own
should accept. A list written out by hand would offer the window editor on a
machine with no display and would say nothing about a user interface installed
later, so the choices are asked rather than written.

**`NoEditorError` and not a `None` answer.** None already means a session that
ended without saving anything, and a caller that could not tell the two apart
would report that its user changed nothing. It is also one exception whatever
the user interfaces are, which is what a command that imports no toolkit needs:
it could not catch `tkinter.TclError` without importing Tkinter.

A name that was asked for is answered about itself and never with another user
interface. Somebody who typed `--ui tk` on a machine with no display is told
that, because being given the terminal editor instead is a surprise about what
they are looking at.

#### 8.1.2 The launcher

`edit-cfg-json` is the program the core installs, and it carries the name of
the library because it is the editor this library is for, chosen for the
machine it was run on (section 8.3). It is the command line of section 8.3
with no backend written into it, `--ui` added, and `python3 -m edit_cfg_json`
reaching it as each editor program is reachable through its own package.

**The command line is read twice, and `--ui` is why.** Which options the parser
has depends on the editor — `--save` and `--unfold` belong to a backend with no
user and to no other — so `--ui` and `-c` are read on their own first and the
parser the user sees is built once the answer is known. One function of
`edit_cfg_json.cli` declares the option for both readings, so there is one
option and not two that could drift apart.

**`--ui` accepts what can run here and nothing else.** A name that cannot run
is then refused by `argparse` beside the ones that would have worked, which is
the answer that says what to type instead. It costs asking every registration
before the command line is parsed, which is one child process on a machine with
the window editor installed.

**The settings that decide which editor are the shared ones.** The lookup of
section 9.9 is made without any program's own file of the home folder, because
the settings belonging to one editor cannot be what decides that another editor
is opened. The session then reads them again with the file of the editor that
was chosen. The first reading is silent about a file it cannot read, because the
second makes the same refusal with the same words and one fault is one message.

**A machine that can open no editor is refused after the command line is read,
not before.** `--help` is what says that `--ui` exists and which names it
takes, and `--version` is what a problem report is written from, so the one
person who has just been told that they have no editor is the one person who
most needs both. `run_cli` therefore takes a backend of None and answers
`ExitCode.NO_EDITOR` once those two have had their chance.

### 8.2 Embedding in an application that already runs a UI

An application that already runs Tk or Textual mounts the editor in a widget of
its own and goes on running its own event loop. Two questions decide the shape:
which toolkit instance the editor attaches to, and where in an existing window
it is placed.

#### 8.2.1 Which instance does the editor attach to?

**It is told, and it never guesses.** Neither toolkit offers a supported
way to ask.

- **Tk.** `TkEditor.run_editor` creates a `tkinter.Tk`, which is a Tcl
  interpreter. A second one in the same process is a second interpreter, and
  widgets, variables, fonts and images cannot cross between them. The toolkit's
  own rule is one `Tk` per process and `Toplevel` for every further window.
  Detecting an existing one means reading `tkinter._default_root`, a private
  name, and then guessing what the application meant by not saying.
- **Textual.** There is one `App` per event loop. `App.run()` calls
  `asyncio.run()` or `loop.run_until_complete()`, so calling it from inside a
  running app raises or deadlocks. `textual._context.active_app` would answer
  the question and is private.

So `run_editor` is the editor that owns a window and a loop, documented as
being for an application that runs neither yet. An application that runs one
already uses the entry point of section 8.2.3.

#### 8.2.2 Where in an existing window is it placed?

**In the widget the application names, and the editor destroys only what it
created.** What differs between the toolkits is what "a window of its own" even
is, so Tk is told which of the two the application wants and Textual has a
class for each.

- **Tk: `parent` or `area`, and never both.** `area` is a widget the editor
  fills — it builds one frame inside it and destroys that frame again.
  `parent` is a widget the editor opens a window *over* — it creates the
  `tkinter.Toplevel` itself, names it after the configuration class, makes it
  transient for the application's window, routes its close button through
  `close`, and destroys it when the session ends. Neither of the two given, or
  both, is a `ValueError`: an application with no Tk of its own uses
  `run_editor`, and one that named both has answered one question twice.
- **Textual: `EditorPanel` or `EditorScreen`.** A widget and a screen are
  different Textual types, so which one it is *is* the class, and there is
  nothing to be told. Section 8.2.4.

The editor and not the application creates that `Toplevel`, because otherwise
**every** application that wants a window of its own writes the same five lines
— title, geometry, transient, close protocol, grab — against a toolkit rather
than against this library, and `wizard_tk_bridge`, the library this one is most
likely to be embedded beside, answers the same question with `parent`, `area`
and `modal`. An application that wants its own decisions about that window
makes the window itself and passes it as `area`.

**`modal` is a third thing the application says**, and it is `True` by default.
It is a Tk word and a Tk argument: the editor asks Tk to hold the events of the
application for the window or the frame it built, and gives the grab back when
it closes. Textual has no equivalent and needs none — a pushed screen already
has the terminal, and a mounted panel already does not. **The grab is asked for
once that window or frame is on the screen**, because Tk refuses one for a
window that is not viewable and whether a window that has just been created
counts as viewable is a platform answer: Aqua accepts it and X11 refuses it, so
an editor that asked while it was being built was modal by luck of the platform
rather than by anything it did. Waiting for the map is section 8.2.9, and it is
what makes `modal` mean one thing everywhere. A grab that is refused even then
— another application may already hold one — is a non-modal editor rather than
an error.

The rejected alternatives are in section 11.

#### 8.2.3 It cannot be `run_editor`, so it is a second entry point

`EditorBackend.run_editor` promises to run until the user is done. An embedded
editor cannot keep that promise. Tk could fake it with a nested `wait_window`,
but Textual has no way to nest a second loop at all, and an editor mounted in a
panel of the application's window should not suspend the application's call
stack in either toolkit.

Embedding is therefore a **separate, non-blocking entry point per backend
package**, additive to the protocol rather than a change to it. Each is *one
call*, and it says the same things about a session that `edit()` says:

```python
# edit_cfg_json_tk
class TkEditorPanel:
    def __init__(self, config: Config, *,
                 parent: Optional[tkinter.Misc] = None,
                 area: Optional[tkinter.Misc] = None, modal: bool = True,
                 on_close: Optional[Callable[[], None]] = None,
                 descriptions: Optional[Descriptions] = None,
                 in_file: Optional[PathOrStr] = None,
                 loader: Optional[ConfigLoader] = None,
                 out_file: Optional[PathOrStr] = None,
                 policy: LoadPolicy = DEFAULT_POLICY,
                 settings: SettingsSource = Settings(),
                 stderr_file: TextIO = sys.stderr) -> None: ...
    def close(self, ask_about_unsaved: bool = True) -> None: ...
    @property
    def model(self) -> EditModel: ...
    @property
    def saved_config(self) -> Optional[Config]: ...

# edit_cfg_json_textual — the seven session keywords again, and no place
class EditorPanel(Widget):        # mounted into an area
    def __init__(self, config: Config, *,
                 on_close: Optional[Callable[[], None]] = None,
                 ...) -> None: ...
    # close, model and saved_config as above

class EditorScreen(Screen):       # pushed as a screen of its own
    def __init__(self, config: Config, *,
                 on_close: Optional[Callable[[], None]] = None,
                 ...) -> None: ...
    @property
    def panel(self) -> EditorPanel: ...
```

The seven after `on_close` are the keywords of `edit()` less the backend, and
each of the three classes spells them out rather than taking a bundle, so that
a reader of one signature sees the whole of it. The `...` above is this
document being brief and is no part of the code.

**The seven keywords are one function, and it is in the core.**
`edit_cfg_json.editor_model` is the first half of `edit()` — read the input
file, build the model — and `edit()` is that call plus `run_editor`. Without it
the two backend packages would each be reimplementing the loading rules of
section 5, and the three ways of opening the editor would drift apart in what
an `out_file` or a `policy` means. It is public because an application that
writes a backend of its own wants the same half.

`on_close` is how the application learns the session ended; the outcome is
`saved_config`, which the panel and the screen offer beside the `model` it
comes from. `edit()` gains no argument: an embedded editor has no moment at
which it can return what was saved.

**`close` is the application's way out, and it says whether the user is
asked.** The editor's own Close and its quit key are that same call with the
default, so the question of section 7.2 is put in the same words whichever of
the three ended the session. Whether it is put at all is the *application's* to
decide, because only the application knows what it is closing the editor for:
one that is already putting a question of its own has one question too many.

**It answers with nothing, and `on_close` is the whole answer.** A Tk panel
could say synchronously whether it really closed, and a Textual one could not:
its question is a modal screen with a callback. **Closing again once the
session has ended does nothing**, so an application need not track whether the
user has closed the editor already.

**Only what the editor created is destroyed.** The Tk panel destroys the frame
it built inside the given `area`, or the window it opened over the given
`parent`; the Textual panel removes itself, and the Textual screen pops itself
off the application. What the application had on the screen beside the editor
is untouched.

**A screen pops itself**, unlike everything else here, which the editor
destroys and then leaves the application to decide what happens next: an
application that had to pop it would be left with the editor's own empty screen
on top of its own for as long as it took to be told. The application's screen
is therefore back on top by the time `on_close` runs. A screen that is the
*only* screen — which is what `EditorApp` shows — is not popped.

#### 8.2.4 What Textual has to be split into

The Tk backend builds below an arbitrary parent widget, so its panel is a
wrapper. The Textual backend is an `App`, and five things live at App level
that an embedded editor cannot have:

| On `EditorApp` | Why it cannot stay there |
| --- | --- |
| `CSS` | Textual ignores `CSS` on a widget and says so; a widget uses `DEFAULT_CSS`. |
| priority bindings on `self._bindings` | App-level priority bindings fire wherever the focus is. The priority pass walks the whole binding chain (section 8.2.8), so a priority binding on a **widget** still beats the focused `Input`, and only while the focus is inside the editor. That is what embedding wants. |
| `self.title` | It is the application's window title. |
| `get_system_commands` | `COMMANDS` exists on `App` and `Screen`, not on `Widget`. An embedded widget cannot offer palette entries; an embedded screen can. |
| `action_quit` | It ends the application. |

So `EditorApp` splits three ways: `ModelPanel(Widget)` holds the whole body
with its `DEFAULT_CSS` and its instance bindings, `ModelScreen` adds the
header, the footer and the palette entries, and `EditorApp` composes the
screen. One body, so the two backends cannot drift and the CSS and the bindings
exist once. The model title is a label of the panel, which is what the Tk
backend does; the application title is the name of the configuration class.

**The two the application mounts take a configuration and not a model**, and
that is one subclass each: `EditorPanel(ModelPanel)` and
`EditorScreen(ModelScreen)` call `editor_model` on the seven keywords of
section 8.2.3 and hand the model up. The pair with the model stays because
`EditorApp` is given one by `run_editor`. Subclassing keeps that from being two
constructors with a flag, and Textual matches a type selector against every
class name in the hierarchy, so the sheet `ModelPanel` declares for itself
reaches the subclass too.

Three Textual constraints the split rests on, none of them obvious:

- **A screen offers palette entries through `COMMANDS` and not through
  `get_system_commands`.** That method is `App`'s alone, so the entries are a
  `Provider` of the screen, which asks the panel for them. Asking rather than
  holding a table is what keeps the two entries whose name says what the next
  press will do — Explain and Fold all — true when the palette is opened.
- **A widget styles *itself* by its type name.** Textual scopes the style sheet
  a widget declares to that widget and what is inside it, so a class selector
  in it reaches the inside and never the widget the sheet belongs to. The
  sheets therefore leave a mark where a class name belongs and each widget
  fills in its own, which is what `ModalScreen` does with its own name too.
- **The question screens carry their own sheet.** They are screens of the
  application and never a part of the editor widget, so a sheet the panel
  declared could not reach them.

**What the split costs an application that shows the editor and nothing else is
deliberate**: the footer names the actions of the editor while the focus is
inside the editor, because that is where the bindings are. The panel puts the
focus on its first value when it is mounted, which is inside the panel.

#### 8.2.5 Three rules that hold for both ways of running the editor

- **`EditorBackend` promises a modal editor**, and it does not promise that an
  application can mount the backend as a widget. Mounting is the separate entry
  point of section 8.2.3, and the docstring published in
  `doc/edit-cfg-json_api.md` says exactly that.
- **`EditorWidgets` is told what closing does** rather than deriving it from
  `parent.winfo_toplevel()`. The default is what `TkEditor` needs.
- **The editor puts the keyboard focus in its first value once it is shown.**
  An editor that opened with the focus nowhere inside it is one a user types
  into and sees nothing happen: the keys the editor bound still work, because
  they are on a bind tag rather than on the focused widget, and nothing else
  does. Textual on its own focuses the first widget of a screen that takes the
  focus, which can be the control that folds the first row or an active
  pull-down of its types rather than its value, so its panel focuses the first
  value when it is mounted, as the Tk widgets do once they are shown: it is
  the same editor in both toolkits. Which widget it is, is the one a search
  reaches for that node — the way of editing it that is on the window — and a
  configuration whose every row is a container has none, so the focus is left
  where the application had it. Tk cannot be told this while the editor is
  being built, which is section 8.2.9.

The public surface of both backend packages is `TkEditor`, `TextualEditor` and
`edit`, and none of them means anything different under embedding. That is what
phrasing the protocol against the model buys.

#### 8.2.6 A Tk variable names its parent

`tkinter.StringVar` built without a `master` is created in the **first** Tcl
interpreter of the process, not in the one its field belongs to —
`tkinter.Variable.__init__` falls back to `_get_default_root`. With an
application's root already present, every field's variable would be created in
the application's interpreter while its `Entry` lived in the editor's, so the
field would show nothing and the callback that writes it into the model would
never run. The fields therefore name their parent.

#### 8.2.7 What the Tk keys are bound on

**A bind tag of the editor's own**, put on the widget the editor was built
below and on every widget it created inside it. Binding on the toplevel is
right for a window the editor owns and wrong for one it shares, where the
editor would claim keys across the whole application window.

It is one rule for both ways of running the editor: **the keys of the editor
reach the widget it was given and everything inside it, and nothing else.** A
backend that owns its window is given the window; a panel is given the frame it
built, so it claims nothing of the application.

**The mouse wheel is bound the same way.** A wheel event goes to the widget
under the pointer, which is usually a field or a label inside the body rather
than the canvas that scrolls, so binding the canvas alone would leave the wheel
working over the empty parts and nowhere else.

**A touchpad is reported as an event of its own.** Tk 9 sends
`<TouchpadScroll>` rather than `<MouseWheel>` for every device that scrolls in
pixels instead of turns, which on a Mac is a trackpad and a Magic Mouse and so
is most of the scrolling there. Both events are bound. A Tk 8 has never heard
of the touchpad and refuses the sequence, which leaves the editor bound to the
wheel and to the rest, in the same way as a key combination that an
application named and Tk will not take. Binding only the wheel left the
scrolling working while the pointer was over the scrollbar, whose own bindings
know that event, and nowhere else — which is the one place a user is least
likely to try it.

**What a touchpad reports has to become a fraction**, because a canvas scrolls
in tenths of its height and in pages and in nothing smaller. The pixels of the
gesture are the fraction of the body that they are, and the view is moved by
that, which is the same arithmetic Tk itself does for a scrollbar. Scrolling a
tenth of a window per report instead would be the whole configuration in a
moment, since a gesture is reported many times a second.

**Where the tag goes in each list is `Settings.priority_keys`.** Tk offers the
tags of a widget in the order they are in and a handler that answers `break`
stops the walk, so the tag first is the editor before the widget with the
focus, and the tag last is the editor after it. Section 9.1.

**The tag is given up when the editor closes**, because a bind tag is a name in
the Tcl interpreter and outlives the widgets that carried it: an editor taken
off a window would otherwise leave its callbacks, and the model they hold, for
as long as the application runs.

Textual needs none of this, because a widget's bindings already dispatch only
from the focused widget upwards.

#### 8.2.7.1 The two questions that are answered with a no

- **The core does not name the mounting contract.** A `Protocol` for it would
  let a third-party backend implement the same shape, and it is additive
  whenever it is added. The three implementations do not share a shape: the Tk
  one is told a parent or an area and whether to be modal, and the two Textual
  ones are a widget the application mounts where it likes and a screen it
  pushes, neither of which ever hears of a parent. A protocol over things that
  differ in what they are told would be a protocol over one of them with the
  others written down beside it. What they *do* share is the seven session
  keywords, named in the core as `editor_model`. The rest waits for the first
  backend somebody else writes.
- **`Settings` gains no attribute about mounting.** `priority_keys` is what an
  embedded editor really asked for, and it is about keys rather than panels.
  Everything else an embedded editor might have wanted from `Settings` is
  something the editor knows for itself, which section 9.6 keeps out.

#### 8.2.8 Facts checked against the pinned versions

Checked against `textual` 8.2.8 and the Python 3.14 `tkinter` in `./venv`,
because each decides a paragraph above: `App.run` calls
`asyncio.run`/`run_until_complete`; `App._check_bindings` walks
`reversed(screen._binding_chain)` on the priority pass, so widget priority
bindings are honoured; `Screen.refresh_bindings` builds that chain from
`focused.ancestors_with_self`, so a widget's bindings are active only while the
focus is inside it; `active_app` is in `textual._context` and private;
`COMMANDS` is declared on `Screen` and `App` and not on `Widget`, and
`get_system_commands` on `App` alone; `DOMNode.__init__` gives every widget its
own `_bindings`, so a per-instance binding works on a widget too;
`DOMNode.check_action` and `DOMNode.refresh_bindings` are on every widget;
`Widget` warns that a `CSS` class variable is ignored; a scoped `DEFAULT_CSS`
matches the widget it belongs to by its type name and not by a style class the
widget carries, which `ModalScreen.DEFAULT_CSS` relies on as well;
`tkinter.Variable.__init__` calls `_get_default_root('create variable')` when
it is given no master; `Input`, `Button` and `Checkbox` each take a `compact`
keyword, whose rule takes the border away with `!important` and therefore in
the focused state as well; and `Misc.bindtags`, `Misc.bind_class` and
`Misc.unbind_class` are what section 8.2.7 is built on.

Measured on the pinned Tk 9 rather than read: a `focus_set` for a widget of a
withdrawn root leaves `focus -lastfor` at the root, so the request was dropped
and nothing said so; a `grab_set` for an unmapped window is accepted on aqua;
and a panel mounted in a window that is already up has its `<Map>` delivered
one round of idle work before the fields inside it are mapped, so a focus
asked for from that handler is dropped as well. Section 8.2.9 is what those
three add up to.

#### 8.2.9 What has to wait for the window

Two things this editor asks Tk for cannot be asked for while it is being
built, and neither of them says so: **the keyboard focus** of section 8.2.5,
which Tk drops for a widget that is not mapped, and **the grab** of section
8.2.2, which Tk refuses for a window that is not viewable. Both wait for
`<Map>` on the widget the editor built, which is `showing.when_shown`, and
which does two things beyond binding:

- **It asks for the layout before it acts.** The event says that this widget
  is mapped and not that what is inside it is, and the fields are what the
  focus is for.
- **It acts once.** A window that is hidden and shown again is mapped again,
  and an editor that took the focus back each time would take it from wherever
  the user had put it since.

There is no way to do either of them earlier. A window built withdrawn and
laid out with `update_idletasks`, or with a full `update`, before it is shown
propagates nothing at all, because a withdrawn window's children are never
mapped: everything simply happens after the window is shown, as before. That
is also why the size the editor opens at has to be right from the first
layout rather than corrected once — section 4.6.

### 8.3 A ready-to-run program in every package

An application author should not have to write a program to get an editor for
their own configuration class, so each of the three distributions installs one:
`edit-cfg-json-tk` and `edit-cfg-json-textual` from the editor packages, and
`edit-cfg-json` from the core. They are a product and not only a development
tool: a question about a configuration that is not two members long would
otherwise cost a hand-written example, and any class in reach answers it
instead.

**The two editor programs have chosen, and `edit-cfg-json` has not.** A user
who wants the window whatever else is installed names the window program, and a
user who has no opinion names the launcher and is given what the machine can
run. All three are the command line below with a different answer to where the
backend comes from, and each reads what it is told about its editor from that
editor's own registration (section 8.1).

**The program the core installs is an editor.** `edit-cfg-json` is the launcher
of section 8.1.2, which opens the editor the machine can run. The same command
line over the non-interactive backend is worth having too, because it says what
a class makes of a file and answers with an exit code, which a continuous
integration job can read — but that is a small utility for whoever is writing a
program on top of this library, and it may not have the name of the library: a
command named after a library is taken for that library's product, and
`edit-cfg-json` promises the editor this library is for. So the utility is
`python3 -m edit_cfg_json.dump`, reached by naming it and by nothing shorter,
and the name of the library belongs to the launcher.

#### 8.3.1 The command line owns no logic

`edit_cfg_json.cli` holds all of it — the parsing, the two doors to a class,
the construction, one editing session and the exit code — and `run_cli` takes
the backend for exactly the reason `edit()` does. Each package is then a
program of a few statements. Without that split the two interactive programs
would be near copies of each other, and section 8 answers duplicate code
between the backends by moving logic into the core. It is also what makes the
whole program testable with no display and no toolkit.

Every program here is reachable as `python -m` on the package that installs it
as well, so a machine whose script folder is not on `PATH` can still run it,
and the utility of the core is reached that way and no other. All four complete
their own command lines with `argcomplete`: the three installed programs
through `register-python-argcomplete`, and the utility through the global
completion, which finds the `PYTHON_ARGCOMPLETE_OK` marker.

#### 8.3.2 The class is told, and never guessed

`--module` names an importable module, `--file` names a Python file and
`--edit-settings` says that the class is this library's own settings; exactly
one of the three is required, and section 8.3.6 adds `--version` to the same
group.

**`--edit-settings` is a third door and not a mode.** It answers the same
question the other two answer — where does the class come from — and `--class`,
`--loader` and `--descriptions` are refused beside it because it has already
said what all three would say. With `-i` it reads a settings file and with no
`-i` it starts from the values the class declares, which is what every class
the editor is given with no input file does.

**What to edit is either a class or a loader**, named by `--class` and
`--loader` in that module or file. At least one is needed and both are allowed:
a class alone is constructed on the values it declares, a loader alone is asked
for a configuration and the class it answers with is the class of the session,
and the two together mean that the loader has to answer with that class or the
program stops. The check is made on the object that is really going to be
edited, and `isinstance` is what it asks.

The class is a named option and not a positional argument, so that the ways of
saying what to edit are symmetric. `argparse` can be asked for exactly one of a
group of options and not for at least one of them, so the refusal of a command
line that names neither a class nor a loader is written by hand, and so is the
refusal of one that names either beside `--edit-settings`.

**A loader cannot be finished off from a command line**, and the refusal says
so: whatever it needs beyond the four keyword arguments of `ConfigLoader` has
to be bound where the loader is written. That refusal, a name that cannot be
called at all, and a loader that answered with the wrong class each have an
exit code of their own (section 8.3.3).

The file door puts the folder of the file at the front of `sys.path` and
imports it by its own stem, so a module that imports its neighbours works, and
it puts both back afterwards: a second file of the same stem must really be
read rather than found among the modules of the first. A module that belongs to
a package and uses a relative import cannot be loaded from a bare path at all,
and is refused with a message naming `--module` with `PYTHONPATH` instead.

**Importing a module runs it.** The help text and the readme say so. It is not
guarded against, because it is the same exposure as `python somefile.py` and a
guard could only be a pretence.

#### 8.3.3 What the program answers with

`ExitCode` gives each way of refusing a number of its own, because a program of
this library is meant to be usable from a script and from a continuous
integration job. A program whose backend prints once and returns is the one
that `--save` belongs to — there is no later moment at which a user could press
Save — and it is also the one whose exit code answers with the verdict of the
buffer. A program that gives the user a session ends with success when the user
closes it, whatever is left in the fields.

`--unfold` belongs to that same program and to no other: a container that would
flood a window opens folded (section 4.7), and a printout has no control to
press on it. It opens every container for good, after the save and before the
backend runs, so that the pass the backend makes before it prints cannot fold a
container it created away again.

That one fact about a backend is what `run_cli` is told, and neither `--save`
nor `--unfold` is added to the parser at all for the other two, so it is
`argparse` that refuses them. The other fact each program is told is the name
of its own settings file in the home folder (section 9.9).

#### 8.3.4 What a corpus of real configuration classes shows

Opening the 47 configuration classes of the
[`config_as_json` examples](https://github.com/tom-bjorkholm/config_as_json/tree/master/example/src/example)
shows two things that no example in this repository would have.

- **The constructor has more than one shape.** `Config.__init__` names the JSON
  text `from_json_data_text`; the example classes that `config_as_json` ships
  name it `from_json_text`, as does `ConfigFactory`. An editor that insisted on
  the one name that `Config.__init__` uses would refuse 32 of those 47 classes
  over the name of a parameter, so the editor reads the signature and passes
  every parameter it knows the meaning of — principle 4 of section 3 applied to
  a constructor. No text is passed to a constructor at all (sections 5.1 and
  6.1), so a class with nowhere to put it is edited like any other.
- **A class may not be able to serialize itself.** The editor reads the values
  it shows with `as_json_string()`, so a class that leaves part of its own
  writing to code outside itself has nothing for the editor to show. That is a
  refusal of the program with a message and a number, and the exception that
  `EditModel` documents for an application that builds the model itself.

The places that construct the application's class ask one internal module what
to call it with, so the answer cannot differ between them. There are two of
them, the declared defaults and the load, because the validation of a buffer
and the walk that attributes a refusal copy an object rather than construct
one.

#### 8.3.5 The command line names no setting

A program is told **what to edit and which files**, and never how the editor
behaves. Every setting there is is a member of `SettingsConfig` (section 9.8),
so a program reads all of them from a settings file, and the one option the
command line has about them is `-c/--cfg`, which says *which* file this run
behaves according to.

An option for the extension a program's configuration files use, or for whether
it is enforced, or a `--key ACTION=COMBINATIONS`, would each be a second way of
saying what a settings file already says, inside one run, with nothing to
decide which of the two wins. An option per setting is also a command line that
grows a flag every time `Settings` grows an attribute, and section 9.1 promises
that it will.

**A settings file is per run and not only per user**, which is what makes one
option enough. An extension is a fact about the class being edited, while a
file of the home folder is a fact about whoever runs the program, so somebody
who opens two applications' classes writes a settings file for each and names
one with `-c`.

**Asking for the defaults of the editor is naming a file that says nothing.** A
settings file need name only what it changes, so one holding `{}` is the last
step of the lookup of section 9.9 written down, and `-c` reaches it past a file
of the home folder that says something else. There is therefore no option for
ignoring the lookup.

The examples of this repository do have `--extension`, `--enforce-extension`
and `--key`, and that is not the same command line disagreeing with itself. An
example stands in for the application, which decides these things in Python,
and the options are there so that every answer can be tried without writing a
program per answer.

#### 8.3.6 What a program says about its own versions

Whoever is about to report a problem, and whoever is about to upgrade, has to
know which versions are really installed and whether newer ones exist. So each
of the four programs answers `--version` with the report that
[`versionreporter`](https://pypi.org/project/versionreporter/) prints: the
installed version of every package the program is built out of and of Python
itself, and then what PyPI has that is newer, told apart into what runs on this
Python version and what would need a newer one. It is one call to a package
that does this rather than a version string of this library's own, because the
second half of that report is the half nobody writes for themselves.

**It is a fourth alternative and not an option beside the other three.** Naming
a module, naming a file, editing the settings of this editor and asking what is
installed are four things one run does *instead of* each other, so `--version`
joins the required group of section 8.3.2. It is answered before the rest of
the command line is looked at, because a run that reports versions edits
nothing, reads no settings file and opens nothing. It is not the kind of thing
section 8.3.5 keeps off a command line: a setting says how the editor behaves
while it edits, and `--version` says that this run does something else.

**One class per distribution, derived and not configured.** The report begins
with the distribution the program was installed from, because that is the
package whoever runs it has to upgrade, and because `versionreporter` takes the
first name of the list as the one its upgrade instructions name.
`EcajVersionReporter` names the core and what the core declares, and each
editor package derives a class that puts its own name in front of that list and
adds whatever else it alone depends on — `textual` in one of them and nothing
in the other, because Tkinter comes with Python. So a dependency is written
down in the package that declares it and nowhere else. It has to be a class and
cannot be a name handed to one: `get_main_package_name` and
`recommended_python` are class methods of `versionreporter`.

**The reporter reaches `run_cli` as an argument of its own**, rather than being
asked of the backend. A backend is handed to a program, to `edit` and to every
example of this repository, so what it said about a distribution would be right
in the first of those and meaningless in the others, and the two mounting entry
points are not backends at all. What a report is about is the *package the
program was installed from*, which is the same kind of fact as the name a
program is installed under and the name of its own settings file — both of
which `run_cli` is already told. It is a required argument because a program
that forgot it would report another package's name to a user about to upgrade.

**`check_if_unsupported_python` is deliberately not called**, though
`versionreporter` recommends it beside the flag. It prints to standard output
at the start of every run: the Textual editor's own screen would cover it, the
window editor has nobody reading the terminal it was started from, and the
utility of the core would put a paragraph in front of a printout that scripts
read. What it would say is in the report, and a user who wants it asks.

## 9. Settings the application owns

The editor runs inside an application that has already made decisions the
editor has no right to overrule: which key combinations that application's own
user interface has taken, and what a configuration file of that application is
called. An editor that decided either of those for itself would be overruling
the application, which is the one thing a library in this position must not do.

`Settings` is what the application says about them. Every attribute has a
default, so an application with no opinion passes nothing at all and gets what
the editor would have chosen anyway.

### 9.1 The shape

```python
@dataclass(frozen=True)
class ActionSettings:
    quit: tuple[str, ...] = ('ctrl+q',)
    validate: tuple[str, ...] = ('ctrl+r', 'f5')
    save: tuple[str, ...] = ('ctrl+s',)
    save_as: tuple[str, ...] = ('ctrl+shift+s', 'f12')
    cancel: tuple[str, ...] = ('escape',)
    explain: tuple[str, ...] = ('f1', 'ctrl+g')
    fold: tuple[str, ...] = ('f2', 'ctrl+t')
    find: tuple[str, ...] = ('ctrl+f',)
    find_next: tuple[str, ...] = ('f3',)
    choose: tuple[str, ...] = ('f4',)


@dataclass(frozen=True)
class Settings:
    actions: ActionSettings = ActionSettings()
    file_extension: Optional[str] = None
    extension_enforced: bool = False
    backup_suffix: Optional[str] = '.bak'
    backup_count: int = 1
    priority_keys: bool = True
    confirm_overwrite: bool = True
    choose_values: bool = True
    ui_priorities: dict[str, int] = field(default_factory=dict)
```

One attribute per action rather than a mapping keyed by an action enum. The
attribute *is* the default, so an action the application says nothing about
needs no merge rule; a misspelled action name is a `TypeError` where the
mistake was made rather than a key nobody ever reads; and the reason for a
default lives in the docstring of the attribute that holds it. **An action
added later is an added attribute, which breaks no application.**

Both classes are frozen. The editor is given what an application decided and
has no business changing it. What would have wanted them unfrozen is impossible
for a different reason: section 9.8.

`explain` has the keys `f1`, because a function key is what asks for help
everywhere else and a field claims most of the control letters, and `ctrl+g`,
because a terminal or a keyboard that does not deliver a function key would
otherwise leave the action to the button and the command palette.

`fold` has `f2`, the function key beside the one that explains, because both
actions decide how much of the configuration is on the screen, and `ctrl+t`,
because the tree is what the action is about. A configuration with no list and
no dict in it is never offered the action at all (section 4.7). **It is
deliberately not `ctrl+f`**, which is the one combination that means find
everywhere and is therefore not the editor's to spend (section 9.7).
`ctrl+shift+f` is rejected for the reason `save_as` records: a terminal that
encodes a control letter as a single byte has nowhere to put the shift, so the
combination would arrive as `ctrl+f` and the fold key would run the search.

`choose` has `f4` alone, the function key beside the three above it, because
the four actions are the same kind of thing: each of them decides how the
configuration is put on the screen rather than what it holds. It has no second
key for the reason `find_next` has none: of the control letters, a field claims
most and the actions above claim the rest, and an action without a second key
still has the tick-box of one backend and the command palette of the other.

The three file attributes make the same point: three defaults, and an
application that says nothing gets what the editor would have chosen anyway.
What they say is section 7.3's; that they are here is because only an
application knows how its own configuration files are looked after. Two of the
three defaults are the answers that lose nothing — one kept file, and a
question before it is written.

`priority_keys` is the one attribute that is not about *which* keys the editor
has but about **how hard it holds them**. True is the default: the editor is
offered a combination before the widget that has the focus, so a user who
presses Save while typing into a field means Save. False is for an application
that has taken one of these combinations for a widget of its own inside the
part of the window the editor is in. It is the one attribute that only an
**embedded** editor has a reason to change (section 8.2), and it is a different
answer from an empty tuple in `ActionSettings`: that one takes a key away from
the editor altogether, and this one leaves the editor the key it did not get
first.

`choose_values` is the state the editor **opens** in and not the state it stays
in, which is what makes it a setting rather than session state: the user
switches between the two whenever they like, and this says nothing once they
have. True is the default, because a member whose values the editor knows the
whole of is a member nobody should have to spell (section 4.11).

`ui_priorities` is the one attribute that is not about the editor's behaviour
at all but about **which editor**, and it is the third and last word in the
choosing of section 8.1: the backend author reports a priority, this overrules
it per `--ui` name, and an option of the program overrules that for one run.
The default is an empty dict, which is nobody overruling anything, and it is
the one mutable default this class has — hence `default_factory`, so that two
applications which say nothing do not share the dict that says it.

**A name that nothing registers here is kept and ignored**, because the same
settings file is read on machines with different packages installed, and an
editor a file mentions is not one this machine has to have. A number below
`LOWEST_PRIORITY` is refused, since nothing sorts below "never on its own", and
that lowest value is how a user takes an editor out of the choosing without
uninstalling it. It is a fact about the machine rather than about the
application, which is why an application embedding the editor has no reason to
set it and a settings file has every reason to.

### 9.2 Key combinations

Each action holds a tuple and not a single key, because an action can have more
than one: the first is the one a footer or a menu names, and the rest work
without being named. That is exactly the `('ctrl+r', 'f5')` of the Textual
backend, expressed without a second attribute for the alternate.

An empty tuple takes the key away and not the action. Tk shows a button and
Textual offers a command palette entry, and both stay. An application whose own
`ctrl+s` is spoken for empties that tuple, and its users still save.

Combinations are written in Textual's key names, in lower case: the modifiers
`ctrl`, `shift`, `alt` and `meta` joined with `+`, and then a single character,
`f1` to `f12`, or a name such as `escape`, `enter`, `tab`, `space`,
`backspace`, `delete`, `insert`, `home`, `end`, `pageup`, `pagedown`, `up`,
`down`, `left` or `right`. The core has to name some vocabulary, and this one
is published, complete, and used unchanged by one of the two backends. Tk needs
a translation whatever vocabulary is chosen, because `<Control-Shift-S>` is a
notation no other toolkit shares; the translation lives in the Tk package. A
combination the translation does not know leaves that action without that key
rather than without an editor — the button is still there. This is principle 4
of section 3 applied to keys.

One key combination given to two actions raises `ValueError` where the
`Settings` is constructed. Only one of the two can ever run, which one it is
depends on the toolkit, and the symptom is an action that does nothing.

### 9.3 The file name extension

`file_extension` is `None` by default, which is the "no opinion" of section 1 —
with the difference that it is the application's opinion that is absent, rather
than the editor's being imposed on an application that has one. A value is
normalized to begin with a dot, so `cfg` and `.cfg` mean the same thing, and
text that names no extension at all is refused.

`extension_enforced` then decides how hard the extension is:

| | a file to write | a file to read |
| --- | --- | --- |
| no extension set | taken as given | taken as given |
| default extension | added to a name that has none | taken as given |
| enforced extension | added to a name that has none, refused when the name has another | refused unless the name has it |

**The two directions differ on purpose.** A name to write does not name an
existing file, so completing it is a service. A name to read does name one, so
completing it would open a different file from the one that was asked for;
there the setting can only refuse. And a default extension says nothing at all
about reading, because a default is about what the editor writes when the user
did not say.

**Completing applies to a name that is chosen, not to one that is inherited.**
`out_file` defaults to `in_file` (section 7), and a session that read
`settings` must not save to `settings.cfg`. A destination is chosen when the
user answers Save as, when the application calls `EditModel.set_out_file`, and
when it names `out_file` in the `edit()` call; it is inherited only when it is
the input file. Both are checked against an enforced extension at every save,
whatever their origin.

A refusal is a message and never a crash: `load_config` raises the
`ConfigLoadError` the application already handles, and a refused save is a
`SaveOutcome` carrying the message that says why.

### 9.4 Settings, or a way to get them

```python
type SettingsSource = Settings | Callable[[], Settings]
```

Every entry point takes one of these, and the model resolves it at each point
of use, so a callable really is asked again. What that buys is less than it
looks:

- **Key combinations are read once**, when the backend builds its bindings.
  Textual copies a class's bindings into the instance when the instance is
  constructed, and offers no supported way to change the key of a binding
  afterwards. Tk binds to the window when the widgets are created.
- **The file name settings are read at every save** and at every choice of a
  destination, so a later answer does take effect there immediately.
- **`choose_values` is read until the user overrules it**, which is a third
  answer between the two above: it says which way the editor opens, so a later
  answer takes effect while nobody has switched and never afterwards
  (section 4.11).
- **The gain that matters is neither.** It is that an application need not have
  its settings ready at the moment it calls. Under embedding (section 8) the
  model may be built long before the editor is shown.

### 9.5 Where the settings enter

`edit()`, `load_config()` and `EditModel()` each take a `settings` keyword that
defaults to `Settings()`. The backends take none: they read `model.settings`,
which is the same rule that holds for the marks, the title and the messages.
One source per session is what stops the two backends from binding different
keys or offering different file names.

### 9.6 What `Settings` is not for

- **The load policy.** It is already a parameter of its own, and it is a
  decision about one file rather than about the application.
- **Wording.** Button text, footer descriptions and palette entries stay in the
  backends. An application that wants its own wording is asking for
  translation, which is a larger thing and should be designed as one rather
  than arrived at through a growing dataclass.
- **Anything the editor can find out for itself.** `Settings` is for what the
  application knows and the editor cannot.

Whether an overwritten file is kept, under what name, how many of them, and
whether overwriting is confirmed are application decisions of exactly this
kind, and they are the attributes section 7.3 is about. Whether there is
anything *unsaved* is not, which is the line between them.

### 9.7 The two keys used by find

`find` has `ctrl+f` and `find_next` has `f3`, because those are what the two
mean in every other editor, and a key an application has taken for a search of
its own is emptied like any other (section 9.2). They are the reason `fold`
spends neither of them (section 9.1).

### 9.8 The same answers, written in a file

An application decides these things in Python. A *program* of section 8.3 has
no application around it to ask, and the person running it decides instead — so
the same answers are a `config_as_json.Config` class of their own,
`SettingsConfig`, and can be read from a file. It is also what an application
declares as one member of its own configuration where its own users are the
ones who should decide, which is why it is in the core rather than in each
program.

**It mirrors `Settings` and does not derive from it**, and the reason is not a
preference. `ActionSettings` declares a member called `validate`, which shadows
`Config.validate()` on every object of a class bridged the way
`config_as_json`'s third-party-parameter pattern bridges one; `config_as_json`
calls that method while it constructs and while it parses, so such a class
cannot be built at all. No `Config` may hold a member of that name. That is
also what makes unfreezing `Settings` moot (section 9.1).

**The priorities of the user interfaces are the one dict member with no
declared keys**, which is `_unchecked_dicts`, and that is what tells them apart
from the actions below: an action name is one this editor has or a mistake,
while a `--ui` name belongs to whatever packages happen to be installed. The
shape of the value is still checked, so a file with text where a table belongs
is refused.

**The key combinations are a dict member.** Its keys are checked against the
ones the class declares, which is the same protection against a misspelled
action name that section 9.1 gets from one attribute per action, and a load
that may use the declared defaults fills in each action a file left out. A
member validator completes a value that did not come from such a load, which
is a value assigned by hand.

**`SettingsConfig` takes `ok_to_use_defaults`** and passes it on, as
`config_as_json` recommends, so it is read in one step wherever it is
constructed from a file: by `load_settings`, and by `config_as_json` for a
block inside an application's configuration that the configuration did not
hold an object for already.

**Nothing here restates what a valid setting is.** Each member validator hands
the value to what `Settings` and `ActionSettings` already say — principle 1 of
section 3 applied to the editor's own settings. Two rules that both classes
need — whether a piece of text adds anything to a file name, and what an
extension without its dot becomes — are functions of the settings module that
both read.

### 9.9 Where a program finds its settings

A program looks in five places and uses the first that answers: the file that
`-c/--cfg` names, the file that the `CFG_EDIT_CFG_JSON` environment variable
names, a file of that program's own in the home folder,
`$HOME/.edit-cfg-json.cfg` there, and finally nowhere at all, which is the
defaults of the editor.

**A file that was named must be there, and a file that was looked for need not
be.** The first two are somebody saying which file to use, so a name that no
file answers to is a refusal with an exit code of its own: running with other
settings than the ones that were asked for is the one thing a lookup must not
do quietly. The two files of the home folder are the lookup itself, and a step
of a lookup that finds nothing is the lookup working.

**One environment variable for every program, and one file of the home folder
per user interface above the shared one.** The variable is a machine or a
session deciding how this editor behaves, and an answer that had to be given
four times would come to be given twice. What the two editors differ about is
their keys and their questions, so a user who wants the window and the terminal
to differ writes one file each and a user who wants one answer writes only the
shared file. The backend that prints once and returns has neither keys nor
questions, so it has no file of its own.

**That file belongs to the user interface and not to the program**, which is
why it is named by the registration of section 8.1: a session the launcher
opens in the window editor is a session in that editor, so it reads the file
that editor's own program reads. The launcher itself has no file of its own
above the shared one, and cannot have: the step that would name it comes after
the choosing, and it is the choosing that this lookup is read for (section
8.1.2).

**It is read with `LoadPolicy.DEFAULTS`**, because a settings file is written
by hand to change one or two things. It is also read **before** anything else
the command line names, because it is what the whole run behaves according to.

**The last step is reachable by name**: a file that names nothing is the
defaults of the editor, so `-c` naming one is how a run asks for them past a
file of the home folder that says something else (section 8.3.5).

### 9.10 Changing the settings file format costs a compatibility rule

**An action added to `ActionSettings` is a change of this library's own file
format**, and so is a setting added to `Settings` and any other change to what
`SettingsConfig` declares.
`config_as_json` matches the keys of a dict member against the ones the class
declares while the file is parsed, before any validator of that class is asked
anything, and a strict load refuses a file that lacks one of them. A load that
may use the declared defaults fills them in instead, at every depth, so a
settings block inside an application's configuration is completed exactly like
a settings file of its own. But an application that declares `SettingsConfig`
as one member of its own configuration and loads strictly refuses every file
written before that action existed. Such an application fails to start over a
key of the editor it embeds, and even a permissive load would mark as filled
in what an older version simply did not write.

**So each such change is accompanied by a rule for reading the older file**,
which is `config_as_json`'s Read Old Configuration File support and is what
section 5.3 already makes visible for an application's own classes. Three
things hold for those rules.

- **Only a difference a released version really wrote belongs in them.**
  `ADDED_ACTIONS` names the actions no released version ever put in a file and
  `ADDED_SETTINGS` names the members none of them held, `ui_priorities` among
  them. Supplying something
  that has always existed would accept a file no version ever produced, and
  would hide a key or a setting that somebody removed by hand.
- **A member added to the class needs the same rule as an action**, and for the
  neighbouring reason: a strict load refuses a file that does not hold a member
  `SettingsConfig` declares, at whatever depth the settings are.
  `ADDED_SETTINGS` is to a member what `ADDED_ACTIONS` is to a key of
  `actions`.
- **What is supplied is read from `Settings` and `ActionSettings` and not
  written again**, for the same reason the declared values of the class are
  (section 9.8): the default of a setting is stated once.
- **They are the declarative rules and nothing else.** A missing-value path
  creates the members above it, so a file with no `actions` at all is given one
  holding those entries. That is harmless, and deliberately not guarded
  against: a settings file is written by `--edit-settings` saving one, which
  writes every member and every action, so a file without that member is not a
  file any version wrote. A strict load still refuses such a file, because the
  key check then asks for the actions the rules say nothing about, and a load
  that may use the declared defaults fills those in.

**A run that needed such a rule says so.** `load_settings` names the file the
lookup used and asks for it to be opened with `--edit-settings` and saved,
which is what writes every value the current version has. The words are printed
there and not by a `config_as_json.MigrateCfgWarnHook`, because a hook prints
while the file is parsed and `load_config` collects what a parse says into
diagnostics that it shows only when the load *failed*; it also builds its own
configuration object, so a hook handed to it is never the one that records
anything.

## 10. Testing strategy

### 10.1 Core

The core needs no UI and no display, and it is where essentially all the logic
lives. If a behaviour can only be tested through a backend, that is evidence
the behaviour is in the wrong package.

**A printout of the model is evidence about the core and never about a
backend.** The non-interactive backend is a test instrument as much as it is a
user interface, and what it can testify to is what the model holds. What only a
user can reach — a control that is pressed, a field that loses the focus, a
question that is answered — is tested where it exists, in sections 10.2 to
10.4.

### 10.2 Tkinter: three categories

Experience with other Tkinter applications says one category is not enough. Tk
tests fall into three groups with genuinely different requirements:

1. **Stubbed** — real Tk is never called; widgets are monkey-patched or
   otherwise replaced. Runs anywhere, fast, no display. This is the
   default category and holds most Tk tests.
2. **`root_or_skip()`** — a fixture returning a *withdrawn* Tk root, or
   skipping when no display is available. Real Tk, no visible window,
   still automatable. Most stubbed tests should have a companion test
   in this category.
3. **Focus sensitive** — must run on a real display, and any user
   activity that changes what has focus disturbs them. These cannot run
   automatically. They are run manually, by a person who knows no other
   display activity is happening.

Category 3 maps directly onto `BuildSpec.excluded_test_markers`, whose own
docstring uses `focus_sensitive` as its example and notes such tests are
**deselected** rather than collected — so they never appear in the summary as
skipped. `./run_focus_sensitive_tests.py` is how they are run on demand: that
marker over `edit_tk/test` in the virtual environment the build made, which is
what keeps a source tree newer than the installed packages from aborting one
test and taking the next down with it.

**Interaction to be aware of**: `BuildSpec.readme_summary_max_skipped` is how
many skipped tests a run may have and still write the README test summary, and
`custom_build_tools/custom_spec.py` sets it to `15` rather than leaving it at
the default `0`. Category 2 is what it is set for: those tests run on a machine
with a display and skip on a headless one, and a summary that only a machine
with a display could ever publish would be a summary nobody published. The
number is a ceiling and not a licence — a run that skipped more than that
writes no summary, because that is no longer the same test suite.

### 10.3 Test the same code both ways

Where it is affordable, the same code path gets a stubbed test *and* a real-Tk
(withdrawn) test. This is deliberate duplication, because the two fail in
opposite directions: stubs drift from real Tk behaviour and quietly stop being
evidence of anything, and real Tk masks logic errors behind widget defaults and
silent coercions, so a wrong value can still produce a passing assertion. A
discrepancy between the two runs is itself a finding.

One thing a withdrawn root cannot answer is where the pointer is: Tk delivers
`<Enter>` and `<Leave>` to a mapped window only, and `event_generate` does not
change that, so the tooltip of section 4.10 has a stubbed test and no companion
in category 2.

### 10.4 Textual

Textual can be driven headlessly in-process, so it does not need the three-way
split — the equivalent of the withdrawn root runs everywhere, including in CI.
The stubbed-versus-real duality of section 10.3 still applies where it is
cheap. The headless driver API is confirmed against the pinned `textual`
version rather than assumed.

## 11. Rejected alternatives

- **One distribution with `[tk]` and `[textual]` extras.** Simpler releases and
  no compatibility matrix, but it gives a third-party backend author no package
  to depend on, and `tkinter` is not installable from PyPI, so a `[tk]` extra
  would install nothing.
- **PEP 420 namespace package.** Section 2.2.
- **One repository per package.** Correct only if a backend gets a separate
  maintainer. Today it would mean releasing the core to PyPI before either
  backend could test against it, while the core API is still moving.
- **Read-only constraint accessors on `config_as_json` validators.**
  Applications may define arbitrary validator subclasses, so this would work
  for known classes and silently fail for the rest — which is also why a range
  or a set of allowed values is never explained by the editor. Sections 3 and
  4.3.
- **Editing a live `Config` object.** Section 4.2.
- **An element invented for a member that nothing says anything about.**
  Permanently out of scope: where no declared element, no held element and no
  declared type says what an element would be, only the application knows.
  Such a member offers removing and moving instead. `list[str]` is not that
  case — the empty text there reads the application's own annotation. Sections
  4.1 and 4.9.
- **An entry invented for an empty dict from its declared type.** A declared
  type says what a new value would be and nothing about whether
  `Config.check_dict_parse` would accept the key beside it, so the control
  would produce a refusal. Where that check does not reach, the entry is
  offered. Section 4.9.
- **A dict type offered where the class holds no dict, or anything else where
  it holds one.** The same check one step up refuses a dict written for a
  member whose value is not one, even an empty dict, and refuses `null` written
  for one whose value is a dict, so such a type is left out of the pull-down
  and the line below says why. A list is unaffected. Sections 4.2, 4.9 and
  4.12.
- **A named key of a dict that vanishes when its object is taken away.** It is
  what the file does, but nothing would then name that key again, so clearing
  it would be a way of losing it. Sections 4.1 and 4.9.
- **Adding and removing the object of a place that holds one or none.** It was
  what such a place had until step 31D of the plan: a `+` that made the object
  and a `-` that took it away. Once every row has a pull-down of its types, the
  same two states are `StageConfig` and `None` in it, as they are `str` and
  `None` for a text, and two controls for one choice would be two ways of
  doing one thing, one of them unlike every other row. `+` and `-` are kept for
  what they are really about, an element of a list or an entry of a dict.
  Sections 4.9 and 4.12.
- **A row only for the omitted members the editor can make a value for.** It
  would make the existence of a row a second thing to explain. Every member of
  the configuration has a row, and one whose kind nothing says is an ordinary
  field holding `null`. Sections 4.1 and 4.9.
- **A raw JSON editing surface for a sub-object whose class cannot be read.**
  Not needed for that case: the class of a nested object is named by its
  declaration, and one the editor cannot construct says so rather than offering
  a control that refuses every press. An editing surface for a whole *subtree*
  — a text area holding the JSON of one node — is a different question, and one
  the editor has not answered yet.
- **The user changing the type metadata of a leaf to a kind of their own.**
  The one thing it would have been useful for — telling a `None` apart from an
  empty text in an `Optional[str]` — is answered by the two states of section
  4.2, and a kind chosen by the user would mostly produce a value the
  application refuses. This entry used to reject the user changing the type of
  a leaf at all, and step 31 of the plan narrowed it on purpose: what is built
  is the user choosing among the types the application *declared*, with every
  type the class would refuse left out of the choice (section 4.12), which is
  the answer to the worry this entry recorded.
- **A `parent` argument on the backend classes.** `TkEditor(parent=...)` reads
  well until `run_editor` has to mean "run to completion" with no parent and
  "mount and return" with one, which makes `edit()` return `None` before the
  user has done anything and stops the protocol's one sentence from being true.
  Section 8.2.3.
- **A backend that detects the toolkit instance for itself.** It rests on
  `tkinter._default_root` and `textual._context.active_app`, both private, to
  guess what the application could have said. Section 8.2.1.
- **One widget argument only, with the application creating any window of its
  own.** Every application that wants a window of its own then writes the same
  five lines of `tkinter` against this library rather than with it. Passing
  `area` gets those five lines back. Section 8.2.2.
- **Blocking while embedded, with Tk's nested `wait_window`.** Possible in one
  backend and impossible in the other, which is the worst place for a
  difference between them. Section 8.2.3.
- **Tk key bindings on each field the editor creates.** It scopes the keys the
  way embedding needs and leaves a key dead the moment the focus is on a
  button, where a Tk focus lands as soon as anything is pressed. Section 8.2.7.
- **A focusable Tk panel with the bindings on it.** It would put the editor
  into the application's tab order, which is the application's decision.
  Section 8.2.2.
- **`close()` answering whether the editor really closed.** Useful in Tk and
  impossible in Textual, whose question is a modal screen with a callback;
  `on_close` is the answer both can give. Section 8.2.3.
- **Saving on the way out of a session with unsaved changes.** A third answer
  would have to cope with a refused save, with no destination chosen yet, and
  with Save-as opening from inside a confirmation. Save and then close is one
  keystroke more and no new state. Section 7.2.
- **`Settings` unfrozen and bridged into a `Config`.** Impossible:
  `ActionSettings` declares `validate`, which shadows `Config.validate()`, and
  `config_as_json` calls that method while it constructs and parses. Section
  9.8.
- **The key combinations as a nested `Config` object.** `config_as_json` reads
  a nested object whole, so every settings file would have had to name every
  action. Section 9.8.
- **Resolving a `SettingsSource` callable once and keeping the answer.** An
  application that can answer at that moment can pass the `Settings` object
  itself. Section 9.4.
- **A second option for making a settings file that does not exist yet.**
  `--edit-settings` with no `-i` already starts from the declared values.
  Section 8.3.2.
- **A single `module:Class` argument instead of `--module`/`--file` with
  `--class`.** It reads better, and it would have to guess module from path,
  make a Windows drive letter a special case, and take the refusal of a missing
  or doubled location away from `argparse`. Section 8.3.2.
- **An option per setting on the command line.** A flag per `Settings`
  attribute, and a second way of saying inside one run what a settings file
  says, with nothing to decide which wins. Section 8.3.5.
- **A draft file holding the raw JSON buffer.** It is the escape hatch that
  would preserve "invalid cannot be saved" for a long editing session that is
  still invalid, whose only way out is otherwise to discard it. No draft file
  is implemented, and none will be. Section 7.1.
