This directory contains message files and configuration files for translating
jinfubrain to other languages. English is the original language; Simplified
Chinese (`cn`) and Slovenian (`si`) are available.

jinfubrain is translated using `trubar`, which is pip-installable.

### Language files

Three packages each carry their own `i18n` directory and message file:

- main package: `i18n/cn/msgs.jaml`
- canvas core: `jinfubrain-canvas-core/i18n/cn/msgs.jaml`
- widget base: `jinfubrain-widget-base/i18n/cn/msgs.jaml`

At install time, `setup.py` compiles these into `i18n/<Language>.json` and a
translated copy of the sources. At runtime, the language can be selected in two
places, both writing the same `application/language` setting:

- **Options -> Language** menu (a checkable submenu listing the available
  languages), or
- **Preferences -> General -> Language** combo box.

All three packages read this setting from the same QSettings location
(`psbsgic.si` / `jinfubrain`). Translations are compiled at install time, so a
change takes effect after restarting the application; the menu shows a notice
to that effect.

Chinese uses `jinfubraincanvas.localization.cn`, which provides the plural
helpers `plcn`, `plcn_sz` and `z_besedo` required by trubar's auto-import.
Chinese has no plural inflection, so these helpers return the base form.

### Updating translations

If CI tests report that the translation is out of date, you can update it if you wish.

From directory jinfu-brain, run `trubar collect -s jinfubrain i18n/cn/msgs.jaml` and see the changes in the message file, `i18n/cn/msgs.jaml` e.g. using `git diff`.

Message files are in [a simplified version of YAML](http://janezd.github.io/trubar/message-files/). Obsolete messages will be removed and new messages will be added. You will need to translate the latter or mark them as not needing translation. To do so, change `null`'s to:

- a translation,
- `true` if translation is OK for Chinese, but the string may need to be changed for some other languages,
- `false` if the string must not be translated, most often because it is a string literal.

When in doubt, do nothing and someone else will look into it some day.

### Translating jinfubrain

#### Preparation (only once)

1. Copy Jinfu-brain to another directory, say ~/dev/cn/jinfu-brain, or clone it from GitHub.
2. Create a virtual environment that uses jinfubrain from that directory.

#### Translating

1. Copy the newest jinfubrain sources to your new directory, e.g. ~/dev/cn/jinfu-brain.
2. `cd` to `i18n` and run `./trans.sh <language> <directory>`, e.g.  `./trans.sh cn ~/dev/cn/jinfu-brain`.
3. Activate the appropriate virtual environment and run jinfubrain.
