# Table of Contents

* [edit\_cfg\_json\_tk.old\_tk](#edit_cfg_json_tk.old_tk)
  * [FIRST\_DARWIN\_OF\_MACOS\_27](#edit_cfg_json_tk.old_tk.FIRST_DARWIN_OF_MACOS_27)
  * [MIN\_TK\_ON\_MACOS\_27](#edit_cfg_json_tk.old_tk.MIN_TK_ON_MACOS_27)
  * [OLD\_TK\_TITLE](#edit_cfg_json_tk.old_tk.OLD_TK_TITLE)
  * [\_REPORTED](#edit_cfg_json_tk.old_tk._REPORTED)
  * [bad\_tk\_version\_for\_os](#edit_cfg_json_tk.old_tk.bad_tk_version_for_os)
  * [warn\_if\_bad\_tk\_version](#edit_cfg_json_tk.old_tk.warn_if_bad_tk_version)
  * [\_old\_tk\_level](#edit_cfg_json_tk.old_tk._old_tk_level)
  * [\_is\_macos\_27\_or\_later](#edit_cfg_json_tk.old_tk._is_macos_27_or_later)
  * [\_tk\_patch\_level](#edit_cfg_json_tk.old_tk._tk_patch_level)
  * [\_numbers](#edit_cfg_json_tk.old_tk._numbers)
  * [\_old\_tk\_message](#edit_cfg_json_tk.old_tk._old_tk_message)
  * [\_report\_old\_tk](#edit_cfg_json_tk.old_tk._report_old_tk)
* [edit\_cfg\_json\_tk.tk\_version](#edit_cfg_json_tk.tk_version)
  * [MAIN\_PACKAGE](#edit_cfg_json_tk.tk_version.MAIN_PACKAGE)
  * [TkVersionReporter](#edit_cfg_json_tk.tk_version.TkVersionReporter)
    * [package\_names](#edit_cfg_json_tk.tk_version.TkVersionReporter.package_names)
    * [get\_main\_package\_name](#edit_cfg_json_tk.tk_version.TkVersionReporter.get_main_package_name)
* [edit\_cfg\_json\_tk.tk\_ui](#edit_cfg_json_tk.tk_ui)
  * [TK\_PRIORITY](#edit_cfg_json_tk.tk_ui.TK_PRIORITY)
  * [HOME\_SETTINGS](#edit_cfg_json_tk.tk_ui.HOME_SETTINGS)
  * [tk\_can\_run](#edit_cfg_json_tk.tk_ui.tk_can_run)
  * [TK\_UI](#edit_cfg_json_tk.tk_ui.TK_UI)
* [edit\_cfg\_json\_tk.tk\_editor](#edit_cfg_json_tk.tk_editor)
  * [VALIDATE\_TEXT](#edit_cfg_json_tk.tk_editor.VALIDATE_TEXT)
  * [SAVE\_TEXT](#edit_cfg_json_tk.tk_editor.SAVE_TEXT)
  * [SAVE\_AS\_TEXT](#edit_cfg_json_tk.tk_editor.SAVE_AS_TEXT)
  * [EXPLAIN\_TEXT](#edit_cfg_json_tk.tk_editor.EXPLAIN_TEXT)
  * [CHOOSE\_TEXT](#edit_cfg_json_tk.tk_editor.CHOOSE_TEXT)
  * [FOLD\_ALL\_TEXT](#edit_cfg_json_tk.tk_editor.FOLD_ALL_TEXT)
  * [OPEN\_ALL\_TEXT](#edit_cfg_json_tk.tk_editor.OPEN_ALL_TEXT)
  * [FOLD\_SHUT\_TEXT](#edit_cfg_json_tk.tk_editor.FOLD_SHUT_TEXT)
  * [FOLD\_OPEN\_TEXT](#edit_cfg_json_tk.tk_editor.FOLD_OPEN_TEXT)
  * [CLOSE\_TEXT](#edit_cfg_json_tk.tk_editor.CLOSE_TEXT)
  * [StateWidgets](#edit_cfg_json_tk.tk_editor.StateWidgets)
    * [title](#edit_cfg_json_tk.tk_editor.StateWidgets.title)
    * [docstring](#edit_cfg_json_tk.tk_editor.StateWidgets.docstring)
    * [verdict](#edit_cfg_json_tk.tk_editor.StateWidgets.verdict)
    * [saving](#edit_cfg_json_tk.tk_editor.StateWidgets.saving)
    * [explained](#edit_cfg_json_tk.tk_editor.StateWidgets.explained)
    * [chosen](#edit_cfg_json_tk.tk_editor.StateWidgets.chosen)
    * [folding](#edit_cfg_json_tk.tk_editor.StateWidgets.folding)
    * [finding](#edit_cfg_json_tk.tk_editor.StateWidgets.finding)
  * [EditorWidgets](#edit_cfg_json_tk.tk_editor.EditorWidgets)
    * [\_\_init\_\_](#edit_cfg_json_tk.tk_editor.EditorWidgets.__init__)
    * [\_focus\_first\_value](#edit_cfg_json_tk.tk_editor.EditorWidgets._focus_first_value)
    * [release\_keys](#edit_cfg_json_tk.tk_editor.EditorWidgets.release_keys)
    * [close\_editor](#edit_cfg_json_tk.tk_editor.EditorWidgets.close_editor)
    * [least\_size](#edit_cfg_json_tk.tk_editor.EditorWidgets.least_size)
    * [label\_text](#edit_cfg_json_tk.tk_editor.EditorWidgets.label_text)
    * [verdict\_text\_shown](#edit_cfg_json_tk.tk_editor.EditorWidgets.verdict_text_shown)
    * [save\_text\_shown](#edit_cfg_json_tk.tk_editor.EditorWidgets.save_text_shown)
    * [wrong\_shown](#edit_cfg_json_tk.tk_editor.EditorWidgets.wrong_shown)
    * [element\_texts](#edit_cfg_json_tk.tk_editor.EditorWidgets.element_texts)
    * [docstring\_shown](#edit_cfg_json_tk.tk_editor.EditorWidgets.docstring_shown)
    * [\_add\_docstring](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_docstring)
    * [\_add\_load\_message](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_load_message)
    * [\_add\_verdict](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_verdict)
    * [\_add\_saving](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_saving)
    * [\_add\_buttons](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_buttons)
    * [\_add\_fold\_all](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_fold_all)
    * [\_searched](#edit_cfg_json_tk.tk_editor.EditorWidgets._searched)
    * [\_reach\_found](#edit_cfg_json_tk.tk_editor.EditorWidgets._reach_found)
    * [\_show\_found](#edit_cfg_json_tk.tk_editor.EditorWidgets._show_found)
    * [\_bind\_keys](#edit_cfg_json_tk.tk_editor.EditorWidgets._bind_keys)
    * [\_create\_rows](#edit_cfg_json_tk.tk_editor.EditorWidgets._create_rows)
    * [\_build\_rows](#edit_cfg_json_tk.tk_editor.EditorWidgets._build_rows)
    * [\_add\_row](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_row)
    * [\_rows\_changed](#edit_cfg_json_tk.tk_editor.EditorWidgets._rows_changed)
    * [\_type\_setter](#edit_cfg_json_tk.tk_editor.EditorWidgets._type_setter)
    * [\_add\_subtree](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_subtree)
    * [\_add\_fold](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_fold)
    * [\_folder](#edit_cfg_json_tk.tk_editor.EditorWidgets._folder)
    * [\_fold\_all](#edit_cfg_json_tk.tk_editor.EditorWidgets._fold_all)
    * [\_show\_rows](#edit_cfg_json_tk.tk_editor.EditorWidgets._show_rows)
    * [\_show\_subtrees](#edit_cfg_json_tk.tk_editor.EditorWidgets._show_subtrees)
    * [\_indent](#edit_cfg_json_tk.tk_editor.EditorWidgets._indent)
    * [\_show\_fold\_all](#edit_cfg_json_tk.tk_editor.EditorWidgets._show_fold_all)
    * [\_show\_row\_texts](#edit_cfg_json_tk.tk_editor.EditorWidgets._show_row_texts)
    * [\_add\_description](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_description)
    * [\_add\_value](#edit_cfg_json_tk.tk_editor.EditorWidgets._add_value)
    * [\_validate](#edit_cfg_json_tk.tk_editor.EditorWidgets._validate)
    * [\_save](#edit_cfg_json_tk.tk_editor.EditorWidgets._save)
    * [\_save\_as](#edit_cfg_json_tk.tk_editor.EditorWidgets._save_as)
    * [\_explain](#edit_cfg_json_tk.tk_editor.EditorWidgets._explain)
    * [\_show\_explanations](#edit_cfg_json_tk.tk_editor.EditorWidgets._show_explanations)
    * [\_choose](#edit_cfg_json_tk.tk_editor.EditorWidgets._choose)
    * [\_show\_choices](#edit_cfg_json_tk.tk_editor.EditorWidgets._show_choices)
    * [\_show\_values](#edit_cfg_json_tk.tk_editor.EditorWidgets._show_values)
    * [\_show\_member\_texts](#edit_cfg_json_tk.tk_editor.EditorWidgets._show_member_texts)
    * [\_refresh](#edit_cfg_json_tk.tk_editor.EditorWidgets._refresh)
    * [\_show\_state](#edit_cfg_json_tk.tk_editor.EditorWidgets._show_state)
* [edit\_cfg\_json\_tk.tk\_rows](#edit_cfg_json_tk.tk_rows)
  * [RowWidgets](#edit_cfg_json_tk.tk_rows.RowWidgets)
    * [frame](#edit_cfg_json_tk.tk_rows.RowWidgets.frame)
    * [fold](#edit_cfg_json_tk.tk_rows.RowWidgets.fold)
    * [types](#edit_cfg_json_tk.tk_rows.RowWidgets.types)
    * [field](#edit_cfg_json_tk.tk_rows.RowWidgets.field)
    * [mark](#edit_cfg_json_tk.tk_rows.RowWidgets.mark)
    * [subtree](#edit_cfg_json_tk.tk_rows.RowWidgets.subtree)
    * [description](#edit_cfg_json_tk.tk_rows.RowWidgets.description)
    * [diagnostic](#edit_cfg_json_tk.tk_rows.RowWidgets.diagnostic)
    * [elements](#edit_cfg_json_tk.tk_rows.RowWidgets.elements)
  * [names\_width](#edit_cfg_json_tk.tk_rows.names_width)
  * [show\_below](#edit_cfg_json_tk.tk_rows.show_below)
* [edit\_cfg\_json\_tk.tk\_tooltip](#edit_cfg_json_tk.tk_tooltip)
  * [TOOLTIP\_BACKGROUND](#edit_cfg_json_tk.tk_tooltip.TOOLTIP_BACKGROUND)
  * [TOOLTIP\_BORDER](#edit_cfg_json_tk.tk_tooltip.TOOLTIP_BORDER)
  * [TOOLTIP\_OFFSET](#edit_cfg_json_tk.tk_tooltip.TOOLTIP_OFFSET)
  * [TOOLTIP\_PADDING](#edit_cfg_json_tk.tk_tooltip.TOOLTIP_PADDING)
  * [TOOLTIP\_WIDTH](#edit_cfg_json_tk.tk_tooltip.TOOLTIP_WIDTH)
  * [\_inside](#edit_cfg_json_tk.tk_tooltip._inside)
  * [Tooltip](#edit_cfg_json_tk.tk_tooltip.Tooltip)
    * [\_\_init\_\_](#edit_cfg_json_tk.tk_tooltip.Tooltip.__init__)
    * [text](#edit_cfg_json_tk.tk_tooltip.Tooltip.text)
    * [\_shower](#edit_cfg_json_tk.tk_tooltip.Tooltip._shower)
    * [\_hider](#edit_cfg_json_tk.tk_tooltip.Tooltip._hider)
    * [\_show](#edit_cfg_json_tk.tk_tooltip.Tooltip._show)
    * [\_made](#edit_cfg_json_tk.tk_tooltip.Tooltip._made)
    * [\_put](#edit_cfg_json_tk.tk_tooltip.Tooltip._put)
    * [\_hide](#edit_cfg_json_tk.tk_tooltip.Tooltip._hide)
* [edit\_cfg\_json\_tk.showing](#edit_cfg_json_tk.showing)
  * [when\_shown](#edit_cfg_json_tk.showing.when_shown)
* [edit\_cfg\_json\_tk.tk\_find](#edit_cfg_json_tk.tk_find)
  * [FIND\_FIELD\_NAME](#edit_cfg_json_tk.tk_find.FIND_FIELD_NAME)
  * [FIND\_LABEL\_TEXT](#edit_cfg_json_tk.tk_find.FIND_LABEL_TEXT)
  * [FIND\_NEXT\_TEXT](#edit_cfg_json_tk.tk_find.FIND_NEXT_TEXT)
  * [FIND\_NEXT\_TIP](#edit_cfg_json_tk.tk_find.FIND_NEXT_TIP)
  * [FIND\_TICK\_LABELS](#edit_cfg_json_tk.tk_find.FIND_TICK_LABELS)
  * [FindWidgets](#edit_cfg_json_tk.tk_find.FindWidgets)
    * [text](#edit_cfg_json_tk.tk_find.FindWidgets.text)
    * [entry](#edit_cfg_json_tk.tk_find.FindWidgets.entry)
    * [ticks](#edit_cfg_json_tk.tk_find.FindWidgets.ticks)
    * [line](#edit_cfg_json_tk.tk_find.FindWidgets.line)
  * [FindPanel](#edit_cfg_json_tk.tk_find.FindPanel)
    * [\_\_init\_\_](#edit_cfg_json_tk.tk_find.FindPanel.__init__)
    * [focus](#edit_cfg_json_tk.tk_find.FindPanel.focus)
    * [find\_next](#edit_cfg_json_tk.tk_find.FindPanel.find_next)
    * [show](#edit_cfg_json_tk.tk_find.FindPanel.show)
    * [\_add\_entry](#edit_cfg_json_tk.tk_find.FindPanel._add_entry)
    * [\_add\_ticks](#edit_cfg_json_tk.tk_find.FindPanel._add_ticks)
    * [\_add\_tick](#edit_cfg_json_tk.tk_find.FindPanel._add_tick)
    * [\_add\_next](#edit_cfg_json_tk.tk_find.FindPanel._add_next)
    * [\_typed](#edit_cfg_json_tk.tk_find.FindPanel._typed)
    * [\_entered](#edit_cfg_json_tk.tk_find.FindPanel._entered)
    * [\_toggled](#edit_cfg_json_tk.tk_find.FindPanel._toggled)
    * [\_options](#edit_cfg_json_tk.tk_find.FindPanel._options)
* [edit\_cfg\_json\_tk.key\_names](#edit_cfg_json_tk.key_names)
  * [MODIFIERS](#edit_cfg_json_tk.key_names.MODIFIERS)
  * [KEY\_NAMES](#edit_cfg_json_tk.key_names.KEY_NAMES)
  * [\_tk\_key](#edit_cfg_json_tk.key_names._tk_key)
  * [tk\_sequence](#edit_cfg_json_tk.key_names.tk_sequence)
* [edit\_cfg\_json\_tk.old\_tk\_pytest](#edit_cfg_json_tk.old_tk_pytest)
  * [OLD\_TK\_MARKER](#edit_cfg_json_tk.old_tk_pytest.OLD_TK_MARKER)
  * [OLD\_TK\_REASON](#edit_cfg_json_tk.old_tk_pytest.OLD_TK_REASON)
  * [register\_old\_tk](#edit_cfg_json_tk.old_tk_pytest.register_old_tk)
  * [skip\_on\_old\_tk](#edit_cfg_json_tk.old_tk_pytest.skip_on_old_tk)
  * [\_old\_tk](#edit_cfg_json_tk.old_tk_pytest._old_tk)
  * [pytest\_configure](#edit_cfg_json_tk.old_tk_pytest.pytest_configure)
  * [pytest\_runtest\_setup](#edit_cfg_json_tk.old_tk_pytest.pytest_runtest_setup)
* [edit\_cfg\_json\_tk.tk\_types](#edit_cfg_json_tk.tk_types)
  * [type\_widths](#edit_cfg_json_tk.tk_types.type_widths)
  * [TypeWidget](#edit_cfg_json_tk.tk_types.TypeWidget)
    * [\_\_init\_\_](#edit_cfg_json_tk.tk_types.TypeWidget.__init__)
    * [show](#edit_cfg_json_tk.tk_types.TypeWidget.show)
* [edit\_cfg\_json\_tk.tk\_look](#edit_cfg_json_tk.tk_look)
  * [NAME\_COLUMN\_WIDTH](#edit_cfg_json_tk.tk_look.NAME_COLUMN_WIDTH)
  * [LEAST\_FIELD\_WIDTH](#edit_cfg_json_tk.tk_look.LEAST_FIELD_WIDTH)
  * [PADDING](#edit_cfg_json_tk.tk_look.PADDING)
  * [DESCRIPTION\_INDENT](#edit_cfg_json_tk.tk_look.DESCRIPTION_INDENT)
  * [TREE\_INDENT](#edit_cfg_json_tk.tk_look.TREE_INDENT)
  * [ROW\_FONT](#edit_cfg_json_tk.tk_look.ROW_FONT)
  * [BLANK\_WIDTH](#edit_cfg_json_tk.tk_look.BLANK_WIDTH)
  * [FOLD\_WIDTH](#edit_cfg_json_tk.tk_look.FOLD_WIDTH)
  * [ELEMENT\_WIDTH](#edit_cfg_json_tk.tk_look.ELEMENT_WIDTH)
  * [FIND\_WIDTH](#edit_cfg_json_tk.tk_look.FIND_WIDTH)
  * [LEAST\_WRAP\_WIDTH](#edit_cfg_json_tk.tk_look.LEAST_WRAP_WIDTH)
  * [EMPHASIS\_COLOURS](#edit_cfg_json_tk.tk_look.EMPHASIS_COLOURS)
  * [FIELD\_BACKGROUND](#edit_cfg_json_tk.tk_look.FIELD_BACKGROUND)
  * [FIELD\_FOREGROUND](#edit_cfg_json_tk.tk_look.FIELD_FOREGROUND)
  * [FIELD\_BORDER](#edit_cfg_json_tk.tk_look.FIELD_BORDER)
  * [MEMBER\_CHOICE\_NAME](#edit_cfg_json_tk.tk_look.MEMBER_CHOICE_NAME)
  * [MEMBER\_LABEL\_NAME](#edit_cfg_json_tk.tk_look.MEMBER_LABEL_NAME)
  * [MEMBER\_TYPE\_NAME](#edit_cfg_json_tk.tk_look.MEMBER_TYPE_NAME)
  * [TYPE\_COLOUR](#edit_cfg_json_tk.tk_look.TYPE_COLOUR)
  * [MEMBER\_FIELD\_NAME](#edit_cfg_json_tk.tk_look.MEMBER_FIELD_NAME)
  * [edit\_field](#edit_cfg_json_tk.tk_look.edit_field)
  * [choice\_field](#edit_cfg_json_tk.tk_look.choice_field)
  * [row\_font](#edit_cfg_json_tk.tk_look.row_font)
  * [blank\_image](#edit_cfg_json_tk.tk_look.blank_image)
  * [name\_label](#edit_cfg_json_tk.tk_look.name_label)
  * [fold\_button](#edit_cfg_json_tk.tk_look.fold_button)
  * [fold\_space](#edit_cfg_json_tk.tk_look.fold_space)
  * [type\_field](#edit_cfg_json_tk.tk_look.type_field)
  * [menu\_of](#edit_cfg_json_tk.tk_look.menu_of)
  * [fill\_menu](#edit_cfg_json_tk.tk_look.fill_menu)
  * [shown\_text](#edit_cfg_json_tk.tk_look.shown_text)
  * [told](#edit_cfg_json_tk.tk_look.told)
  * [show\_emphasis](#edit_cfg_json_tk.tk_look.show_emphasis)
  * [wrap\_to\_width](#edit_cfg_json_tk.tk_look.wrap_to_width)
  * [label\_text](#edit_cfg_json_tk.tk_look.label_text)
  * [place\_text](#edit_cfg_json_tk.tk_look.place_text)
* [edit\_cfg\_json\_tk.tk\_child](#edit_cfg_json_tk.tk_child)
  * [PROBE](#edit_cfg_json_tk.tk_child.PROBE)
  * [POP\_UP](#edit_cfg_json_tk.tk_child.POP_UP)
  * [child\_tk\_level](#edit_cfg_json_tk.tk_child.child_tk_level)
  * [child\_pop\_up](#edit_cfg_json_tk.tk_child.child_pop_up)
* [edit\_cfg\_json\_tk.tk\_elements](#edit_cfg_json_tk.tk_elements)
  * [ADD\_TEXT](#edit_cfg_json_tk.tk_elements.ADD_TEXT)
  * [REMOVE\_TEXT](#edit_cfg_json_tk.tk_elements.REMOVE_TEXT)
  * [EARLIER\_TEXT](#edit_cfg_json_tk.tk_elements.EARLIER_TEXT)
  * [LATER\_TEXT](#edit_cfg_json_tk.tk_elements.LATER_TEXT)
  * [element\_controls](#edit_cfg_json_tk.tk_elements.element_controls)
  * [\_control](#edit_cfg_json_tk.tk_elements._control)
  * [\_adder](#edit_cfg_json_tk.tk_elements._adder)
  * [\_remover](#edit_cfg_json_tk.tk_elements._remover)
  * [\_mover](#edit_cfg_json_tk.tk_elements._mover)
* [edit\_cfg\_json\_tk.scrolling](#edit_cfg_json_tk.scrolling)
  * [BODY\_HEIGHT](#edit_cfg_json_tk.scrolling.BODY_HEIGHT)
  * [BODY\_WIDTH](#edit_cfg_json_tk.scrolling.BODY_WIDTH)
  * [\_wheel\_step](#edit_cfg_json_tk.scrolling._wheel_step)
  * [\_touch\_step](#edit_cfg_json_tk.scrolling._touch_step)
  * [\_scrolled\_height](#edit_cfg_json_tk.scrolling._scrolled_height)
  * [\_scroll\_by](#edit_cfg_json_tk.scrolling._scroll_by)
  * [\_scroll\_precisely](#edit_cfg_json_tk.scrolling._scroll_precisely)
  * [\_bind\_wheel](#edit_cfg_json_tk.scrolling._bind_wheel)
  * [\_fit\_body](#edit_cfg_json_tk.scrolling._fit_body)
  * [\_fit\_width](#edit_cfg_json_tk.scrolling._fit_width)
  * [ScrollingArea](#edit_cfg_json_tk.scrolling.ScrollingArea)
    * [area](#edit_cfg_json_tk.scrolling.ScrollingArea.area)
    * [body](#edit_cfg_json_tk.scrolling.ScrollingArea.body)
    * [canvas](#edit_cfg_json_tk.scrolling.ScrollingArea.canvas)
  * [bring\_into\_view](#edit_cfg_json_tk.scrolling.bring_into_view)
  * [scrolling\_body](#edit_cfg_json_tk.scrolling.scrolling_body)
* [edit\_cfg\_json\_tk.tk\_panel](#edit_cfg_json_tk.tk_panel)
  * [TkEditorPanel](#edit_cfg_json_tk.tk_panel.TkEditorPanel)
    * [\_\_init\_\_](#edit_cfg_json_tk.tk_panel.TkEditorPanel.__init__)
    * [\_take\_grab](#edit_cfg_json_tk.tk_panel.TkEditorPanel._take_grab)
    * [model](#edit_cfg_json_tk.tk_panel.TkEditorPanel.model)
    * [saved\_config](#edit_cfg_json_tk.tk_panel.TkEditorPanel.saved_config)
    * [close](#edit_cfg_json_tk.tk_panel.TkEditorPanel.close)
    * [\_end\_session](#edit_cfg_json_tk.tk_panel.TkEditorPanel._end_session)
  * [\_built\_widget](#edit_cfg_json_tk.tk_panel._built_widget)
  * [\_focus\_taker](#edit_cfg_json_tk.tk_panel._focus_taker)
  * [\_grabbed](#edit_cfg_json_tk.tk_panel._grabbed)
  * [TkEditor](#edit_cfg_json_tk.tk_panel.TkEditor)
    * [\_\_init\_\_](#edit_cfg_json_tk.tk_panel.TkEditor.__init__)
    * [run\_editor](#edit_cfg_json_tk.tk_panel.TkEditor.run_editor)
  * [edit](#edit_cfg_json_tk.tk_panel.edit)
* [edit\_cfg\_json\_tk.tk\_scope](#edit_cfg_json_tk.tk_scope)
  * [TAG\_PREFIX](#edit_cfg_json_tk.tk_scope.TAG_PREFIX)
  * [\_scope\_numbers](#edit_cfg_json_tk.tk_scope._scope_numbers)
  * [\_key\_handler](#edit_cfg_json_tk.tk_scope._key_handler)
  * [KeyScope](#edit_cfg_json_tk.tk_scope.KeyScope)
    * [\_\_init\_\_](#edit_cfg_json_tk.tk_scope.KeyScope.__init__)
    * [tag](#edit_cfg_json_tk.tk_scope.KeyScope.tag)
    * [bind\_key](#edit_cfg_json_tk.tk_scope.KeyScope.bind_key)
    * [bind\_event](#edit_cfg_json_tk.tk_scope.KeyScope.bind_event)
    * [reach](#edit_cfg_json_tk.tk_scope.KeyScope.reach)
    * [\_reach](#edit_cfg_json_tk.tk_scope.KeyScope._reach)
    * [release](#edit_cfg_json_tk.tk_scope.KeyScope.release)
* [edit\_cfg\_json\_tk.\_\_main\_\_](#edit_cfg_json_tk.__main__)
  * [PROGRAM](#edit_cfg_json_tk.__main__.PROGRAM)
  * [main](#edit_cfg_json_tk.__main__.main)
* [edit\_cfg\_json\_tk.tk\_values](#edit_cfg_json_tk.tk_values)
  * [ValueWidgets](#edit_cfg_json_tk.tk_values.ValueWidgets)
    * [\_\_init\_\_](#edit_cfg_json_tk.tk_values.ValueWidgets.__init__)
    * [\_made\_chooser](#edit_cfg_json_tk.tk_values.ValueWidgets._made_chooser)
    * [reached](#edit_cfg_json_tk.tk_values.ValueWidgets.reached)
    * [show\_way](#edit_cfg_json_tk.tk_values.ValueWidgets.show_way)
    * [show\_value](#edit_cfg_json_tk.tk_values.ValueWidgets.show_value)
    * [\_write\_field](#edit_cfg_json_tk.tk_values.ValueWidgets._write_field)
    * [\_left\_field](#edit_cfg_json_tk.tk_values.ValueWidgets._left_field)
* [edit\_cfg\_json\_tk.tk\_ask](#edit_cfg_json_tk.tk_ask)
  * [SAVE\_AS\_TITLE](#edit_cfg_json_tk.tk_ask.SAVE_AS_TITLE)
  * [CONFIG\_FILES](#edit_cfg_json_tk.tk_ask.CONFIG_FILES)
  * [ALL\_FILES](#edit_cfg_json_tk.tk_ask.ALL_FILES)
  * [ADD\_KEY\_TITLE](#edit_cfg_json_tk.tk_ask.ADD_KEY_TITLE)
  * [ADD\_KEY\_PROMPT](#edit_cfg_json_tk.tk_ask.ADD_KEY_PROMPT)
  * [CLOSE\_TITLE](#edit_cfg_json_tk.tk_ask.CLOSE_TITLE)
  * [OVERWRITE\_TITLE](#edit_cfg_json_tk.tk_ask.OVERWRITE_TITLE)
  * [REPLACED\_TITLE](#edit_cfg_json_tk.tk_ask.REPLACED_TITLE)
  * [\_file\_types](#edit_cfg_json_tk.tk_ask._file_types)
  * [asked\_file](#edit_cfg_json_tk.tk_ask.asked_file)
  * [\_answered\_yes](#edit_cfg_json_tk.tk_ask._answered_yes)
  * [may\_close](#edit_cfg_json_tk.tk_ask.may_close)
  * [may\_overwrite](#edit_cfg_json_tk.tk_ask.may_overwrite)
  * [tell\_replaced](#edit_cfg_json_tk.tk_ask.tell_replaced)
  * [asked\_key](#edit_cfg_json_tk.tk_ask.asked_key)

<a id="edit_cfg_json_tk.old_tk"></a>

# edit\_cfg\_json\_tk.old\_tk

Detect a Tk too old for the operating system, and warn the user.

macOS 27 changed a behaviour in a way that makes Tk older than 9.0.5 randomly
hang in menus and in some button presses, and sometimes when it first shows a
window after the computer has started. Tk comes with the Python installation,
so the cure is to install a newer Python. It is the version of Tk that counts
and not the one of Tcl, which differs: Tcl 9.0.4 often comes with Tk 9.0.5.

`bad_tk_version_for_os` tells whether the Tk in use is too old for the
operating system, and `warn_if_bad_tk_version` tells the user so, once per
process. Every way of opening this editor calls the latter with a widget it
already has, and any other program using Tkinter can call either.

<a id="edit_cfg_json_tk.old_tk.FIRST_DARWIN_OF_MACOS_27"></a>

#### FIRST\_DARWIN\_OF\_MACOS\_27

Darwin kernel release of macOS 27, the first system needing a newer Tk.

<a id="edit_cfg_json_tk.old_tk.MIN_TK_ON_MACOS_27"></a>

#### MIN\_TK\_ON\_MACOS\_27

Oldest Tk patch level that works reliably on macOS 27 and later.

<a id="edit_cfg_json_tk.old_tk.OLD_TK_TITLE"></a>

#### OLD\_TK\_TITLE

Title of the pop-up that warns about a Tk too old for the system.

<a id="edit_cfg_json_tk.old_tk._REPORTED"></a>

#### \_REPORTED

Set once the user has been warned, since once per process is enough.

<a id="edit_cfg_json_tk.old_tk.bad_tk_version_for_os"></a>

#### bad\_tk\_version\_for\_os

```python
def bad_tk_version_for_os(widget: Optional[tkinter.Misc] = None) -> bool
```

Return whether the Tk in use is too old for the operating system.

Only macOS 27 and later needs a minimum Tk version, 9.0.5. On any other
system this returns False without loading Tk.

The exact Tk version is only known once Tk is loaded, so give any widget
when the program already has one. Without a widget a child process builds
a Tk to read the version, so that no Tk is built and destroyed in this
process; the answer of the child is remembered. When no display can be
opened, Tk shows no window that could hang, and False is returned.

**Arguments**:

- `widget` - Any widget of the Tk to check, or None.
  

**Returns**:

  Whether the Tk in use is too old for the operating system.

<a id="edit_cfg_json_tk.old_tk.warn_if_bad_tk_version"></a>

#### warn\_if\_bad\_tk\_version

```python
def warn_if_bad_tk_version(widget: Optional[tkinter.Misc] = None,
                           *,
                           pop_up: bool = True) -> bool
```

Warn the user, once per process, when Tk is too old for the system.

The warning goes to stderr first, since a Tk that may hang cannot be
trusted to show it, and then, when pop_up is True, to a warning pop-up
over widget. Without a widget the pop-up is shown by a child process, for
the same reason as in `bad_tk_version_for_os`. Later calls only return the
answer. A test suite passes pop_up=False so the warning cannot block it.

**Arguments**:

- `widget` - Any widget of the Tk to check, also the parent of the pop-up,
  or None; see `bad_tk_version_for_os`.
- `pop_up` - Whether to show the warning in a pop-up after stderr.
  

**Returns**:

  Whether the Tk in use is too old for the operating system.

<a id="edit_cfg_json_tk.old_tk._old_tk_level"></a>

#### \_old\_tk\_level

```python
def _old_tk_level(widget: Optional[tkinter.Misc]) -> Optional[str]
```

Return the Tk patch level if too old for the system, else None.

<a id="edit_cfg_json_tk.old_tk._is_macos_27_or_later"></a>

#### \_is\_macos\_27\_or\_later

```python
def _is_macos_27_or_later() -> bool
```

Return whether this is macOS 27 or later.

The Darwin kernel version is used rather than `platform.mac_ver()`, since
macOS tells a program built with an older SDK an older compatibility
version of itself, but never fakes the kernel version.

<a id="edit_cfg_json_tk.old_tk._tk_patch_level"></a>

#### \_tk\_patch\_level

```python
def _tk_patch_level(widget: Optional[tkinter.Misc]) -> Optional[str]
```

Return the Tk patch level of widget, or None for no display.

<a id="edit_cfg_json_tk.old_tk._numbers"></a>

#### \_numbers

```python
def _numbers(version: str) -> tuple[int, ...]
```

Return the numbers of a version, so that '9.0b3' gives (9, 0, 3).

A beta release of 9.0 thus compares as older than 9.0.5, as it is, and a
version with no numbers at all as older than any other.

<a id="edit_cfg_json_tk.old_tk._old_tk_message"></a>

#### \_old\_tk\_message

```python
def _old_tk_message(level: str) -> str
```

Return the warning to the user about Tk of that patch level.

<a id="edit_cfg_json_tk.old_tk._report_old_tk"></a>

#### \_report\_old\_tk

```python
def _report_old_tk(message: str, widget: Optional[tkinter.Misc],
                   pop_up: bool) -> None
```

Write message to stderr, and then show it in a pop-up if asked.

<a id="edit_cfg_json_tk.tk_version"></a>

# edit\_cfg\_json\_tk.tk\_version

What `edit-cfg-json-tk` answers `--version` with.

The report of this package is the report of the core with this distribution in
front of it, because that is the package whoever runs this program installed
and the one an upgrade instruction has to name. Everything below it is
inherited rather than written again, and there is nothing to add: Tkinter comes
with Python, so this package depends on nothing the core does not.

<a id="edit_cfg_json_tk.tk_version.MAIN_PACKAGE"></a>

#### MAIN\_PACKAGE

Distribution that this program is installed from.

<a id="edit_cfg_json_tk.tk_version.TkVersionReporter"></a>

## TkVersionReporter Objects

```python
class TkVersionReporter(EcajVersionReporter)
```

Report what this package and everything below it are.

<a id="edit_cfg_json_tk.tk_version.TkVersionReporter.package_names"></a>

#### package\_names

```python
def package_names() -> list[str]
```

Return the distributions whose versions are reported.

**Returns**:

  This distribution first, and then the ones the core lists.

<a id="edit_cfg_json_tk.tk_version.TkVersionReporter.get_main_package_name"></a>

#### get\_main\_package\_name

```python
@classmethod
def get_main_package_name(cls) -> str
```

Return the distribution that the upgrade instructions name.

**Returns**:

  What to install to upgrade the program that is running.

<a id="edit_cfg_json_tk.tk_ui"></a>

# edit\_cfg\_json\_tk.tk\_ui

What this package registers about itself, so that it can be chosen.

A program that opens the editor its machine can run finds this through the
`edit_cfg_json.ui` entry point group, and it is the whole of what this package
says about itself: what `--ui` calls it, how good an editor it is where a
machine can run more than one, whether it can run at all here, and how one of
its backends is made.

**Tkinter being importable is not the question**, and that is what this module
is really about: Tkinter comes with Python on the machines this library
supports, while the window it opens needs a display that a plain remote shell,
a build job and a machine with no graphical session all lack. So the question
is asked of Tk itself rather than of the import, by building a Tk and throwing
it away.

**It is asked in a process of its own**, which is the one decision here worth
writing down. A Tk that this process built and destroyed would be the first of
two in the process that goes on to open the editor, and a failed one leaves
Tcl state behind that has crashed the next Tk in this repository's own tests.
`edit_cfg_json_tk.tk_child` asks a child process instead, which takes
everything it made with it, and remembers the answer.

<a id="edit_cfg_json_tk.tk_ui.TK_PRIORITY"></a>

#### TK\_PRIORITY

How good an editor this is where the machine can run more than one.

It is the highest of the user interfaces this repository ships, because a
window is what a user of a machine with a display expects to be given: it
resizes, it scrolls with the pointer, and it is reached by whoever started the
program from somewhere that is not a terminal at all.

<a id="edit_cfg_json_tk.tk_ui.HOME_SETTINGS"></a>

#### HOME\_SETTINGS

File of the home folder that this user interface reads its settings from.

It is looked for before the file that every program of this library reads, so
that a user whose window and terminal editors want different answers writes
this one and a user who wants one answer writes only the shared file. It
belongs to the user interface and not to the program, so a session in this
editor reads it whichever program opened that session.

<a id="edit_cfg_json_tk.tk_ui.tk_can_run"></a>

#### tk\_can\_run

```python
def tk_can_run() -> bool
```

Return whether a Tk window can be opened on this machine.

The answer is worked out once, by `tk_child.child_tk_level`, and
remembered afterwards. Asking is starting a Python, so a program that asks
every installed user interface what it can do would otherwise pay for it
more than once.

**Returns**:

  Whether the child process built a Tk and destroyed it again.

<a id="edit_cfg_json_tk.tk_ui.TK_UI"></a>

#### TK\_UI

What this package registers in the `edit_cfg_json.ui` entry point group.

<a id="edit_cfg_json_tk.tk_editor"></a>

# edit\_cfg\_json\_tk.tk\_editor

Tkinter view of an edit model, with one editable field per member.

Everything this backend takes from the core is reached through `core`, which is
`edit_cfg_json` itself. A backend may use the public API of the core and
nothing else, and naming it at every call site is what makes that visible; it
also keeps the two backends from each holding the same block of twenty
imported names, which is a duplication with nothing to factor out, since
neither backend may import the other.

<a id="edit_cfg_json_tk.tk_editor.VALIDATE_TEXT"></a>

#### VALIDATE\_TEXT

Text of the button that runs the validation of the application.

<a id="edit_cfg_json_tk.tk_editor.SAVE_TEXT"></a>

#### SAVE\_TEXT

Text of the button that writes the output file.

<a id="edit_cfg_json_tk.tk_editor.SAVE_AS_TEXT"></a>

#### SAVE\_AS\_TEXT

Text of the button that chooses an output file and then writes it.

<a id="edit_cfg_json_tk.tk_editor.EXPLAIN_TEXT"></a>

#### EXPLAIN\_TEXT

Text of the tick-box that shows or hides the explanatory text.

A tick-box and not a button, because the action is a toggle and a button
called Explain that hides the explanations reads as the wrong thing entirely.
The tick says which of the two states the editor is in, so one text is true in
both. The Textual backend has no button row to put one in and renames its own
action instead.

<a id="edit_cfg_json_tk.tk_editor.CHOOSE_TEXT"></a>

#### CHOOSE\_TEXT

Text of the tick-box that switches between typing and choosing.

A tick-box for the reason the one beside it is one: the action is a toggle,
and one text is true in both of its states. The Textual backend has no button
row to put one in and renames its own action instead.

<a id="edit_cfg_json_tk.tk_editor.FOLD_ALL_TEXT"></a>

#### FOLD\_ALL\_TEXT

Text of the button while at least one list or dict is open.

A button and not a tick-box, unlike the explanations beside it, because its
two states are not the two states of one thing: a configuration can be partly
folded, and what the button says is what the next press will do to all of it.
That is the same answer the Textual backend gives, which renames its action.

<a id="edit_cfg_json_tk.tk_editor.OPEN_ALL_TEXT"></a>

#### OPEN\_ALL\_TEXT

Text of the same button once every list and dict is folded.

<a id="edit_cfg_json_tk.tk_editor.FOLD_SHUT_TEXT"></a>

#### FOLD\_SHUT\_TEXT

Text of the control of a container that is folded away.

<a id="edit_cfg_json_tk.tk_editor.FOLD_OPEN_TEXT"></a>

#### FOLD\_OPEN\_TEXT

Text of the control of a container that is open.

The two are what a tree has always used for this, and they are one character
wide in every font, which the arrows that a modern tree draws are not.

<a id="edit_cfg_json_tk.tk_editor.CLOSE_TEXT"></a>

#### CLOSE\_TEXT

Text of the button that ends the editor.

Closing writes nothing of its own. It is the "cancel" of the design, and it
is called Close because saving leaves the editor open: a button called Cancel
beside values that have already been written would read as an offer to undo
the writing, which it is not.

Because it writes nothing, it is asked about while there is something in the
buffer that has not reached the file. That question is `tk_ask.may_close`, and
what it asks is the core's.

<a id="edit_cfg_json_tk.tk_editor.StateWidgets"></a>

## StateWidgets Objects

```python
class StateWidgets(NamedTuple)
```

The widgets that say what is true of the whole model.

They are one object rather than one attribute each, so that the class
below has a handful of things to hold rather than a dozen.

<a id="edit_cfg_json_tk.tk_editor.StateWidgets.title"></a>

#### title

The label that names the configuration and marks unsaved changes.

<a id="edit_cfg_json_tk.tk_editor.StateWidgets.docstring"></a>

#### docstring

The label that says what the configuration class says about itself.

It is None for a class with no docstring of its own, because there is then
nothing that could ever appear in it.

<a id="edit_cfg_json_tk.tk_editor.StateWidgets.verdict"></a>

#### verdict

The label that says what the application makes of these values.

<a id="edit_cfg_json_tk.tk_editor.StateWidgets.saving"></a>

#### saving

The label that says what saving did, or where it would write.

<a id="edit_cfg_json_tk.tk_editor.StateWidgets.explained"></a>

#### explained

Whether the tick-box of the explanations is ticked.

The variable is what a `Checkbutton` shows its state through, and it has
to be kept for as long as the tick-box lives: a `tkinter.Variable` unsets
its Tcl variable when it is collected.

<a id="edit_cfg_json_tk.tk_editor.StateWidgets.chosen"></a>

#### chosen

Whether the tick-box of the pull-downs is ticked.

It is kept for as long as that tick-box lives, for the reason the variable
above it is: a `tkinter.Variable` unsets its Tcl variable when it is
collected.

<a id="edit_cfg_json_tk.tk_editor.StateWidgets.folding"></a>

#### folding

The button that folds every container away, or opens every one.

It is None for a configuration with no list and no dict in it, because a
button that could never do anything would be offering something that is
not there.

<a id="edit_cfg_json_tk.tk_editor.StateWidgets.finding"></a>

#### finding

The search: its field, its four controls and its line.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets"></a>

## EditorWidgets Objects

```python
class EditorWidgets()
```

The widgets that show one edit model below one parent widget.

This is a class rather than a function because the fields have to be
kept: a `tkinter.StringVar` unsets its Tcl variable when it is collected,
and the field it belongs to would then lose both its text and the
callback that writes it into the model. Keeping them together also gives
an application that mounts these widgets in a window of its own a single
object to hold on to.

The widgets of the nodes are kept in the order the model reports its rows
in, which is the order they were created in. A validation pass can change
how many rows there are, because a validator that normalizes a list
changes how many values it holds, so the paths that were built are kept
and the widgets are made again when they no longer match. Every other
refresh leaves them alone, which is what keeps the focus in the field the
user is typing into.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tkinter.Misc,
             model: core.EditModel,
             *,
             on_close: Optional[Callable[[], None]] = None) -> None
```

Create the labels, one row per member, the verdict and the buttons.

The parent is a widget and not a window, so that the same rows can
later be mounted inside a window that an application owns itself.

**Arguments**:

- `parent` - Widget that becomes the parent of the created widgets.
- `model` - Model to show and to edit.
- `on_close` - What closing the editor does, or None to destroy the
  window these widgets are in. None is for a caller that owns
  that window, which is what `TkEditor` does. A caller that
  mounts these widgets in a window of an application says what
  closing does, because the editor must never destroy a window
  it did not create.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._focus_first_value"></a>

#### \_focus\_first\_value

```python
def _focus_first_value() -> None
```

Give the first value of the configuration the keyboard focus.

An editor that opened with the focus nowhere inside it is one where
typing does nothing at all until the user has clicked or tabbed into
a field, and where the keys of the editor are the only thing the
keyboard reaches. The Textual backend focuses the first widget of its
panel already, so this is the same editor in both toolkits.

Which widget it is, is the one a search reaches for that node: the way
of editing it that is on the window, since a widget that is out of the
layout is one the user cannot see.

A configuration whose every row is a container has no value to type
into, and the focus is then left where the application had it.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets.release_keys"></a>

#### release\_keys

```python
def release_keys() -> None
```

Give up the keys and the wheel that these widgets had.

A bind tag outlives the widgets that carried it, so an editor that is
taken off a window it shares would otherwise leave its callbacks —
and the model they hold — behind for as long as the application runs.
A backend that owns its window never needs this, because the window
and its interpreter go together.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets.close_editor"></a>

#### close\_editor

```python
def close_editor() -> None
```

End the session, asking first where there is something to lose.

This is what every way out of the editor does: the button, the key of
the quit action, and the close button of a window that this backend
owns. A way out that dropped the changes without a word would be the
one thing an editor must not do, and having one method for all of
them is what keeps any of them from becoming that.

What closing itself does is what the caller said it does, which is
destroying the window for a caller that owns one.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets.least_size"></a>

#### least\_size

```python
@property
def least_size() -> tuple[int, int]
```

Return the size below which something of the editor is hidden.

**Nothing here scrolls sideways**, so the width is the width the whole
editor asks for. A member row is one line holding a name, a value and
what is said about that value, and a line like that cannot wrap; the
controls below are laid out on one line each as well, so the Close
button is the first thing a narrower window takes off the edge. The
width the body is laid out for is `BODY_WIDTH`, which is said rather
than measured for the reason that constant gives.

**The height is the part that does not scroll and nothing more**,
because everything above it is reached by scrolling: a short window is
a window showing fewer values at a time, which is what the scrolling
is there for.

Tk works out what a widget asks for while it is idle, so this asks it
to do that first: the answer is wanted before the window is shown,
which is before anything has been idle.

It is an answer and not an instruction, because the editor never
touches a window it did not create. The backend that owns its window
asks this and sets the minimum on it, and an application that mounts
these widgets in a window of its own decides for itself what that
window allows.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets.label_text"></a>

#### label\_text

```python
@property
def label_text() -> str
```

Return the text that the label of the whole model shows.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets.verdict_text_shown"></a>

#### verdict\_text\_shown

```python
@property
def verdict_text_shown() -> str
```

Return the text that the validation part of the editor shows.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets.save_text_shown"></a>

#### save\_text\_shown

```python
@property
def save_text_shown() -> str
```

Return the text that the saving part of the editor shows.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets.wrong_shown"></a>

#### wrong\_shown

```python
@property
def wrong_shown() -> list[str]
```

Return what the editor says about each member, in row order.

A member that nothing is known to be wrong with says nothing, so most
of these are empty most of the time.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets.element_texts"></a>

#### element\_texts

```python
@property
def element_texts() -> list[list[str]]
```

Return what the controls of each node say, in row order.

Most of them are empty, because most nodes offer nothing about how
many things they hold: a value is not something that holds elements,
and the members of a configuration object are the ones its class
declares.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets.docstring_shown"></a>

#### docstring\_shown

```python
@property
def docstring_shown() -> str
```

Return the text that the label of the configuration class shows.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_docstring"></a>

#### \_add\_docstring

```python
def _add_docstring(parent: tkinter.Misc) -> Optional[tkinter.Label]
```

Show what the configuration class says about itself, if anything.

The widget is created only when that class has a docstring of its
own. What the explain action changes is how much of a docstring is
shown and not whether there is one, so a class without one would
leave an empty widget taking a line of the window for good.

**Arguments**:

- `parent` - Widget that becomes the parent of the created widget.
  

**Returns**:

  The widget that shows the docstring, or None when the
  configuration class has none.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_load_message"></a>

#### \_add\_load\_message

```python
def _add_load_message(parent: tkinter.Misc) -> None
```

Show what reading the input file did, when it did anything.

The widget is created only when there is something to say. The file
was read before the model was built, so the message cannot arrive
later, and an empty widget would take a line of the window for a
message that will never come.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_verdict"></a>

#### \_add\_verdict

```python
def _add_verdict(parent: tkinter.Misc) -> tkinter.Label
```

Create the label that says what the application makes of these.

It is packed below the scrolling part rather than at the end of it, so
that it cannot scroll away: a user who has just asked what the
application makes of these values is looking at it.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_saving"></a>

#### \_add\_saving

```python
def _add_saving(parent: tkinter.Misc) -> tkinter.Label
```

Create the label that says what saving did, or where it would.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_buttons"></a>

#### \_add\_buttons

```python
def _add_buttons(parent: tkinter.Misc, explained: tkinter.BooleanVar,
                 chosen: tkinter.BooleanVar) -> Optional[tkinter.Button]
```

Create the buttons, the tick-boxes and the one that ends the run.

They share one row, because seven of them stacked above each other
would push the values of a real configuration off the window.

The explanations and the pull-downs each get a tick-box rather than a
button, because both actions are toggles: a button saying Explain
beside explanations that are already there would be offering something
that has been done. The folding gets a button that is renamed instead,
because a partly folded configuration is neither of the two states a
tick could show.

**Arguments**:

- `parent` - Widget that becomes the parent of the button row.
- `explained` - Whether the tick-box of the explanations is ticked.
- `chosen` - Whether the tick-box of the pull-downs is ticked.
  

**Returns**:

  The button that folds everything, or None for a configuration
  that has nothing to fold.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_fold_all"></a>

#### \_add\_fold\_all

```python
def _add_fold_all(parent: tkinter.Misc) -> Optional[tkinter.Button]
```

Create the button that folds or opens every container, if any.

**Arguments**:

- `parent` - Widget that becomes the parent of the created button.
  

**Returns**:

  That button, or None for a configuration with no list and no
  dict in it, which has nothing for the action to do.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._searched"></a>

#### \_searched

```python
def _searched(opened: bool) -> None
```

Show what a search reached, once the model has been asked.

What was found is brought into view here as well as when the user goes
to it, because a search that is being typed is a search whose answer
moves: an answer off the window would be one the user cannot see. The
cursor is left where it is, which is in the field being typed into.

**Arguments**:

- `opened` - Whether the search opened a container to reach what it
  found, which is the one thing that changes which rows are
  shown and therefore the only reason to lay them out again.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._reach_found"></a>

#### \_reach\_found

```python
def _reach_found() -> None
```

Go into what the search reached, which is what a press asks for.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._show_found"></a>

#### \_show\_found

```python
def _show_found(take_focus: bool) -> None
```

Bring what the search reached into view, and maybe type in it.

A node that is not edited in a field is only brought into view, since
there is nothing there to type into: a list, a dict and a nested
configuration object are each edited through the rows below them.

What is given the focus is whichever of the two ways of editing that
node is on the window, because a widget that is out of the layout is
one the user cannot see.

**Arguments**:

- `take_focus` - Whether the field of that node is given the keyboard
  focus, which typing in the search field does not ask for.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._bind_keys"></a>

#### \_bind\_keys

```python
def _bind_keys() -> None
```

Bind the key combinations that the application chose.

They are bound in the scope of this editor and not on the window,
which is what makes the same keys right for an editor that owns a
window and for one mounted in a window an application owns: the
scope is the widget these were built below and everything inside it,
so a backend which owns its window is given the window and gets the
keys of all of it. Nothing is bound for the cancel action: the only
question this backend asks is the toolkit's own file dialog, which
answers that key itself. Nothing is bound for the folding either
where there is nothing to fold, for the same reason as the button.

The keys are read once, here, which is the whole of what a later
answer from a settings callable cannot change.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._create_rows"></a>

#### \_create\_rows

```python
def _create_rows() -> None
```

Create the widgets of every node, replacing the ones there are.

Nothing is put into the layout here, because which of the rows are
shown is what `_show_rows` decides, and because the widgets that do
not scroll have to be packed before these whatever order they are
created in.

The model is asked to settle the values first, because a pull-down
holds one of the values its member takes and is made holding it. That
is a question and never an answer here: while the values are typed it
does nothing, and while they are chosen every such member already
holds one of its own values, so it has nothing to do either.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._build_rows"></a>

#### \_build\_rows

```python
def _build_rows() -> None
```

Make the widgets of every node again and put them on the window.

Two things change how many rows the model has. A validation pass does,
because a validator that normalizes a list changes how many values it
holds, and there the widgets are made again only when the paths no
longer match: every other refresh leaves them alone, which is what
keeps the focus where the user put it. Adding, removing or moving an
element does, and there they are always made again, because which
controls a row offers changes with them.

The keys and the wheel are made to reach the new widgets, because a
widget carries the bind tags it was born with and these were born
after the scope was made.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_row"></a>

#### \_add\_row

```python
def _add_row(parent: tkinter.Misc, row: core.MemberRow, name_width: int,
             type_width: int) -> RowWidgets
```

Create the widgets of one node, and its description below them.

The node gets a frame of its own, holding the line that is edited
and the texts under it, so that hiding one of those and showing it
again cannot move it away from the node it belongs to. That frame is
also what folding takes out of the layout, which is why it is not
packed here but by `_show_rows`.

Its name is `name_width` pixels wide, and its type stands between its
name and its value, which reads as Python's `name: type = value`, in a
pull-down `type_width` pixels wide.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._rows_changed"></a>

#### \_rows\_changed

```python
def _rows_changed() -> None
```

Show the rows that the model has after an element or a type changed.

The widgets are always made again, and not only where the paths
differ as a validation pass leaves them: which controls a row offers
changes with the elements, and which widgets a row has changes with
its type, so a row that is still at the same path is not necessarily
still the same row.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._type_setter"></a>

#### \_type\_setter

```python
def _type_setter(path: ConfigPath) -> Callable[[str], None]
```

Return what choosing a type in the pull-down of one node does.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_subtree"></a>

#### \_add\_subtree

```python
@staticmethod
def _add_subtree(parent: tkinter.Misc,
                 row: core.MemberRow) -> Optional[tkinter.Label]
```

Create the widget that says what one object is on its own.

A node that is no configuration object gets no widget, by the same
rule as the description below the row: a widget that could never hold
anything is a piece of the window spent on nothing.

It does not wrap, exactly as the mark beside it does not: it belongs
on the line of its node, and a narrow window squeezes the values
rather than this.

**Arguments**:

- `parent` - Line of the node that is being shown.
- `row` - Node to create the widget for.
  

**Returns**:

  The widget that says what that object is on its own, or None for
  a node that is not one.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_fold"></a>

#### \_add\_fold

```python
def _add_fold(parent: tkinter.Misc,
              row: core.MemberRow) -> Optional[tkinter.Button]
```

Create the control that folds one container, if it is one.

A node that holds nothing gets an empty space of the same width instead
of no widget at all, so that the names of a container and of a value
beside it begin in the same column. A configuration with nothing to
fold anywhere gets no column at all, because a column that could
never hold anything is width taken from the values for nothing.

**Arguments**:

- `parent` - Line of the node that is being shown.
- `row` - Node to create the control for.
  

**Returns**:

  The control that folds that container, or None for a node that
  is not one.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._folder"></a>

#### \_folder

```python
def _folder(path: ConfigPath) -> Callable[[], None]
```

Return the command that folds one container or opens it again.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._fold_all"></a>

#### \_fold\_all

```python
def _fold_all() -> None
```

Fold every container away, or open every one of them.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._show_rows"></a>

#### \_show\_rows

```python
def _show_rows() -> None
```

Put every node that is shown into the layout, in its order.

Every one of them is taken out first and put back afterwards, because
Tk packs a widget after the ones that are already there: a node that
came back would otherwise land below the ones below it. Nothing here
is created or destroyed, so a field the user was typing into keeps
what is in it while its container is folded and opened again.

What is said below the nodes is shown again as well, because folding a
nested configuration object changes it: an object that is showing less
of itself says less about itself.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._show_subtrees"></a>

#### \_show\_subtrees

```python
def _show_subtrees() -> None
```

Say what each nested object is on its own, as the model says now.

It is shown after folding as well as after a validation pass, because
folding a nested object is one of the moments the model asks that
object about itself.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._indent"></a>

#### \_indent

```python
@staticmethod
def _indent(row: core.MemberRow) -> int
```

Return how far from the left edge one node begins, in pixels.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._show_fold_all"></a>

#### \_show\_fold\_all

```python
def _show_fold_all() -> None
```

Say what the next press of the fold button will do.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._show_row_texts"></a>

#### \_show\_row\_texts

```python
def _show_row_texts(row: core.MemberRow, widgets: RowWidgets) -> None
```

Show what the model says belongs below one node.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_description"></a>

#### \_add\_description

```python
@staticmethod
def _add_description(parent: tkinter.Misc,
                     row: core.MemberRow) -> Optional[tkinter.Label]
```

Create the widget that says what one node is for, if anything.

A node that nothing is said about gets no widget, because there is
nothing that could ever appear in it. Whether anything can be is asked
of the core, because the description the row carries is not the whole
of what is said below a nested configuration object.

**Arguments**:

- `parent` - Frame of the node that is being described.
- `row` - Node to describe.
  

**Returns**:

  The widget that shows the description, or None when nothing is
  said about this node.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._add_value"></a>

#### \_add\_value

```python
def _add_value(parent: tkinter.Misc,
               row: core.MemberRow) -> Optional[ValueWidgets]
```

Create the ways of editing one value and wire them to the model.

A node that the model cannot edit gets a widget that only shows text,
because there is nothing the user could do to it: a list, a dict and a
nested configuration object are each edited through the rows below
them, and a declared member that holds no object holds no text either.

**Arguments**:

- `parent` - Line of the node that is being shown.
- `row` - Node to create the widgets for.
  

**Returns**:

  The ways of editing that value, or None for a node with none.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._validate"></a>

#### \_validate

```python
def _validate() -> None
```

Validate the buffer and show what the application would say.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._save"></a>

#### \_save

```python
def _save() -> None
```

Write the output file, and say what came of trying.

Saving validates, so it can rewrite a value exactly as validating
can, and the fields are refreshed for the same reason.

A session that has no file to write yet is asked where to write,
which is what every editor does and what the design asks a backend
for. There is no way round to loop back here, because the question
is what gives the session a file.

A destination that holds a file this session did not write is asked
about as well, because that file is about to stop existing. Nothing is
shown when the user says no: they have just been asked and answered,
and a line saying that nothing was written would be telling them what
they decided.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._save_as"></a>

#### \_save\_as

```python
def _save_as() -> None
```

Ask which file to write, and write it when one was named.

The name that comes back is handed to the model, which is what
completes it and what refuses it, so that a user of this backend and
a user of the other one are told the same thing about one name.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._explain"></a>

#### \_explain

```python
def _explain() -> None
```

Show or hide what the application says about these values.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._show_explanations"></a>

#### \_show\_explanations

```python
def _show_explanations() -> None
```

Show as much of the explanatory text as the model says to show.

The tick-box is set from the model rather than left to Tk, because Tk
only flips it when it is the tick-box that was pressed. The key of the
explain action reaches this method without touching it, and a tick
that disagreed with the window would be worse than no tick at all.

It is not part of `_show_state`, which runs on every key the user
types: nothing the user types into a field can change what this
configuration is for or what one of its members means.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._choose"></a>

#### \_choose

```python
def _choose() -> None
```

Switch between typing the values and choosing them.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._show_choices"></a>

#### \_show\_choices

```python
def _show_choices() -> None
```

Show each value the way the model says it is edited now.

A pull-down shows one of the values its member takes, so switching to
one is also when a member whose text means none of them is given one.
That is the model's, and so are the words that say what it replaced;
this puts the dialog, and puts it last, so that what it is about is
already on the window behind it.

The tick-box is set from the model rather than left to Tk, for the
reason the one beside it is: Tk only flips it when it is the tick-box
that was pressed, and the key of this action reaches this method
without touching it.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._show_values"></a>

#### \_show\_values

```python
def _show_values() -> None
```

Put the way of editing each value that the model asks for now.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._show_member_texts"></a>

#### \_show\_member\_texts

```python
def _show_member_texts() -> None
```

Show what belongs below every node, as the model says it now.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._refresh"></a>

#### \_refresh

```python
def _refresh() -> None
```

Write the buffer back into the fields and show the new state.

A pass over the buffer is not read only: a member validator returns
the value that is stored back into the member, so a value can end up
different from the one the user typed. Writing the text the model
already holds into a field is not an edit, so this refresh does not
undo the marks that the pass has just set.

A pass can also leave the model with other rows than it had, or leave
one row a different thing from what it was: a validator that
normalizes a list does the first and one that answers `None` for a
member allowed to hold nothing does the second. `rows_shape` is what
says so, and the widgets are then made again rather than written into.

<a id="edit_cfg_json_tk.tk_editor.EditorWidgets._show_state"></a>

#### \_show\_state

```python
def _show_state() -> None
```

Show the label, the verdict, the saving and every member.

The verdict and the saving change colour as well as text, because what
they say is either what the application accepted, what it refused, or
what has not been asked of it yet, and a user who has to read three
lines to tell those apart is reading too much.

What is wrong with a member is shown here too, and not with the
explanations: a description says what a member is for and stays until
the user asks for it to go, while a refusal is answered afresh by
every pass and by every field that is left.

<a id="edit_cfg_json_tk.tk_rows"></a>

# edit\_cfg\_json\_tk.tk\_rows

The widgets that one node of the configuration owns, and the texts below it.

A node is one line — its name, the way of editing its value, the marks of what
has happened to it — and under that line the two texts that can appear about
it: what the member is for and what is wrong with it. Which of the two is
showing is a rule of its own, because Tk packs a widget after the ones that
are already there, and it belongs beside the widgets it is about.

It is a module of its own because `tk_editor` is the module of this backend
that is nearest to being too long to read, and because what a row of the
editor is made of is worth reading without the whole editor around it.

<a id="edit_cfg_json_tk.tk_rows.RowWidgets"></a>

## RowWidgets Objects

```python
class RowWidgets(NamedTuple)
```

The widgets that one node of the configuration owns.

<a id="edit_cfg_json_tk.tk_rows.RowWidgets.frame"></a>

#### frame

The widget that holds the whole node, which is what folding hides.

It is packed and unpacked rather than created and destroyed, so that a
field the user is typing into survives its container being folded and
opened again.

<a id="edit_cfg_json_tk.tk_rows.RowWidgets.fold"></a>

#### fold

The control that folds this container, None for a node with none.

<a id="edit_cfg_json_tk.tk_rows.RowWidgets.types"></a>

#### types

The pull-down that says which type this node holds.

Every node has one, because every node holds a type.

<a id="edit_cfg_json_tk.tk_rows.RowWidgets.field"></a>

#### field

The ways of editing a node, and None for a node with none of them.

<a id="edit_cfg_json_tk.tk_rows.RowWidgets.mark"></a>

#### mark

The widget that says what has happened to this member.

<a id="edit_cfg_json_tk.tk_rows.RowWidgets.subtree"></a>

#### subtree

The widget that says what this object is on its own.

It is None for every node that is not a nested configuration object,
because nothing else is a configuration that can be asked about itself.

<a id="edit_cfg_json_tk.tk_rows.RowWidgets.description"></a>

#### description

The widget that says what this member is for.

It is None for a member that nothing is said about, because there is then
nothing that could ever appear in it.

<a id="edit_cfg_json_tk.tk_rows.RowWidgets.diagnostic"></a>

#### diagnostic

The widget that says what is wrong with this member.

Every member has one, unlike the description above it: any member can be
refused, so there is no member for which this could never say anything.

<a id="edit_cfg_json_tk.tk_rows.RowWidgets.elements"></a>

#### elements

The controls that change how many elements this node holds.

A node is given exactly the ones it offers and nothing at all where it
offers none, because they sit at the end of the line rather than in a
column that every row has to keep clear. Which of them a node offers can
change — the first element of a list cannot move up until something is put
in front of it — and the rows are built again whenever it does.

<a id="edit_cfg_json_tk.tk_rows.names_width"></a>

#### names\_width

```python
def names_width(parent: tkinter.Misc, model: core.EditModel) -> int
```

Return how wide in pixels the name of every row is.

The names are measured in the font they are written in, and the column
is never wider than `NAME_COLUMN_WIDTH` widths of `0` in that font.

**Arguments**:

- `parent` - Widget of the editor, whose interpreter has the font.
- `model` - Model whose rows are being shown.
  

**Returns**:

  The width of the text of the column of the names.

<a id="edit_cfg_json_tk.tk_rows.show_below"></a>

#### show\_below

```python
def show_below(widgets: RowWidgets, description: str, diagnostic: str) -> None
```

Show what belongs below one member, in the order it belongs in.

Both texts are taken out of the layout and put back rather than only the
one that changed, because Tk packs a widget after the ones that are
already there: a description that came back while a diagnostic was
showing would otherwise land below it. Nothing is touched while both
texts are already what they should be, so the ordinary case of typing
into a field does not lay the window out again on every key.

**Arguments**:

- `widgets` - Widgets of the member.
- `description` - What the member is for, empty while that is hidden.
- `diagnostic` - What is wrong with the member, empty when nothing is.

<a id="edit_cfg_json_tk.tk_tooltip"></a>

# edit\_cfg\_json\_tk.tk\_tooltip

The tooltip that Tk does not have, for a control too small to label.

Every control of this editor says what it does in the word on it, with two
exceptions: the four that say where a search looks are ticked and unticked
often enough to be worth a line of their own, and a line of their own is width
that the values would lose, and the one that goes to the next member found
carries the arrow that every editor draws for that. Those five carry a label of
one or two characters and say the rest here.

Tk has no tooltip. There is no widget for one and no option on a widget that
asks for one, so this is what it amounts to: a label with a line round it, put
beside the pointer while the pointer rests on the control and taken away again
when it leaves. It is a module of its own for the same reason as the scrolling
beside it — none of it is about an edit model, and it is what Tk needs in order
to have a tooltip at all.

The label goes *inside the window the control is in*, and not in a borderless
window of its own. A window of its own is what a toolkit with a tooltip does,
and it is what this had first: macOS then gives it rounded corners and a
shadow, and a corner whose radius is about half the height of a line of text
eats the first character and the last. A label inside the window is drawn by Tk
and by nothing else, so it is a rectangle with sharp corners on every platform
and every version of Tk, and it cannot outlive the window it is in. What that
costs is that a tooltip cannot reach outside the window, which is why it is
kept inside it and why its text is wrapped.

<a id="edit_cfg_json_tk.tk_tooltip.TOOLTIP_BACKGROUND"></a>

#### TOOLTIP\_BACKGROUND

Background of a tooltip, which is the pale yellow every toolkit uses.

<a id="edit_cfg_json_tk.tk_tooltip.TOOLTIP_BORDER"></a>

#### TOOLTIP\_BORDER

Colour of the line around a tooltip, as around an edit field.

<a id="edit_cfg_json_tk.tk_tooltip.TOOLTIP_OFFSET"></a>

#### TOOLTIP\_OFFSET

How far from the pointer, in pixels across and down, a tooltip is put.

Down rather than up, and to the right rather than the left, so that the
tooltip does not land under the pointer itself: a label that appeared where
the pointer is would take the leave event that closes it again.

<a id="edit_cfg_json_tk.tk_tooltip.TOOLTIP_PADDING"></a>

#### TOOLTIP\_PADDING

Padding in pixels between the text of a tooltip and its border.

<a id="edit_cfg_json_tk.tk_tooltip.TOOLTIP_WIDTH"></a>

#### TOOLTIP\_WIDTH

How many characters of a tooltip go on one line.

Characters and not pixels, because that is what the standard library measures
in and a width in pixels would have to be measured in whatever font the label
ended up with. Sixty of them is narrow enough that a whole tooltip fits beside
a control anywhere in a window that a configuration is edited in, which is what
a tooltip drawn inside that window has to do.

<a id="edit_cfg_json_tk.tk_tooltip._inside"></a>

#### \_inside

```python
def _inside(place: int, need: int, room: int) -> int
```

Return where the tooltip goes so that the whole of it is in the window.

**Arguments**:

- `place` - Where it would go, which is beside the pointer.
- `need` - How much room it needs, across or down.
- `room` - How much there is.
  

**Returns**:

  Where it goes, which is where it would have gone unless that would put
  an edge of it outside the window, and the near edge where the window is
  smaller than the tooltip.

<a id="edit_cfg_json_tk.tk_tooltip.Tooltip"></a>

## Tooltip Objects

```python
class Tooltip()
```

One text that appears while the pointer rests on one widget.

The label is made when the pointer arrives and destroyed when it leaves,
rather than made once and hidden, because a tooltip is seen for a second or
two in a session and a label that is never shown is a label that is in the
way of everything the window lays out.

<a id="edit_cfg_json_tk.tk_tooltip.Tooltip.__init__"></a>

#### \_\_init\_\_

```python
def __init__(widget: tkinter.Misc, text: str) -> None
```

Say what one widget tells the pointer that rests on it.

**Arguments**:

- `widget` - Widget that the pointer rests on.
- `text` - What that widget says about itself.

<a id="edit_cfg_json_tk.tk_tooltip.Tooltip.text"></a>

#### text

```python
@property
def text() -> str
```

Return what this widget says about itself.

<a id="edit_cfg_json_tk.tk_tooltip.Tooltip._shower"></a>

#### \_shower

```python
def _shower() -> Callable[..., None]
```

Return the callback that the pointer arriving runs.

<a id="edit_cfg_json_tk.tk_tooltip.Tooltip._hider"></a>

#### \_hider

```python
def _hider() -> Callable[..., None]
```

Return the callback that the pointer leaving runs.

<a id="edit_cfg_json_tk.tk_tooltip.Tooltip._show"></a>

#### \_show

```python
def _show(event: Optional['tkinter.Event[tkinter.Misc]']) -> None
```

Put the tooltip beside the pointer, unless one is there already.

**Arguments**:

- `event` - The event that says where the pointer is, or None where the
  callback was run without one.

<a id="edit_cfg_json_tk.tk_tooltip.Tooltip._made"></a>

#### \_made

```python
def _made(window: tkinter.Misc) -> tkinter.Label
```

Return the label of this tooltip, its text laid out in lines.

**Arguments**:

- `window` - Window the control is in, which the label goes in too.
  

**Returns**:

  The label, which is not yet anywhere in that window.

<a id="edit_cfg_json_tk.tk_tooltip.Tooltip._put"></a>

#### \_put

```python
@staticmethod
def _put(label: tkinter.Label, window: tkinter.Misc,
         event: 'tkinter.Event[tkinter.Misc]') -> None
```

Put one tooltip beside the pointer and over everything else.

The place is asked for in the coordinates of the window, and the
pointer says where it is in the coordinates of the screen, so the two
differ by wherever the window is.

**Arguments**:

- `label` - The label of the tooltip.
- `window` - Window the control is in.
- `event` - The event that says where the pointer is.

<a id="edit_cfg_json_tk.tk_tooltip.Tooltip._hide"></a>

#### \_hide

```python
def _hide() -> None
```

Take the tooltip away, if there is one there.

<a id="edit_cfg_json_tk.showing"></a>

# edit\_cfg\_json\_tk.showing

What this editor has to wait for its own window to be on the screen for.

Two things it asks Tk for cannot be asked for while it is being built. The
keyboard focus for its first field is one: Tk drops a request for the focus
while the widget or any of its ancestors is unmapped, and says nothing about
having dropped it. The grab of a modal session is the other: Tk refuses one
for a window that is not viewable, and whether a window that has just been
created counts as viewable is a platform answer rather than a rule.

So both wait for the map, which is what this module is. Nothing here knows
what an edit model is: it is what Tk needs in order to do something once,
when what was built is really on the screen, in the same way as the scrolling
beside it.

<a id="edit_cfg_json_tk.showing.when_shown"></a>

#### when\_shown

```python
def when_shown(widget: tkinter.Misc, action: Callable[[], None]) -> None
```

Run one action the first time a widget reaches the screen.

**The layout is asked for before the action runs**, because the event
says that this widget is mapped and not that what is inside it is: an
editor mounted in a window that is already up is mapped a round of idle
work before its own fields are, and a focus asked for in between is one
that Tk drops.

**The action runs once.** A window that is hidden and shown again is
mapped again, and an editor that took the focus back each time would take
it from wherever the user had put it since.

**Arguments**:

- `widget` - Widget that the editor built, whose arrival on the screen is
  what the action waits for.
- `action` - What to do once it is there.

<a id="edit_cfg_json_tk.tk_find"></a>

# edit\_cfg\_json\_tk.tk\_find

The search of a Tkinter editor: a field, four controls and a line.

A configuration of any interesting size does not fit a window, so the member a
user wants is often one they cannot see. This is what they look for it with,
and it is a part of the window rather than a dialog that is asked and gone: a
search is a text that is changed a character at a time, with the answer moving
under it as it is typed, and four controls beside it that change what it
reaches.

What is being looked for, how it is compared and which node the search has got
to are all state of the model, so nothing here decides any of it. What is here
is the widgets, the words on them and the wiring: this backend's half of a
question the core answers.

Everything this backend takes from the core is reached through `core`, which is
`edit_cfg_json` itself. A backend may use the public API of the core and
nothing else, and naming it at every call site is what makes that visible.

<a id="edit_cfg_json_tk.tk_find.FIND_FIELD_NAME"></a>

#### FIND\_FIELD\_NAME

Tk name of the field that a search is typed into.

It is what tells this one field from the fields that hold the values of the
members: it is no member of the configuration, and an application that reaches
into the widgets of the editor has to be able to say which of them it means.
See `edit_cfg_json_tk.tk_look.MEMBER_FIELD_NAME`.

<a id="edit_cfg_json_tk.tk_find.FIND_LABEL_TEXT"></a>

#### FIND\_LABEL\_TEXT

Text of the label beside the field that a search is typed into.

<a id="edit_cfg_json_tk.tk_find.FIND_NEXT_TEXT"></a>

#### FIND\_NEXT\_TEXT

Label of the button that goes to the next member the search reaches.

A button as well as a key, because a function key is the one thing a keyboard
is most likely not to deliver and because a user who has just typed into the
field is looking at this row.

The arrow that every editor draws for this rather than the two words it stands
for, because the row it shares is the row the field needs the width of. It is
U+25BA and not the U+25B6 that reads the same, because that one is an emoji
code point and a font fallback is then free to answer it with a coloured
picture instead of a character. What it means in words is `FIND_NEXT_TIP`, said
in a tooltip for the same reason the four controls beside it say theirs there.

<a id="edit_cfg_json_tk.tk_find.FIND_NEXT_TIP"></a>

#### FIND\_NEXT\_TIP

What the button that goes to the next member says about itself.

It is a word of this backend and not one of the core, unlike the four
explanations of `edit_cfg_json.FIND_OPTION_HELP`: the terminal editor has the
room to write `next` on its own control, so nothing but this window needs this
sentence.

<a id="edit_cfg_json_tk.tk_find.FIND_TICK_LABELS"></a>

#### FIND\_TICK\_LABELS

The label of each control that says where a search looks.

They are in the order of the members of `edit_cfg_json.FindOptions`, which is
what pairs each control with the answer it shows, and a member added there
without a label here is refused where the controls are created rather than
being silently left out.

Two of them are one or two characters, which is what keeps the whole row one
line: the width of that row is what the field is for. What each of them means
is `edit_cfg_json.FIND_OPTION_HELP`, said in a tooltip, because Tk has nowhere
else to put it and because what a control of the model means is the core's.

<a id="edit_cfg_json_tk.tk_find.FindWidgets"></a>

## FindWidgets Objects

```python
class FindWidgets(NamedTuple)
```

The widgets of one search, once they have been created.

<a id="edit_cfg_json_tk.tk_find.FindWidgets.text"></a>

#### text

The variable that holds what is being looked for.

It has to be kept for as long as the field lives: a `tkinter.Variable`
unsets its Tcl variable when it is collected, and the field would then lose
both its text and the callback that searches with it.

<a id="edit_cfg_json_tk.tk_find.FindWidgets.entry"></a>

#### entry

The field that a search is typed into, which one key focuses.

<a id="edit_cfg_json_tk.tk_find.FindWidgets.ticks"></a>

#### ticks

Whether each control that says where a search looks is ticked.

One per member of `edit_cfg_json.FindOptions`, in that order, and each of
them kept for the same reason as the variable above.

<a id="edit_cfg_json_tk.tk_find.FindWidgets.line"></a>

#### line

The label that says what the search has reached.

<a id="edit_cfg_json_tk.tk_find.FindPanel"></a>

## FindPanel Objects

```python
class FindPanel()
```

The search of one Tk editor, as the widgets and what they do.

It holds the model and asks it, rather than reporting keystrokes to the
editor, because what a search is belongs to the model and this is the one
place in this backend that is about a search at all. What it hands back to
the editor is the two things only the editor can do: lay the rows out again
when a container was opened, and bring what was found into view.

<a id="edit_cfg_json_tk.tk_find.FindPanel.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tkinter.Misc, model: core.EditModel, *,
             searched: Callable[[bool],
                                None], reached: Callable[[], None]) -> None
```

Create the field, the four controls and the line below them.

They go in a frame of their own, holding the row and the line under it,
so that taking the line out of the layout and putting it back cannot
move it away from the row it belongs to. That is the same arrangement
as a member and what is said below it.

**Arguments**:

- `parent` - Widget that becomes the parent of the created widgets.
- `model` - Model that the search is of.
- `searched` - What the editor does once a search has run, told whether
  a container was opened to reach what was found.
- `reached` - What the editor does to go into what was found, which is
  bringing it into view and typing in it.

<a id="edit_cfg_json_tk.tk_find.FindPanel.focus"></a>

#### focus

```python
def focus() -> None
```

Put the cursor in the field that a search is typed into.

What is in the field is left exactly as it is, because a user who has
found one member and wants another comes back to text that is worth
changing rather than text that is worth typing again.

<a id="edit_cfg_json_tk.tk_find.FindPanel.find_next"></a>

#### find\_next

```python
def find_next() -> None
```

Go to the next node the search reaches, and type in it.

<a id="edit_cfg_json_tk.tk_find.FindPanel.show"></a>

#### show

```python
def show() -> None
```

Say what the search has reached, and nothing when nothing is.

The line is taken out of the layout while there is nothing to say,
because a blank line under the search row would otherwise be there in
every session that nobody searched in.

<a id="edit_cfg_json_tk.tk_find.FindPanel._add_entry"></a>

#### \_add\_entry

```python
def _add_entry(parent: tkinter.Misc, text: tkinter.StringVar) -> tkinter.Entry
```

Create the field that a search is typed into.

It is the field of a member all over again, because it is the same
kind of thing: the one place on its row where the user types.

**Arguments**:

- `parent` - Row of the search.
- `text` - Variable that holds what is being looked for.
  

**Returns**:

  The field that a search is typed into.

<a id="edit_cfg_json_tk.tk_find.FindPanel._add_ticks"></a>

#### \_add\_ticks

```python
def _add_ticks(parent: tkinter.Misc,
               options: core.FindOptions) -> tuple[tkinter.BooleanVar, ...]
```

Create the four controls that say where a search looks.

**Arguments**:

- `parent` - Row of the search.
- `options` - How the text being looked for is compared now.
  

**Returns**:

  The variable of each control, in the order of the members of
  `edit_cfg_json.FindOptions`.

<a id="edit_cfg_json_tk.tk_find.FindPanel._add_tick"></a>

#### \_add\_tick

```python
def _add_tick(parent: tkinter.Misc, label: str, tip: str,
              value: bool) -> tkinter.BooleanVar
```

Create one control that says where a search looks.

**Arguments**:

- `parent` - Row of the search.
- `label` - The one or two words on the control.
- `tip` - What it says when the pointer rests on it, which is where the
  whole of what it means is: the label is too short to say.
- `value` - Whether it starts out ticked.
  

**Returns**:

  The variable that holds whether it is ticked.

<a id="edit_cfg_json_tk.tk_find.FindPanel._add_next"></a>

#### \_add\_next

```python
def _add_next(parent: tkinter.Misc) -> None
```

Create the button that goes to the next member the search reaches.

**Arguments**:

- `parent` - Row of the search.

<a id="edit_cfg_json_tk.tk_find.FindPanel._typed"></a>

#### \_typed

```python
def _typed(text: tkinter.StringVar) -> Callable[..., None]
```

Return the callback that writes the field into the model.

Every change of the text is a search, because that is what a field
which stays on the window is for: the answer moves under it as it is
typed, and nothing has to be pressed to ask.

The cursor stays in this field, unlike the one that a press of Find
next leaves: the user is typing here.

<a id="edit_cfg_json_tk.tk_find.FindPanel._entered"></a>

#### \_entered

```python
def _entered(*event: 'tkinter.Event[tkinter.Misc]') -> None
```

Go into the node that the search has already reached.

This is the press that says the user has found what they were looking
for and wants to edit it, which is why it moves the cursor and typing
does not.

<a id="edit_cfg_json_tk.tk_find.FindPanel._toggled"></a>

#### \_toggled

```python
def _toggled() -> None
```

Look again with the places and the comparison as they are now.

<a id="edit_cfg_json_tk.tk_find.FindPanel._options"></a>

#### \_options

```python
def _options() -> core.FindOptions
```

Return what the four controls of the search say now.

<a id="edit_cfg_json_tk.key_names"></a>

# edit\_cfg\_json\_tk.key\_names

Binding one key combination, in the notation that Tk binds by.

The application writes its key combinations once, in the notation that
`edit_cfg_json.ActionSettings` documents, and each backend translates them
into whatever its own toolkit binds by. Tk needs a translation whatever
notation is chosen, because `<Control-Shift-S>` is a form that no other
toolkit shares.

A combination this module does not know leaves that action without that key
rather than without an editor: every action of this backend has a button as
well.

It is text going in and text coming out, and it binds nothing itself: which
part of a window a binding reaches is `tk_scope`, and needs Tk where this
needs nothing at all.

<a id="edit_cfg_json_tk.key_names.MODIFIERS"></a>

#### MODIFIERS

What Tk calls each modifier that a combination can name.

<a id="edit_cfg_json_tk.key_names.KEY_NAMES"></a>

#### KEY\_NAMES

What Tk calls each named key, where the two notations differ.

The keys of this mapping are the names that `ActionSettings` documents, and
the values are the keysyms of Tk. The two of them agree about nothing but
`Tab`, which is in here anyway so that the mapping answers for every name
the notation has rather than for the ones that happen to differ.

<a id="edit_cfg_json_tk.key_names._tk_key"></a>

#### \_tk\_key

```python
def _tk_key(key: str, shifted: bool) -> Optional[str]
```

Return the keysym that Tk knows one key by.

A single character is that character, in upper case when the
combination also names the shift, because Tk reads `<Control-S>` as the
shifted key and `<Control-s>` as the unshifted one.

**Arguments**:

- `key` - The part of a combination that is not a modifier.
- `shifted` - Whether the combination also names the shift.
  

**Returns**:

  The keysym of that key, or None when this module does not know it.

<a id="edit_cfg_json_tk.key_names.tk_sequence"></a>

#### tk\_sequence

```python
def tk_sequence(combination: str) -> Optional[str]
```

Return one key combination as the event sequence that Tk binds by.

**Arguments**:

- `combination` - One key combination, as `ActionSettings` writes them.
  

**Returns**:

  The Tk event sequence of that combination, or None when it names a
  modifier or a key that this module does not know. None is not an
- `error` - the action it belongs to keeps its button and loses only
  this way of reaching it.

<a id="edit_cfg_json_tk.old_tk_pytest"></a>

# edit\_cfg\_json\_tk.old\_tk\_pytest

Pytest support for skipping tests that hang on a too old Tk.

A test known to hang on a Tk too old for the operating system (see
`edit_cfg_json_tk.old_tk`) is marked ``@pytest.mark.hangs_on_old_tk``, and is
then skipped there. A conftest.py gets this support by calling
`register_old_tk` from its `pytest_configure` and `skip_on_old_tk` from its
`pytest_runtest_setup`. A conftest.py that has neither hook of its own imports
the two hooks of this module instead, and lists them in its `__all__`.

This module imports pytest, so only a test suite imports it, and it is not
among the public names re-exported by `edit_cfg_json_tk`.

<a id="edit_cfg_json_tk.old_tk_pytest.OLD_TK_MARKER"></a>

#### OLD\_TK\_MARKER

Name of the marker of a test known to hang on a too old Tk.

<a id="edit_cfg_json_tk.old_tk_pytest.OLD_TK_REASON"></a>

#### OLD\_TK\_REASON

Why a test with that marker was skipped.

<a id="edit_cfg_json_tk.old_tk_pytest.register_old_tk"></a>

#### register\_old\_tk

```python
def register_old_tk(config: pytest.Config) -> None
```

Register the hangs_on_old_tk marker; call from pytest_configure.

**Arguments**:

- `config` - The pytest configuration the marker is registered in.

<a id="edit_cfg_json_tk.old_tk_pytest.skip_on_old_tk"></a>

#### skip\_on\_old\_tk

```python
def skip_on_old_tk(item: pytest.Item) -> None
```

Skip a test marked hangs_on_old_tk when Tk is too old for the OS.

Call it from pytest_runtest_setup. Its first call also gives the
once-per-process warning about a too old Tk, on stderr only, so no editor
opened by a later test blocks the run with a pop-up. That is why the
version is checked before the marker, for every test.

**Arguments**:

- `item` - The test about to be set up.

<a id="edit_cfg_json_tk.old_tk_pytest._old_tk"></a>

#### \_old\_tk

```python
@cache
def _old_tk() -> bool
```

Return whether Tk is too old for the OS, warning on stderr once.

The answer is kept, so that a test which fakes the version or resets the
warning does not change what later tests are skipped for.

<a id="edit_cfg_json_tk.old_tk_pytest.pytest_configure"></a>

#### pytest\_configure

```python
def pytest_configure(config: pytest.Config) -> None
```

Register the hangs_on_old_tk marker, for a conftest to import.

<a id="edit_cfg_json_tk.old_tk_pytest.pytest_runtest_setup"></a>

#### pytest\_runtest\_setup

```python
def pytest_runtest_setup(item: pytest.Item) -> None
```

Skip a marked test on a too old Tk, for a conftest to import.

<a id="edit_cfg_json_tk.tk_types"></a>

# edit\_cfg\_json\_tk.tk\_types

The pull-down that says which type one node holds, and lets it be chosen.

Every row says the type it holds between its name and its value, which reads
as Python's `name: type = value`, and lists every type its declaration allows.
Where the type is the user's to choose, picking one of them is what changes
it; everywhere else the pull-down is disabled. It is a module of its own
because it is a piece of window with a life of its own — a button, a menu, and
what the two of them were last told — and because `tk_editor` is the module of
this backend that is nearest to being too long to read.

<a id="edit_cfg_json_tk.tk_types.type_widths"></a>

#### type\_widths

```python
def type_widths(parent: tkinter.Misc,
                model: core.EditModel) -> tuple[int, ...]
```

Return how wide in pixels the pull-down of the types of each row is.

They are measured in the font the pull-downs write their types in, because
the characters of that font are not all as wide as each other, and a type
is mostly narrow letters and brackets.

**Arguments**:

- `parent` - Widget of the editor, whose interpreter has the font.
- `model` - Model whose rows are being shown.
  

**Returns**:

  The width of the text of the pull-down of each row, in the order of
  `EditModel.rows`.

<a id="edit_cfg_json_tk.tk_types.TypeWidget"></a>

## TypeWidget Objects

```python
class TypeWidget()
```

The pull-down of the types of one node, and what it offers.

This is a class rather than a function because what it offers can change
while the editor is open, and the menu then has to be given its entries
again: a node whose declaration names nothing usable offers the one type
its value has, and a value typed into it can be of another type.

<a id="edit_cfg_json_tk.tk_types.TypeWidget.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tkinter.Misc, row: core.MemberRow, width: int,
             blank: tkinter.PhotoImage, picked: Callable[[str], None]) -> None
```

Create the pull-down of the types of one node.

**Arguments**:

- `parent` - Line of the node that is being shown.
- `row` - Node to create the pull-down for.
- `width` - Width in pixels of the text of this pull-down, which is
  what `type_widths` gives the row, so that the column of the
  types ends in one place and the values begin in one column.
- `blank` - The image from `edit_cfg_json_tk.tk_look.blank_image`.
- `picked` - What choosing a type does, given the whole of that type as
  a Python type hint spells it. A menu entry says the type as the
  column shows it, which is cut where it is long, so each entry
  carries the whole type it stands for.

<a id="edit_cfg_json_tk.tk_types.TypeWidget.show"></a>

#### show

```python
def show(row: core.MemberRow) -> None
```

Show the type the node holds now, among what it may hold now.

**Arguments**:

- `row` - Node whose type is being shown, as the model holds it now.

<a id="edit_cfg_json_tk.tk_look"></a>

# edit\_cfg\_json\_tk.tk\_look

How the Tk backend measures and colours the parts of its window.

The sizes, the colours and the labels of this backend are here rather than in
the module that builds the window, because they are what one has to look at
to know how the editor will look and they are what a later theming decision
will change. Nothing here knows what an edit model is: it is given a text, a
reason for that text to stand out, and a widget to put it in.

What each kind of text is stays in the core, as `edit_cfg_json.Emphasis`, and
what colour a kind is belongs here. Tk has no theme to ask, unlike the Textual
backend, which names colours of its terminal's theme and follows it into a
dark mode.

<a id="edit_cfg_json_tk.tk_look.NAME_COLUMN_WIDTH"></a>

#### NAME\_COLUMN\_WIDTH

Widest the column of the member names is ever given, in widths of `0`.

The column is as wide as the longest name of the editor, measured in
`ROW_FONT`, and never wider than this many widths of the character `0`, which
is what it always was before it was measured. A longer name is cut off.

<a id="edit_cfg_json_tk.tk_look.LEAST_FIELD_WIDTH"></a>

#### LEAST\_FIELD\_WIDTH

Width in characters that a field asks for, and can be squeezed to.

A field takes every bit of the width that the name and the marks of its member
leave over, so this is not how wide a field is: it is how far a field gives way
when the window is too narrow for all three. The marks are what a narrow window
would otherwise cut off, and a mark that is there and cannot be read is worse
than a field with fewer characters in view. The Textual backend gives way in
the same direction and for the same reason.

<a id="edit_cfg_json_tk.tk_look.PADDING"></a>

#### PADDING

Padding in pixels around the widgets of the editor.

<a id="edit_cfg_json_tk.tk_look.DESCRIPTION_INDENT"></a>

#### DESCRIPTION\_INDENT

Indentation in pixels of what is written below one member.

The indentation is what says that the line belongs to the member above it
rather than being a member of its own.

<a id="edit_cfg_json_tk.tk_look.TREE_INDENT"></a>

#### TREE\_INDENT

Indentation in pixels of each step inside a list or a dict.

The whole member is indented and not only its name, so that a name inside a
container is never cut off by the column that the names share. The pull-down
of the types is narrower by as much on every step, so that the column of the
types ends in one place and the values of every row begin in one column.

<a id="edit_cfg_json_tk.tk_look.ROW_FONT"></a>

#### ROW\_FONT

Font of the name and the type of a row, which their widths are measured in.

<a id="edit_cfg_json_tk.tk_look.BLANK_WIDTH"></a>

#### BLANK\_WIDTH

Width and height in pixels of the blank image of a name or a type.

A label or a menu button that shows an image is as wide as it is told in
pixels, where one with only a text is told its width in widths of the
character `0`, which is wider than most characters of a name or a type and
left much of their columns empty. The image is what makes the width one in
pixels, and it is blank and one pixel so that it takes nothing from the text
but that pixel. Such a widget has no padding beside its text: Tk leaves the
padding out of a width it is told but puts it between the image and the text,
which would cut that much off the end of the text.

<a id="edit_cfg_json_tk.tk_look.FOLD_WIDTH"></a>

#### FOLD\_WIDTH

Width in characters of the control that folds one container.

Every row has one, and the rows that hold nothing to fold have an empty space
as wide as it is in pixels, so that the names of a container and of a value
beside it line up; see `fold_space`.

<a id="edit_cfg_json_tk.tk_look.ELEMENT_WIDTH"></a>

#### ELEMENT\_WIDTH

Width in characters of one control that changes how many elements there are.

They sit at the end of the line of the node they belong to, so a row that
offers none of them needs no width held for it and gets none. That is what
makes four of them affordable where the one control that folds a container has
to keep a column clear on every row.

<a id="edit_cfg_json_tk.tk_look.FIND_WIDTH"></a>

#### FIND\_WIDTH

Width in characters that the field of the search asks for.

It is what that field gives way to when the window is too narrow for the row,
in the same way as the field of a member: what shares the row with it is four
controls whose labels are one or two characters and a button, and a control
that cannot be read is worse than a field with fewer characters in view.

<a id="edit_cfg_json_tk.tk_look.LEAST_WRAP_WIDTH"></a>

#### LEAST\_WRAP\_WIDTH

Narrowest line in pixels that a paragraph of the editor is wrapped to.

A window can be made narrower than any text is readable in, and wrapping to
what is left of it would leave one word per line. Below this the text is cut
off by the window instead, which is the lesser of the two.

<a id="edit_cfg_json_tk.tk_look.EMPHASIS_COLOURS"></a>

#### EMPHASIS\_COLOURS

The colour of every reason the core has to show something differently.

One colour per member of `edit_cfg_json.Emphasis`, chosen to be read on the
light window that Tk gives this editor: a grey that is dark enough for a
paragraph of explanation to be comfortable rather than faint, and a blue, an
amber, a green and a red that carry on a light background.

Tk has no theme to ask, unlike the Textual backend, which names colours of its
terminal's theme and follows it into a dark mode. A Tk that has been put into
a dark mode by its platform would want other values here, and that belongs
with the rest of what an application decides rather than in the middle of a
backend; see section 9 of `doc/detailed_design.md`.

<a id="edit_cfg_json_tk.tk_look.FIELD_BACKGROUND"></a>

#### FIELD\_BACKGROUND

Background of a field the user can edit.

The window is white, so a field that kept the white background of its own
accord could not be told from a label: the values were there to be edited and
nothing said so. The tint plus the border below are what say it.

<a id="edit_cfg_json_tk.tk_look.FIELD_FOREGROUND"></a>

#### FIELD\_FOREGROUND

Colour of the text inside a field.

It is stated rather than inherited, because the background above is stated:
a platform that decided the text of a field should be white would otherwise
put white text on a light field.

<a id="edit_cfg_json_tk.tk_look.FIELD_BORDER"></a>

#### FIELD\_BORDER

Colour of the line around a field the user can edit.

<a id="edit_cfg_json_tk.tk_look.MEMBER_CHOICE_NAME"></a>

#### MEMBER\_CHOICE\_NAME

Tk name of the pull-down that offers the values of one member.

It says which kind of widget this is, for the reason the name below it does,
and it is what tells the pull-down of a member from the field of the same
member: the two share one variable and are on the same line, and exactly one
of them is in the layout.

<a id="edit_cfg_json_tk.tk_look.MEMBER_LABEL_NAME"></a>

#### MEMBER\_LABEL\_NAME

Tk name of the label that says the name of one member.

<a id="edit_cfg_json_tk.tk_look.MEMBER_TYPE_NAME"></a>

#### MEMBER\_TYPE\_NAME

Tk name of the pull-down that says which type one member holds.

It is on the line of its member between the name and the value, which is what
tells it from the pull-down of the values: that one is inside the area of the
value, where the two ways of editing the value take turns.

<a id="edit_cfg_json_tk.tk_look.TYPE_COLOUR"></a>

#### TYPE\_COLOUR

Colour of the type of a member, which nothing can be chosen in yet.

Tk greys a widget that is disabled to a colour too faint to read on the light
window this editor has, and a type is worth reading: it is the muted colour of
the explanations instead, which says that it is not something to edit and is
still read comfortably.

<a id="edit_cfg_json_tk.tk_look.MEMBER_FIELD_NAME"></a>

#### MEMBER\_FIELD\_NAME

Tk name of a field that holds the value of one member.

A Tk widget has no identifier of its own beyond its place in the window, so a
name is what says which kind of field this is — the same thing the Textual
backend says with a widget identifier. It is what lets an application, and a
test, tell the fields that are members of the configuration from the one that
is not, which is the field a search is typed into.

A name has to be unique among the children of one widget, and each of these is
the one field of the line of its own member, so one name serves them all.

<a id="edit_cfg_json_tk.tk_look.edit_field"></a>

#### edit\_field

```python
def edit_field(parent: tkinter.Misc,
               text: tkinter.StringVar,
               width: int,
               name: str = MEMBER_FIELD_NAME) -> tkinter.Entry
```

Return a field of the editor, coloured so that it reads as one.

The window is white, so a field that kept the background it is given could
not be told from a label: the values were there to be edited and nothing
said so. The tint, the border and the caret colour are what say that this
one is edited and the labels are not.

It is not packed here, because where a field goes is different for a member
and for the search: one shares its row with the marks of that member and
the other with the controls that say where a search looks.

**Arguments**:

- `parent` - Widget that becomes the parent of the created field.
- `text` - Variable that holds what the field shows. It has to be created
  with the same parent, so that it lives in the same Tcl interpreter.
- `width` - Width in characters that the field asks for, which is how far it
  gives way when its row is too narrow for everything on it.
- `name` - Tk name of the field, which says what kind of field it is. The
  default is a field holding the value of one member.
  

**Returns**:

  A field showing that variable.

<a id="edit_cfg_json_tk.tk_look.choice_field"></a>

#### choice\_field

```python
def choice_field(parent: tkinter.Misc, text: tkinter.StringVar,
                 choices: Sequence[str], width: int) -> tkinter.Menubutton
```

Return the pull-down that offers the values one member takes.

It is given the same variable as the field of that member, which is what
makes the two ways of editing one member one edit: the pull-down writes
the value the user picked into that variable, and the callback which
writes the variable into the model is already there.

It is a menu button with a menu on it, which is what `tkinter.OptionMenu`
is, and it is built here rather than taken from there for one reason: that
class passes only its own options on, so the Tk **name** of the widget
cannot be given to it before Python 3.14 and this library supports 3.12.
The name is what tells the pull-down of a member from its field, so it is
worth the ten lines. What is gained beside it is that the width and the
alignment are said where every other widget of this backend says them.

It is coloured as the field is and left aligned as the field is, because
the two stand in the same column of the same line and one of them is
always the one showing the value. Tk centres the label of a menu button of
its own accord, which would make the values of two members below each
other begin in different columns.

It is not packed here, for the reason the field is not: which of the two
is in the layout is what the editor decides afresh whenever the user
switches between typing and choosing.

**Arguments**:

- `parent` - Widget that becomes the parent of the created pull-down.
- `text` - Variable that holds what the pull-down shows, which is the
  variable of the field of the same member.
- `choices` - The values that member takes, which are what it offers. It
  is never empty: a member with no such values has no pull-down.
- `width` - Width in characters that the pull-down asks for, which is the
  width its field asks for.
  

**Returns**:

  A pull-down of those values, showing that variable.

<a id="edit_cfg_json_tk.tk_look.row_font"></a>

#### row\_font

```python
def row_font(parent: tkinter.Misc) -> tkinter.font.Font
```

Return `ROW_FONT`, in which the names and the types are measured.

**Arguments**:

- `parent` - Widget of the editor, whose interpreter has the font.
  

**Returns**:

  The font, as the interpreter of that widget has it.

<a id="edit_cfg_json_tk.tk_look.blank_image"></a>

#### blank\_image

```python
def blank_image(parent: tkinter.Misc) -> tkinter.PhotoImage
```

Return the blank image that makes a width one in pixels.

**Arguments**:

- `parent` - Widget of the editor, whose interpreter gets the image.
  

**Returns**:

  An image of `BLANK_WIDTH` pixels that shows nothing, which the caller
  keeps alive for as long as a widget showing it is.

<a id="edit_cfg_json_tk.tk_look.name_label"></a>

#### name\_label

```python
def name_label(parent: tkinter.Misc, name: str, width: int,
               blank: tkinter.PhotoImage) -> tkinter.Label
```

Return the label that says the name of one node, not yet packed.

It shows the blank image beside its name for the reason the pull-down of
the types does, and it is left aligned, so that a name longer than the
column is cut off at its end.

**Arguments**:

- `parent` - Line of the node that is being shown.
- `name` - The name of that node.
- `width` - Width in pixels of the column of the names, in `ROW_FONT`.
- `blank` - The image from `blank_image`.
  

**Returns**:

  A label saying that name.

<a id="edit_cfg_json_tk.tk_look.fold_button"></a>

#### fold\_button

```python
def fold_button(parent: tkinter.Misc) -> tkinter.Button
```

Return the control that folds one container, without what it does.

**Arguments**:

- `parent` - Line of the node that is being shown.
  

**Returns**:

  A button `FOLD_WIDTH` characters wide, not yet packed.

<a id="edit_cfg_json_tk.tk_look.fold_space"></a>

#### fold\_space

```python
def fold_space(parent: tkinter.Misc) -> tkinter.Frame
```

Return the empty space that a row with nothing to fold begins with.

It is exactly as wide as the control that folds a container, which a
label of as many characters is not: a platform draws a button wider than
its text by its own frame, and on macOS a button of two characters takes
50 pixels where a label of two takes 24, which moved the name, the type
and the value of such a row to the left of those of a container beside
it. The width is asked of a button made for the purpose and destroyed
again, because Tk says how wide a widget is and not how wide one would be.

**Arguments**:

- `parent` - Line of the node that is being shown.
  

**Returns**:

  An empty frame as wide as the control, not yet packed.

<a id="edit_cfg_json_tk.tk_look.type_field"></a>

#### type\_field

```python
def type_field(parent: tkinter.Misc, shown: str, width: int, active: bool,
               blank: tkinter.PhotoImage) -> tkinter.Menubutton
```

Return the pull-down of the types one node may hold, without its menu.

It is active only where the type of the node is the user's to choose, and
is then written in the colour of a value, because what it shows can be
changed as a value can. Everywhere else it is disabled and coloured as an
explanation is, rather than greyed out as Tk would. It is left aligned for
the reason the pull-down of the values is, and it is not packed here,
because where it goes on its line is the editor's.

It is out of the order the Tab key goes in, as Tk leaves every menu button
and as the pull-down of the values is, so the key goes from one value to
the next and the focus the editor opens with stays on the first value.

It shows the blank image beside its text, which is what makes its width
one in pixels, and it is told the width of its text and of that image.

**Arguments**:

- `parent` - Line of the node that is being shown.
- `shown` - The type that node holds now.
- `width` - Width in pixels of the text of the pull-down, written in
  `ROW_FONT`.
- `active` - Whether another type can be chosen in it.
- `blank` - The image from `blank_image`.
  

**Returns**:

  A pull-down showing that type.

<a id="edit_cfg_json_tk.tk_look.menu_of"></a>

#### menu\_of

```python
def menu_of(pull_down: tkinter.Menubutton, entries: Sequence[tuple[str, str]],
            picked: Callable[[str], None]) -> tkinter.Menu
```

Give one pull-down the menu it opens, one entry per pair.

**Arguments**:

- `pull_down` - The menu button the menu belongs to.
- `entries` - What each entry of the menu says and what picking it hands
  on, in their order.
- `picked` - What picking an entry does with what it hands on.
  

**Returns**:

  The menu, so that its entries can be given again later.

<a id="edit_cfg_json_tk.tk_look.fill_menu"></a>

#### fill\_menu

```python
def fill_menu(menu: tkinter.Menu, entries: Sequence[tuple[str, str]],
              picked: Callable[[str], None]) -> None
```

Add one entry per pair to one menu.

What an entry says and what it hands on are two texts, because the
pull-down of the types says a long type cut to its column and hands on the
whole of it, while the pull-down of the values hands on what it says.

**Arguments**:

- `menu` - The menu to add the entries to.
- `entries` - What each entry says and what picking it hands on.
- `picked` - What picking an entry does with what it hands on.

<a id="edit_cfg_json_tk.tk_look.shown_text"></a>

#### shown\_text

```python
def shown_text(parent: tkinter.Misc,
               text: str,
               emphasis: Optional[core.Emphasis] = None,
               wrapping: bool = True) -> tkinter.Label
```

Return a label of the editor, in the colour its kind asks for.

**Arguments**:

- `parent` - Widget that becomes the parent of the created label.
- `text` - Text to show, left aligned as every text of the editor is.
- `emphasis` - Why this text stands out from the values, or None for the
  ordinary text colour of the platform.
- `wrapping` - Whether the text is a paragraph, which wraps to the width
  of the window. The mark of a member is the one text of the editor
  that is not: it belongs beside its field on one line.
  

**Returns**:

  A label showing that text.

<a id="edit_cfg_json_tk.tk_look.told"></a>

#### told

```python
def told(label: tkinter.Label, text: str, emphasis: core.Emphasis) -> None
```

Show one text of the editor, in the colour its state asks for.

**Arguments**:

- `label` - Label that shows it.
- `text` - Text to show.
- `emphasis` - Why that text stands out from the values.

<a id="edit_cfg_json_tk.tk_look.show_emphasis"></a>

#### show\_emphasis

```python
def show_emphasis(label: tkinter.Label,
                  emphasis: Optional[core.Emphasis]) -> None
```

Colour one label in the way one reason to stand out asks for.

A label with no emphasis is left in the colour of the platform, which is
what the values and their names are shown in: they are what the user came
to change, and they are the most legible thing on the screen because
nothing has been done to them.

**Arguments**:

- `label` - Label to colour.
- `emphasis` - Why the text of that label stands out, or None for the
  ordinary text colour.

<a id="edit_cfg_json_tk.tk_look.wrap_to_width"></a>

#### wrap\_to\_width

```python
def wrap_to_width(label: tkinter.Label) -> None
```

Make one label wrap its text to the width it is given.

A Tk label does not wrap at all unless it is told how wide a line may be,
and it does not shrink its text either: a paragraph wider than the window
is simply cut off, which is how a description lost its last words. The
width to wrap at is not known until the window has been laid out, and it
changes whenever the user resizes it, so it is followed rather than set.

**It is started at the width of the body**, which is what a paragraph of
the editor is given give or take the indent it sits at. A paragraph that
started unwrapped would be laid out on one line, ask for the width of its
whole text, and become several lines high only once its own `<Configure>`
had told it otherwise — and a frame around it grows a round of idle work
after that, and the frame around that one a round later again. The last
of those rounds lands after the window has been shown, which is a window
that resizes itself under the user: `scrolling.BODY_WIDTH` says what that
costs, and section 4.6 of the design says what it costs on macOS.

**Arguments**:

- `label` - Label that holds text which may be longer than a line.

<a id="edit_cfg_json_tk.tk_look.label_text"></a>

#### label\_text

```python
def label_text(label: Optional[tkinter.Label]) -> str
```

Return the text one label is showing, empty when it is showing none.

A label that is out of the layout holds no text, because that is how this
backend hides one, so this answers what is on the window and not what a
widget happens to remember.

**Arguments**:

- `label` - Widget to read, or None for a widget that was never created.
  

**Returns**:

  The text that widget shows.

<a id="edit_cfg_json_tk.tk_look.place_text"></a>

#### place\_text

```python
def place_text(label: Optional[tkinter.Label], text: str) -> None
```

Put one text below a member into the layout, or take it out again.

Hiding is taking the widget out of the layout and emptying it, because a
label with text still takes the height of a line and a window with a
blank line under every member would have hidden nothing.

**Arguments**:

- `label` - Widget that shows one text below a member, or None for a text
  that this member can never have.
- `text` - Text to show, empty when there is nothing to show.

<a id="edit_cfg_json_tk.tk_child"></a>

# edit\_cfg\_json\_tk.tk\_child

What a Tk in a child process tells or shows, so that none is built here.

**A Tk built and destroyed in this process is never harmless.** A failed one
leaves Tcl state behind that has crashed the next Tk in this repository's own
tests, and Tk on macOS gives the first interpreter of a process to AppKit and
remembers it after it is destroyed. A program that goes on to open the editor
would have that throwaway Tk as its first. A child process answers and takes
everything it made with it.

`child_tk_level` is the one question: whether a Tk can be built here at all,
and if so which patch level it is. It is remembered, because the display of a
machine does not appear while one program runs and the child is the expensive
part of asking. `child_pop_up` shows a warning for a program that has no Tk of
its own yet.

<a id="edit_cfg_json_tk.tk_child.PROBE"></a>

#### PROBE

What the child process runs to find the display and the Tk patch level.

Building the Tk is what asks the question, because that is what connects to
the display and what raises where there is none. Nothing is drawn: a window is
mapped when the event loop runs or the window is updated, and this does
neither. The exact patch level is only known once Tk is loaded, which is why
it is read here rather than from `tkinter.TkVersion`.

<a id="edit_cfg_json_tk.tk_child.POP_UP"></a>

#### POP\_UP

What the child process runs to show a warning, given title and message.

<a id="edit_cfg_json_tk.tk_child.child_tk_level"></a>

#### child\_tk\_level

```python
@cache
def child_tk_level() -> Optional[str]
```

Return the Tk patch level a child process reads, or None.

**Returns**:

  The patch level, such as '9.0.5', or None when the child could not
  build a Tk, which is what a machine with no display answers, or could
  not be started at all.

<a id="edit_cfg_json_tk.tk_child.child_pop_up"></a>

#### child\_pop\_up

```python
def child_pop_up(title: str, message: str) -> None
```

Show a warning pop-up in a child process, and wait until it is closed.

A child that cannot be started shows nothing, which is why a warning is
always written to stderr before it is shown here.

**Arguments**:

- `title` - Title of the pop-up.
- `message` - What the pop-up says.

<a id="edit_cfg_json_tk.tk_elements"></a>

# edit\_cfg\_json\_tk.tk\_elements

The Tk controls that change how many elements a node holds.

They are here rather than in the module that builds the window for the reason
every other split of this backend was made: one module of a thousand lines is
one nobody reads to the end. What is here is one row's worth of controls, and
nothing else: the question that one of them has to ask is in `tk_ask`, with
the other questions this backend asks.

Nothing here decides *whether* a node offers anything. That is
`edit_cfg_json.MemberRow.offer`, which the core works out once so that the two
backends cannot offer different things.

<a id="edit_cfg_json_tk.tk_elements.ADD_TEXT"></a>

#### ADD\_TEXT

Text of the control that gives a node one more value.

That is one more element of a list or one more entry of a dict, and nothing
else: a member that is allowed to hold nothing is given a value by choosing
its type, in the pull-down of the types.

It is a word and not the `+` of the fold control beside it, because the two do
different things and one row can have both: a list of configuration objects
folds away and grows, and two controls saying `+` on one line would be two
offers that could not be told apart.

<a id="edit_cfg_json_tk.tk_elements.REMOVE_TEXT"></a>

#### REMOVE\_TEXT

Text of the control that takes one element out of what holds it.

An element of a list or an entry of a dict is gone afterwards. A member that
is allowed to hold nothing is put back to holding nothing by choosing `None`
as its type instead, and keeps its row.

<a id="edit_cfg_json_tk.tk_elements.EARLIER_TEXT"></a>

#### EARLIER\_TEXT

Text of the control that moves one element towards the front.

<a id="edit_cfg_json_tk.tk_elements.LATER_TEXT"></a>

#### LATER\_TEXT

Text of the control that moves one element towards the back.

<a id="edit_cfg_json_tk.tk_elements.element_controls"></a>

#### element\_controls

```python
def element_controls(parent: tkinter.Misc, row: core.MemberRow,
                     model: core.EditModel,
                     after: Callable[[], None]) -> tuple[tkinter.Button, ...]
```

Create the controls that change how many elements one node holds.

They are put at the end of the line of the node, after the value and the
marks, so a node that offers none of them costs the values no width at
all. That is what makes four of them affordable where the one control
that folds a container has to keep a column clear on every row.

**Arguments**:

- `parent` - Line of the node that is being shown.
- `row` - Node to create the controls for.
- `model` - Model that the change is made in.
- `after` - What to do once the model has changed, which is to make the
  widgets again: a change of the elements changes how many rows
  there are and which controls each of them offers.
  

**Returns**:

  The controls that node offers, and nothing at all for one that offers
  none, which is most nodes of most configurations.

<a id="edit_cfg_json_tk.tk_elements._control"></a>

#### \_control

```python
def _control(parent: tkinter.Misc, text: str,
             command: Callable[[], None]) -> tkinter.Button
```

Create one control that changes how many elements there are.

<a id="edit_cfg_json_tk.tk_elements._adder"></a>

#### \_adder

```python
def _adder(row: core.MemberRow, model: core.EditModel,
           after: Callable[[], None]) -> Callable[[], None]
```

Return the command that puts one more element into one node.

<a id="edit_cfg_json_tk.tk_elements._remover"></a>

#### \_remover

```python
def _remover(row: core.MemberRow, model: core.EditModel,
             after: Callable[[], None]) -> Callable[[], None]
```

Return the command that takes one element out of what holds it.

<a id="edit_cfg_json_tk.tk_elements._mover"></a>

#### \_mover

```python
def _mover(row: core.MemberRow, model: core.EditModel,
           after: Callable[[], None], later: bool) -> Callable[[], None]
```

Return the command that moves one element by one place.

<a id="edit_cfg_json_tk.scrolling"></a>

# edit\_cfg\_json\_tk.scrolling

The part of a Tkinter editor that scrolls.

A configuration of any interesting size does not fit a window, and with the
explanations shown it fits one even less. Tk has no scrolling frame, so this
is the one it has: a canvas with a scrollbar beside it and a frame on the
canvas. What goes in the frame scrolls, and everything the editor keeps in
view is packed outside it.

It is a module of its own because none of it is about an edit model: it is
what Tk needs in order to have a scrolling area at all, and the editor uses
it the way it uses the toolkit.

<a id="edit_cfg_json_tk.scrolling.BODY_HEIGHT"></a>

#### BODY\_HEIGHT

Largest height in pixels that the scrolling part of the editor is given.

A configuration of any size therefore opens a window that fits a screen, and
what does not fit is scrolled to rather than lost. A configuration smaller
than this gets a window that is smaller than this, because the height is what
the body asks for up to this limit and not this limit.

<a id="edit_cfg_json_tk.scrolling.BODY_WIDTH"></a>

#### BODY\_WIDTH

Width in pixels that the scrolling part of the editor opens at.

A canvas asks for a width of its own that has nothing to do with what is on it,
so the width the editor opens at has to be said, and this is where it is said.

**It is said rather than measured, because the width of the body cannot be
measured.** Every paragraph wraps to the width it is given, so a body that has
been laid out asks for about the width it already has, whatever it would have
liked. Following that answer is what made showing the explanations flicker
between two window sizes for ever: the wrapped paragraph asked for a little
less than it was given, the canvas asked for that, the window narrowed, the
paragraph wrapped into one more line and asked for something else again.
Measured in a window: one toggle cost 19099 resizes of the window in two
seconds and never stopped.

So the width is this, the height is what the body asks for up to a window's
worth, and a user who wants another width resizes the window — after which
every paragraph wraps to what there is. A small configuration therefore opens
in a window no taller than it needs, and this wide whatever it holds.

<a id="edit_cfg_json_tk.scrolling._wheel_step"></a>

#### \_wheel\_step

```python
def _wheel_step(event: 'tkinter.Event[tkinter.Misc]') -> int
```

Return which way one reported turn of the mouse wheel goes.

The type of the event is written as text here and in the three callbacks
around it, because `tkinter.Event` is a generic class to a type checker and
a plain one at runtime: Python 3.12 and 3.13 evaluate an annotation where
it is written, and subscripting it there is an error.

Only the sign of the delta is used. Its size means different things on
different platforms, and one line per turn is a scroll everyone can
follow.

**Arguments**:

- `event` - The wheel event that Tk reported.
  

**Returns**:

  How far to scroll the body, in lines.

<a id="edit_cfg_json_tk.scrolling._touch_step"></a>

#### \_touch\_step

```python
def _touch_step(event: 'tkinter.Event[tkinter.Misc]') -> int
```

Return how far one report from a touchpad scrolls the body.

A touchpad reports both directions at once, packed into the one number
that an event has room for: sideways in the high half and up and down in
the low half, each of them a signed 16 bit number. Only up and down is
read, because the body does not scroll sideways.

The sign is turned around, because the gesture says which way the body
goes while scrolling says which way the view goes.

**Arguments**:

- `event` - The touchpad event that Tk reported.
  

**Returns**:

  How far to scroll the body, in pixels.

<a id="edit_cfg_json_tk.scrolling._scrolled_height"></a>

#### \_scrolled\_height

```python
def _scrolled_height(canvas: tkinter.Canvas) -> int
```

Return the height in pixels of everything that can be scrolled to.

**Arguments**:

- `canvas` - Canvas that holds the scrolling part of the editor.
  

**Returns**:

  The height of what is on the canvas, or zero while there is nothing
  on it to measure.

<a id="edit_cfg_json_tk.scrolling._scroll_by"></a>

#### \_scroll\_by

```python
def _scroll_by(canvas: tkinter.Canvas,
               step: Optional[int]) -> Callable[..., str]
```

Return the callback that one turn of the mouse wheel runs.

**Arguments**:

- `canvas` - Canvas that holds the scrolling part of the editor.
- `step` - How far to scroll, or None to read it from the event. X11
  reports a wheel as two buttons and says nothing about how far,
  while every other platform reports a delta whose sign is the
  direction.
  

**Returns**:

  A callback that Tk can bind, which stops the event from being handled
  a second time by whatever else the window is bound to.

<a id="edit_cfg_json_tk.scrolling._scroll_precisely"></a>

#### \_scroll\_precisely

```python
def _scroll_precisely(canvas: tkinter.Canvas) -> Callable[..., str]
```

Return the callback that one report from a touchpad runs.

A canvas scrolls in tenths of its height and in pages and in nothing
smaller, so the pixels of the gesture are turned into the fraction of
everything there is to scroll that they are, and the view is moved by
that. Scrolling a tenth of a window per report would be the whole
configuration in a moment, because a gesture is reported many times a
second, and it is the same arithmetic as the one Tk does for a scrollbar.

**Arguments**:

- `canvas` - Canvas that holds the scrolling part of the editor.
  

**Returns**:

  A callback that Tk can bind, which stops the event from being handled
  a second time by whatever else the window is bound to.

<a id="edit_cfg_json_tk.scrolling._bind_wheel"></a>

#### \_bind\_wheel

```python
def _bind_wheel(scope: KeyScope, canvas: tkinter.Canvas) -> None
```

Let the mouse wheel scroll the body, however it is reported.

The bindings are made everywhere the editor reaches rather than on the
canvas alone, because a wheel event goes to the widget under the pointer
and the pointer is usually over a field or a label inside the body. That
is the same scope the keys are bound in, and for the same reason: an
editor mounted in a window it shares would otherwise claim the wheel of a
whole application.

**A touchpad is reported as an event of its own**, and that is what a Mac
reports. Tk 9 sends `<TouchpadScroll>` rather than `<MouseWheel>` for
every device that reports pixels instead of turns, so an editor that knew
only the wheel scrolled while the pointer was over the scrollbar, whose
own bindings know that event, and nowhere else. Tk 8 has no such event and
refuses to bind it, which leaves that one binding out and the rest as
they were.

**Arguments**:

- `scope` - The part of the window this editor reaches.
- `canvas` - Canvas that holds the scrolling part of the editor.

<a id="edit_cfg_json_tk.scrolling._fit_body"></a>

#### \_fit\_body

```python
def _fit_body(canvas: tkinter.Canvas,
              body: tkinter.Frame) -> Callable[..., None]
```

Return the callback that follows the height of the body.

It is what makes the canvas scroll: a canvas shows the part of its
contents that its scroll region says is there, and the contents of this
one grow and shrink as the explanations are shown and hidden. The height
follows too, up to the height of a window, so that showing the
explanations makes the window taller while there is room for it.

**The width is deliberately not followed**, and `BODY_WIDTH` says why it
cannot be.

**Arguments**:

- `canvas` - Canvas that holds the body.
- `body` - Frame that holds everything that scrolls.
  

**Returns**:

  A callback for the event that says the body has been laid out.

<a id="edit_cfg_json_tk.scrolling._fit_width"></a>

#### \_fit\_width

```python
def _fit_width(canvas: tkinter.Canvas, item: int) -> Callable[..., None]
```

Return the callback that gives the body the width of the canvas.

An item on a canvas is as wide as it asks to be, so without this the
fields would keep the width they wanted rather than the width there is.

**It is what a resize by the user needs, and never what opening needs**,
because the item is created at `BODY_WIDTH` already. An item created
without a width made the body be laid out twice: once at whatever width it
asked for, where the paragraphs wrap little, and again at the width of the
canvas, where each of them gains a line. `_fit_body` then followed the new
height — and did it after the window was on the screen, since the first
`<Configure>` of a canvas is the one that says it has been laid out. On
macOS the contents of a canvas keep the places they were painted at, so
everything on it was then drawn about fifty pixels below where Tk had
placed it and every click over the body was delivered to the description
of the row above, which is an editor whose fields answer nothing at all
until something paints it again.

**Arguments**:

- `canvas` - Canvas that holds the body.
- `item` - The canvas item that the body was put on.
  

**Returns**:

  A callback for the event that says the canvas has been resized.

<a id="edit_cfg_json_tk.scrolling.ScrollingArea"></a>

## ScrollingArea Objects

```python
class ScrollingArea(NamedTuple)
```

The part of the editor that scrolls, before it has been placed.

<a id="edit_cfg_json_tk.scrolling.ScrollingArea.area"></a>

#### area

The frame to pack where the scrolling part of the editor belongs.

<a id="edit_cfg_json_tk.scrolling.ScrollingArea.body"></a>

#### body

The frame to build the scrolling part of the editor in.

<a id="edit_cfg_json_tk.scrolling.ScrollingArea.canvas"></a>

#### canvas

The canvas that the body is on, which is what really scrolls.

It is kept because a search has to bring what it found into view, and a
canvas is the only thing here that can be told where to look: the body is
an item on it, and the scrollbar beside it only reports.

<a id="edit_cfg_json_tk.scrolling.bring_into_view"></a>

#### bring\_into\_view

```python
def bring_into_view(area: ScrollingArea, widget: tkinter.Misc) -> None
```

Scroll the body until one widget inside it is in view.

Nothing is scrolled while the widget is already in view, which is what
keeps a search that is being typed from moving the window on every key:
the answer usually stays where it is, and a view that jumped to put it at
the top each time would be harder to read than one that stands still.

Tk lays the widgets out inside a frame only when it next has nothing else
to do, so the layout is asked for before anything is measured: a container
that has just been opened has no place on the window until then.

**Arguments**:

- `area` - The scrolling part of the editor.
- `widget` - Widget inside its body to bring into view.

<a id="edit_cfg_json_tk.scrolling.scrolling_body"></a>

#### scrolling\_body

```python
def scrolling_body(parent: tkinter.Misc, scope: KeyScope) -> ScrollingArea
```

Return the frame that the scrolling part of the editor is built in.

The area is not packed here. Tk gives each child the space it asks for in
the order they were packed, so the part that does not scroll has to be
packed before this one to be sure of its space, while this one is created
first so that the widgets of the editor are created in the order they are
read in.

The body is put on the canvas at the width it is going to have, so that it
is laid out once rather than twice. `_fit_width` says what the second
layout cost.

**Arguments**:

- `parent` - Widget that becomes the parent of the created widgets.
- `scope` - The part of the window this editor reaches, which is where
  the mouse wheel is bound.
  

**Returns**:

  The frame to pack, the frame to build in, and the canvas that a search
  tells where to look.

<a id="edit_cfg_json_tk.tk_panel"></a>

# edit\_cfg\_json\_tk.tk\_panel

The three ways of running this editor, all of them below `tk_editor`.

`tk_editor` holds the whole editor as widgets, which is what all three of
these build. What is here is the one thing only an application may do, which
is to own a window and an event loop.

An application with no Tk of its own calls `edit_cfg_json_tk.edit`, or hands
`TkEditor` to `edit_cfg_json.edit`: both own a `tkinter.Tk` and run until the
user is done. An application that already runs Tk cannot use either, because
a second `tkinter.Tk` is a second Tcl interpreter and no widget, variable,
font or image crosses between two of them. It uses `TkEditorPanel` instead,
which builds the editor where it is told — in a window of its own over the
application, or in an area of a window the application already has — and
returns at once.

Everything this backend takes from the core is reached through `core`, which
is `edit_cfg_json` itself, in the same way as the rest of this package.

<a id="edit_cfg_json_tk.tk_panel.TkEditorPanel"></a>

## TkEditorPanel Objects

```python
class TkEditorPanel()
```

One editor of a configuration, in a window or in an area of one.

Give it `parent` and it builds a window of its own over that widget;
give it `area` and it fills that widget instead. It never blocks: the
application's own `mainloop` is already running, `on_close` says that the
session has ended, and `saved_config` says what came of it.

Only what the editor created is destroyed when it closes, so the window
or the area the application named is left as it was.

A Tk too old for the operating system is reported to the user over the
widget the application named, once per process; see
`old_tk.warn_if_bad_tk_version`.

<a id="edit_cfg_json_tk.tk_panel.TkEditorPanel.__init__"></a>

#### \_\_init\_\_

```python
def __init__(config: Config,
             *,
             parent: Optional[tkinter.Misc] = None,
             area: Optional[tkinter.Misc] = None,
             modal: bool = True,
             on_close: Optional[Callable[[], None]] = None,
             descriptions: Optional[core.Descriptions] = None,
             in_file: Optional[PathOrStr] = None,
             loader: Optional[core.ConfigLoader] = None,
             out_file: Optional[PathOrStr] = None,
             policy: core.LoadPolicy = core.DEFAULT_POLICY,
             settings: core.SettingsSource = core.Settings(),
             stderr_file: TextIO = sys.stderr) -> None
```

Read the configuration and build the editor where it was told.

**Arguments**:

- `config` - Configuration object to edit. It is never modified.
- `parent` - The widget the editor's own new window is shown over.
  Exactly one of parent and area is given; an application with
  no Tk of its own has neither and uses `edit_cfg_json_tk.edit`.
- `area` - The existing container the editor fills instead of a window
  of its own. It cannot be given together with parent.
- `modal` - Whether the editor grabs its window, or the area, for the
  session, so that nothing else of the application answers until
  it closes. The grab is taken once the editor is on the screen,
  because Tk refuses one for a window that is not viewable. A
  grab that is refused even then leaves the editor open without
  one rather than not opening.
- `on_close` - What the application does once the session has ended,
  or None for one that reads `saved_config` some other way.
- `descriptions` - What the application says about the members it
  declares, or None when it says nothing.
- `in_file` - File to read, or None to start from the declared
  defaults.
- `loader` - How this application constructs its configuration, or
  None for a class the editor can construct on its own.
- `out_file` - File to write, or None to write the input file.
- `policy` - What to do about declared keys the input file does not
  hold.
- `settings` - What this application has already decided about key
  combinations and file names, or a callable answering with it.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Raises**:

- `ValueError` - Both parent and area were given, or neither was.
- `ConfigLoadError` - The input file cannot be opened for editing.

<a id="edit_cfg_json_tk.tk_panel.TkEditorPanel._take_grab"></a>

#### \_take\_grab

```python
def _take_grab() -> None
```

Hold the application for this editor, now that it is on screen.

Tk refuses a grab for a window that is not viewable, so asking for one
while the editor was being built held the application on the platforms
where a window that has just been created counts as viewable and
quietly did nothing on the others. Waiting for the window is what
makes `modal` mean the same thing everywhere.

<a id="edit_cfg_json_tk.tk_panel.TkEditorPanel.model"></a>

#### model

```python
@property
def model() -> core.EditModel
```

Return the model of this session, which the editor built.

<a id="edit_cfg_json_tk.tk_panel.TkEditorPanel.saved_config"></a>

#### saved\_config

```python
@property
def saved_config() -> Optional[Config]
```

Return the configuration this session wrote, None until it does.

<a id="edit_cfg_json_tk.tk_panel.TkEditorPanel.close"></a>

#### close

```python
def close(ask_about_unsaved: bool = True) -> None
```

End the session and take the editor off the window.

Whether the user is asked about what has not been saved is the
application's to decide: a menu entry that closes the editor should
ask, and an application that is putting a question of its own already
has one question too many. The editor's own Close button, its quit
key and the close button of a window it made are this call with the
default. Calling it again once the session has ended does nothing.

**Arguments**:

- `ask_about_unsaved` - Whether the user is asked before a buffer that
  holds something unsaved is dropped.

<a id="edit_cfg_json_tk.tk_panel.TkEditorPanel._end_session"></a>

#### \_end\_session

```python
def _end_session() -> None
```

Destroy what the editor built, and say that it has gone.

<a id="edit_cfg_json_tk.tk_panel._built_widget"></a>

#### \_built\_widget

```python
def _built_widget(parent: Optional[tkinter.Misc], area: Optional[tkinter.Misc],
                  closer: Callable[[], None], title: str) -> tkinter.Misc
```

Return the widget the editor builds in, which is its own to destroy.

**Arguments**:

- `parent` - Widget a new window is shown over, or None.
- `area` - Widget the editor fills, or None.
- `closer` - What the close button of such a window does.
- `title` - Name of the configuration class, for a window of its own.
  

**Returns**:

  The window or the frame that the editor created.
  

**Raises**:

- `ValueError` - Both parent and area were given, or neither was.

<a id="edit_cfg_json_tk.tk_panel._focus_taker"></a>

#### \_focus\_taker

```python
def _focus_taker(frame: tkinter.Misc) -> Callable[..., None]
```

Return what a click on the editor's own frame does.

The keys of the editor reach the part of the window it built and nothing
else, so a user whose focus is somewhere else in the application would
otherwise press one of them and see nothing happen. A field and a button
take the focus of their own accord, and this is what a click on anything
else does. The editor puts the focus in its first value when it opens, so
this is about coming back to it and not about reaching it at all.

**Arguments**:

- `frame` - Frame the editor was built in.
  

**Returns**:

  A callback that gives that frame the keyboard focus.

<a id="edit_cfg_json_tk.tk_panel._grabbed"></a>

#### \_grabbed

```python
def _grabbed(widget: tkinter.Misc) -> bool
```

Take the events of the application for one widget, if Tk allows it.

**Arguments**:

- `widget` - Widget the editor was built in, which is on the screen by the
  time this is asked.
  

**Returns**:

  Whether the grab was made, which is what has to be released again. Tk
  refuses a grab that another application already holds, and an editor
  that opened without a grab is worth more than one that did not open.

<a id="edit_cfg_json_tk.tk_panel.TkEditor"></a>

## TkEditor Objects

```python
class TkEditor()
```

Tkinter user interface backend for an edit model.

The class has the single method that `EditorBackend` asks for, and
deliberately nothing else: everything worth testing without a display
lives in the core.

<a id="edit_cfg_json_tk.tk_panel.TkEditor.__init__"></a>

#### \_\_init\_\_

```python
def __init__() -> None
```

Create a backend that has not shown a model yet.

<a id="edit_cfg_json_tk.tk_panel.TkEditor.run_editor"></a>

#### run\_editor

```python
def run_editor(model: core.EditModel) -> None
```

Show the model in a Tk window until the user closes it.

The widgets are held for as long as the window lives, because they
own the fields that the Tcl variables belong to. The window is this
backend's own, which is why closing the editor destroys it.

The close button of the window is made to do what the Close button of
the editor does, so that the one way out that is not a widget of the
editor cannot be the one way out that drops the changes without
asking. It is set on this window and on no other: the editor never
touches a window it did not create.

The window is also stopped from being made smaller than the editor
needs, which is `EditorWidgets.least_size`: the controls that stay on
the screen are laid out on one line each, so a narrower window would
take the last of them off the edge, and the Close button is the last
of them. That is set here and not by the widgets for the same reason
as the close button above.

A Tk too old for the operating system is reported to the user over
this window before the editor is built in it, once per process; see
`old_tk.warn_if_bad_tk_version`.

This is for an application that has no Tk of its own yet, because a
second `tkinter.Tk` is a second Tcl interpreter and nothing can be
shared between the two. An application that already runs Tk gets the
entry point of section 8.2 of `doc/detailed_design.md` instead, which
mounts the editor in a widget that application owns.

**Arguments**:

- `model` - Model to show and to edit.

<a id="edit_cfg_json_tk.tk_panel.edit"></a>

#### edit

```python
def edit(config: Config,
         *,
         descriptions: Optional[core.Descriptions] = None,
         in_file: Optional[PathOrStr] = None,
         loader: Optional[core.ConfigLoader] = None,
         out_file: Optional[PathOrStr] = None,
         policy: core.LoadPolicy = core.DEFAULT_POLICY,
         settings: core.SettingsSource = core.Settings(),
         stderr_file: TextIO = sys.stderr) -> Optional[Config]
```

Edit one configuration in a Tk window, and return what was saved.

This is `edit_cfg_json.edit` with this package's backend filled in, for
an application that has already chosen Tkinter. Everything it does is
documented there.

**Arguments**:

- `config` - Configuration object to edit. It is never modified.
- `descriptions` - What the application says about the members it
  declares, or None when it says nothing.
- `in_file` - File to read, or None to start from the declared defaults.
- `loader` - How this application constructs its configuration, or None for
  a class the editor can construct on its own.
- `out_file` - File to write, or None to write the input file.
- `policy` - What to do about declared keys the input file does not hold.
- `settings` - What this application has already decided about key
  combinations and file names, or a callable that answers with it.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The configuration object that was written, or None when nothing was.
  

**Raises**:

- `ConfigLoadError` - The input file cannot be opened for editing.

<a id="edit_cfg_json_tk.tk_scope"></a>

# edit\_cfg\_json\_tk.tk\_scope

The part of a window that the keys and the wheel of one editor reach.

An editor that owns its window may take the keys of the whole window. An
editor mounted in a window that an application owns may not: the application
has widgets of its own in that window and keys of its own on them. Both are
the same rule once it is said about a *part* of a window — the keys of the
editor and its mouse wheel reach the widget the editor was given and
everything the editor built inside it, and nothing else. A backend that owns
its window is then given the window, and one that is mounted is given the
frame it was mounted in, and neither of them needs a rule of its own.

Tk has one mechanism for exactly that, and it is the bind tag. Every widget
carries a list of them, an event walks that list in order, and a handler that
answers `break` stops the walk. So a tag of this editor's own, put on the
widgets of this editor and on no others, is the part of the window the
paragraph above describes; and where in each list it is put decides whether
the editor or the field that has the focus is offered a key first, which is
what `edit_cfg_json.Settings.priority_keys` says.

Nothing here knows what an edit model is. This is what Tk needs in order to
have a scoped binding at all, in the same way as the scrolling beside it.

<a id="edit_cfg_json_tk.tk_scope.TAG_PREFIX"></a>

#### TAG\_PREFIX

Beginning of the name of the bind tag of one editor.

A bind tag is a name in the Tcl interpreter and not an object, so two editors
in one process would share every binding of a tag they shared. The number
after this prefix is what keeps them apart.

<a id="edit_cfg_json_tk.tk_scope._scope_numbers"></a>

#### \_scope\_numbers

What makes the name of each tag different from every other one.

<a id="edit_cfg_json_tk.tk_scope._key_handler"></a>

#### \_key\_handler

```python
def _key_handler(command: Callable[[], None]) -> Callable[..., str]
```

Return the callback that runs one command for one key event.

**Arguments**:

- `command` - What that key does.
  

**Returns**:

  A callback that Tk can bind, which stops the event from being
  handled a second time by whatever else the widget is bound to.

<a id="edit_cfg_json_tk.tk_scope.KeyScope"></a>

## KeyScope Objects

```python
class KeyScope()
```

The keys and the mouse wheel of one editor, and where they reach.

The bindings are made on a bind tag of this scope's own, and the tag is
put on every widget of the editor by `reach`. A widget the editor did not
build never gets the tag, which is what keeps an embedded editor from
claiming keys that belong to the application around it.

<a id="edit_cfg_json_tk.tk_scope.KeyScope.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tkinter.Misc, priority: bool = True) -> None
```

Make a scope that has nothing bound and reaches nothing yet.

**Arguments**:

- `parent` - Widget the editor is built below. It is used to reach the
  Tcl interpreter that the bind tag lives in, and is given the
  tag itself by `reach` like every widget inside it.
- `priority` - Whether the editor is offered a key before the widget
  that has the focus. That is what an editor which owns its
  window wants, and an application that has taken one of these
  combinations for a widget of its own says otherwise.

<a id="edit_cfg_json_tk.tk_scope.KeyScope.tag"></a>

#### tag

```python
@property
def tag() -> str
```

Return the bind tag that the widgets of this editor carry.

<a id="edit_cfg_json_tk.tk_scope.KeyScope.bind_key"></a>

#### bind\_key

```python
def bind_key(key: str, command: Callable[[], None]) -> None
```

Bind one key combination of one action, if Tk can bind it.

A combination that the translation does not know, or that Tk refuses,
leaves that action without that key rather than without an editor:
every action of this backend has a button as well.

**Arguments**:

- `key` - One key combination, as `ActionSettings` writes them.
- `command` - What that key does.

<a id="edit_cfg_json_tk.tk_scope.KeyScope.bind_event"></a>

#### bind\_event

```python
def bind_event(sequence: str, callback: Callable[..., str]) -> None
```

Bind one event sequence everywhere this scope reaches.

**Arguments**:

- `sequence` - Event sequence in the notation Tk binds by.
- `callback` - What that event does, which answers `break` so that the
  event is not handled a second time.

<a id="edit_cfg_json_tk.tk_scope.KeyScope.reach"></a>

#### reach

```python
def reach() -> None
```

Make this scope reach the widget it was made for, and its inside.

It is called again whenever the editor builds its rows again, because
a widget that was created afterwards carries the tags it was born
with. A widget that already has the tag is left alone, so calling it
again costs a walk and changes nothing.

<a id="edit_cfg_json_tk.tk_scope.KeyScope._reach"></a>

#### \_reach

```python
def _reach(widget: tkinter.Misc) -> None
```

Put the tag of this scope on one widget and everything inside it.

**Arguments**:

- `widget` - Widget to reach, together with its descendants.

<a id="edit_cfg_json_tk.tk_scope.KeyScope.release"></a>

#### release

```python
def release() -> None
```

Take every binding of this scope out of the interpreter.

A bind tag is a name in the interpreter and outlives the widgets that
carried it, so an editor that was closed would otherwise leave its
callbacks — and the model they hold — behind for as long as the
application runs.

<a id="edit_cfg_json_tk.__main__"></a>

# edit\_cfg\_json\_tk.\_\_main\_\_

The `edit-cfg-json-tk` program: edit any configuration class in a window.

It is the command line of `edit_cfg_json.cli` with this package's backend
written into it, so everything about that command line is documented there.
What it opens is a Tk window with a field per member of the configuration
class it was told to edit.

**It is the window editor and nothing else**, which is the difference between
it and `edit-cfg-json`: that one opens whichever editor the machine can run,
and this one is how a user who wants the window says so once and for all,
whatever else is installed. Everything the two differ about beside that is
read from `TK_UI`, so this program and a session the launcher opens in this
editor behave alike down to the settings file they read.

Run it as `edit-cfg-json-tk`, or as `python -m edit_cfg_json_tk` on a machine
whose script folder is not on the path.

<a id="edit_cfg_json_tk.__main__.PROGRAM"></a>

#### PROGRAM

Name that this program is installed under.

<a id="edit_cfg_json_tk.__main__.main"></a>

#### main

```python
def main(args: Optional[Sequence[str]] = None) -> int
```

Run this program and return what it ends with.

**Arguments**:

- `args` - Optional replacement for `sys.argv[1:]`, mainly for tests.
  

**Returns**:

  What this run ends with, as one of `edit_cfg_json.ExitCode`.

<a id="edit_cfg_json_tk.tk_values"></a>

# edit\_cfg\_json\_tk.tk\_values

The two ways of editing one value, and the one that is on the window.

A value the editor can edit is typed into a field, and a value whose whole set
the editor knows is picked from a pull-down of that set instead. Which of the
two is on the window is one answer for the whole editor, which the user
switches and the model holds, so every node has both widgets and shows one of
them.

Both of them show one `tkinter.StringVar`, which is what makes them two ways of
making the same edit rather than two things to keep in step: the pull-down
writes the value that was picked into that variable, and the callback which
writes the variable into the model is the one the field already had.

It is a module of its own because it is a piece of window with a life of its
own — two widgets, a variable, and the rule about which of them is shown — and
because `tk_editor` is the module of this backend that is nearest to being too
long to read.

<a id="edit_cfg_json_tk.tk_values.ValueWidgets"></a>

## ValueWidgets Objects

```python
class ValueWidgets()
```

The ways of editing the value of one node, below one line of it.

This is a class rather than a function because the variable has to be
kept: a `tkinter.StringVar` unsets its Tcl variable when it is collected,
and the field it belongs to would then lose both its text and the callback
that writes it into the model.

The widgets are inside an area of their own on the line of the node, so
that showing one of them and hiding the other cannot move the value out of
the column it belongs in: Tk packs a widget after the ones that are already
there, so a widget that came back at the end of the line would land after
the marks of its own member.

<a id="edit_cfg_json_tk.tk_values.ValueWidgets.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tkinter.Misc, row: core.MemberRow, model: core.EditModel,
             changed: Callable[[], None]) -> None
```

Create the field of one node, and its pull-down where it has one.

The variable is given the area as its master, so that it is created in
the same Tcl interpreter as the widgets that show it. A variable
constructed without one is created in the first interpreter of the
process instead, which is the wrong one as soon as the editor is not
the only Tk in the application: the widgets would then show nothing
and the callback below would never run.

**Arguments**:

- `parent` - Line of the node that is being shown.
- `row` - Node whose value these widgets edit.
- `model` - Model that the edits are written into.
- `changed` - What to do once an edit has reached the model, which is
  to show what the model says about it now.

<a id="edit_cfg_json_tk.tk_values.ValueWidgets._made_chooser"></a>

#### \_made\_chooser

```python
def _made_chooser(row: core.MemberRow) -> Optional[tkinter.Menubutton]
```

Return the pull-down of one node, for a node that has values.

**Arguments**:

- `row` - Node whose value these widgets edit.
  

**Returns**:

  The pull-down of the values that node takes, or None for a node
  whose values are not a set the editor knows the whole of.

<a id="edit_cfg_json_tk.tk_values.ValueWidgets.reached"></a>

#### reached

```python
@property
def reached() -> tkinter.Widget
```

Return the widget that a search gives the keyboard focus to.

It is whichever of the two is on the window, because a widget that is
out of the layout is one the user cannot see and cannot type in. A
node with no pull-down is its field, which is the only way it has.

<a id="edit_cfg_json_tk.tk_values.ValueWidgets.show_way"></a>

#### show\_way

```python
def show_way() -> None
```

Put the way of editing this value that the model asks for now.

It is the one a search would reach, because being on the window is
exactly what makes a widget the one a search reaches. The other one,
where there is another, is taken out of the layout rather than
destroyed, so that a field the user was typing into still holds what
they typed when they switch back to it.

<a id="edit_cfg_json_tk.tk_values.ValueWidgets.show_value"></a>

#### show\_value

```python
def show_value(text: str) -> None
```

Write the text that the model holds for this node.

Writing the text that is already there is not an edit, which is what
lets this be done after a validation pass without undoing the marks
that the pass has just set.

**Arguments**:

- `text` - Value of this node as the model holds it now.

<a id="edit_cfg_json_tk.tk_values.ValueWidgets._write_field"></a>

#### \_write\_field

```python
def _write_field(*trace_arguments: str) -> None
```

Write what these widgets show into the model, and show the state.

Tk reports a change of the variable and not of the widget, so this
reads the variable itself. Every change is written through, whichever
of the two widgets made it and including the ones that no key press
caused, such as a paste.

<a id="edit_cfg_json_tk.tk_values.ValueWidgets._left_field"></a>

#### \_left\_field

```python
def _left_field(*event: 'tkinter.Event[tkinter.Misc]') -> None
```

Ask the model about this node once its field has been left.

Leaving a field is when the user has moved on from it, and it is
therefore when the editor says whether what they typed means a value
of that member at all. Nothing is validated here: the whole
configuration is what a validation pass is about, and this is one
field answering for itself.

A pull-down needs no such moment. Every value it offers is a value
that member takes, so there is nothing for leaving it to find out.

<a id="edit_cfg_json_tk.tk_ask"></a>

# edit\_cfg\_json\_tk.tk\_ask

The questions this backend asks the user, and the words of each of them.

There are four of them — which file to write, what a new entry of a dict is to
be called, whether an existing file may be overwritten, and whether the changes
that have not been saved may be dropped — and they are here together rather
than in the modules that raise them, for the reason every other split of this
backend was made: one module of a thousand lines is one nobody reads to the
end. Keeping them together is also what makes it plain that this backend asks
the toolkit for all four of its questions, where the Textual one has to build a
screen for them.

One thing here is told rather than asked, which is what switching to a
pull-down had to replace. It is here because it is a dialog of the toolkit
like the four above it, and because what it says is the core's in exactly the
same way.

Nothing here decides *whether* a question is asked. Which file to write is
asked where the model has no destination, what a new entry is called where
`edit_cfg_json.MemberRow.offer` says a key is needed, whether a file may be
overwritten is `edit_cfg_json.overwrite_question`, and whether there is
anything to lose by closing is `edit_cfg_json.close_question`. All four are
the core's, so that the two backends cannot ask one user something and another
user nothing.

<a id="edit_cfg_json_tk.tk_ask.SAVE_AS_TITLE"></a>

#### SAVE\_AS\_TITLE

Title of the dialog that asks which file to write.

<a id="edit_cfg_json_tk.tk_ask.CONFIG_FILES"></a>

#### CONFIG\_FILES

What the dialog calls the files of the extension the application uses.

<a id="edit_cfg_json_tk.tk_ask.ALL_FILES"></a>

#### ALL\_FILES

What the dialog calls every other file.

<a id="edit_cfg_json_tk.tk_ask.ADD_KEY_TITLE"></a>

#### ADD\_KEY\_TITLE

Title of the dialog that asks what a new entry of a dict is called.

<a id="edit_cfg_json_tk.tk_ask.ADD_KEY_PROMPT"></a>

#### ADD\_KEY\_PROMPT

What that dialog asks, naming the member that is about to grow.

<a id="edit_cfg_json_tk.tk_ask.CLOSE_TITLE"></a>

#### CLOSE\_TITLE

Title of the dialog that asks whether the changes may be dropped.

<a id="edit_cfg_json_tk.tk_ask.OVERWRITE_TITLE"></a>

#### OVERWRITE\_TITLE

Title of the dialog that asks whether an existing file may be written.

<a id="edit_cfg_json_tk.tk_ask.REPLACED_TITLE"></a>

#### REPLACED\_TITLE

Title of the dialog that says what choosing the values did.

<a id="edit_cfg_json_tk.tk_ask._file_types"></a>

#### \_file\_types

```python
def _file_types(settings: core.Settings) -> list[tuple[str, str]]
```

Return what the dialog that asks for a file offers to filter by.

An application that enforces its extension has that one filter and no
other, because a name with another extension cannot be saved and a
dialog that offered to look for one would be inviting a refusal. An
application whose extension is a default offers it first and everything
else after it, because a name with another extension can be saved. An
application with no opinion offers nothing, which is what this dialog
did before there were settings at all.

**Arguments**:

- `settings` - What the application has decided about file names.
  

**Returns**:

  The file types of the dialog, empty when it has no opinion.

<a id="edit_cfg_json_tk.tk_ask.asked_file"></a>

#### asked\_file

```python
def asked_file(settings: core.Settings) -> str
```

Ask which file to write, with what the application uses offered first.

What the dialog offers is what the application decided: the extension it
uses for its configuration is the one the dialog adds to a name that has
none, and the one it offers to filter by.

**Arguments**:

- `settings` - What the application has decided about file names.
  

**Returns**:

  The file that was named, and nothing at all where the question was
  left unanswered.

<a id="edit_cfg_json_tk.tk_ask._answered_yes"></a>

#### \_answered\_yes

```python
def _answered_yes(title: str, question: str) -> bool
```

Put one question of the editor, and return what was answered.

The answer that changes nothing is the one the dialog starts on, so that a
user who answers without reading keeps what they have. The dialog is
modal, which is what makes a question a question: what is behind it cannot
be asked a second time while it is up.

**Arguments**:

- `title` - What the window of the dialog is called.
- `question` - What the core says is to be asked.
  

**Returns**:

  Whether the user answered yes.

<a id="edit_cfg_json_tk.tk_ask.may_close"></a>

#### may\_close

```python
def may_close(model: core.EditModel) -> bool
```

Return whether the editor may close, asking where there is a question.

Closing writes nothing, so a session with something in the buffer that
has not reached the file loses it. What is asked and whether there is
anything to ask about are the core's; putting the question is this
backend's, and the toolkit has a dialog for exactly this.

**Arguments**:

- `model` - Model that is about to be closed.
  

**Returns**:

  Whether the session may end, which is always so while there is
  nothing that closing would lose.

<a id="edit_cfg_json_tk.tk_ask.may_overwrite"></a>

#### may\_overwrite

```python
def may_overwrite(model: core.EditModel) -> bool
```

Return whether the save may write, asking where there is a question.

A save writes over whatever the destination holds, and what it holds may
be a configuration this session never read. Whether that is asked about at
all is the application's decision and whether there is anything to ask is
the model's; this puts the question the same way as the one above it.

The dialog that asks for a file is told not to ask this itself. The
toolkit offers to, and a question that one backend put and the other did
not would be exactly what the core owning the question exists to prevent.

**Arguments**:

- `model` - Model that is about to be saved.
  

**Returns**:

  Whether the file may be written, which is always so where saving
  overwrites nothing that this session did not write itself.

<a id="edit_cfg_json_tk.tk_ask.tell_replaced"></a>

#### tell\_replaced

```python
def tell_replaced(message: str) -> None
```

Say what giving the members a value they take had to replace.

This is the one thing here that is told rather than asked: there is
nothing to decide, because a pull-down cannot show a text that means no
value of its member and the member has already been given one. It is a
dialog all the same, because it is the one change of the buffer that the
user did not make and a line among the values would be read after the
values it is about.

**Arguments**:

- `message` - What the core says has to be told, one sentence per member.
  It is never empty: nothing is said where nothing was replaced.

<a id="edit_cfg_json_tk.tk_ask.asked_key"></a>

#### asked\_key

```python
def asked_key(row: core.MemberRow) -> Optional[str]
```

Ask what a new entry of one dict is to be called.

A new entry of a dict has to be called something, and nothing but the
person configuring the application knows what. A key the dict already
holds is asked about again rather than allowed to take the place of what
is there: the model refuses such a key, and an editor that let the
question be answered with one would be offering to lose an entry.

**Arguments**:

- `row` - Node that is about to be given an entry.
  

**Returns**:

  The key that was named, and None where the question was left
  unanswered or answered with nothing.

