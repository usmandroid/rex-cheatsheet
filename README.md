# Rex cheatsheet

Shortcuts and commands for [Rex](https://www.superlogical.com/rex/docs), the
terminal multiplexer, on a Mac. Unofficial, and tested against Rex itself so it
doesn't list shortcuts or commands that don't exist.

- **[Read it here](rex-cheatsheet.md)**: one line per task, with tmux equivalents
- **[Print it](rex-cheatsheet.pdf)**: two A4 pages

Search it from the terminal:

```sh
grep -i zoom rex-cheatsheet.md
```

## Start with these

| Shortcut | What it does |
| --- | --- |
| `Cmd+P` | Go to any pane, tab, session or agent |
| `Cmd+Shift+P` | Find any action by name |
| `Cmd+K` | Switch session |
| `Cmd+Enter` | Split the pane whichever way fits best |
| `Cmd+Shift+T` | Reopen the last closed pane |

## Change it

Edit `sheet.py`, then run `make`. Don't edit the `.md`, `.html` or `.pdf` files,
because they are generated from it.

```sh
make           # rebuild and test
make test      # test only
make refresh   # download Rex's latest shortcut list, then rebuild and test
```

`MINE` in `sheet.py` lists my own bindings. Replace them with yours, or the test
that compares them with your `init.lua` will fail.

You need:

- Rex, with the app open
- Python 3.9 or later, with no extra packages
- Google Chrome, to make the PDF (set `CHROME` if it isn't in `/Applications`)
- tmux and poppler, for the tests: `brew install tmux poppler`

## What the tests check

| Content | Checked against |
| --- | --- |
| Default shortcuts | [Rex's shortcut reference](https://www.superlogical.com/rex/docs/reference/mac-actions), saved in `reference/` |
| Action names | The running Rex app |
| Commands | `rex --help`: subcommand, flags and number of arguments |
| My bindings | `rex keymap` |
| `init.lua` snippets | `rex config check` |
| tmux equivalents | A clean tmux with no config |
| PDF | Two pages, nothing cut off |

The tests don't press the keys or run the commands, and the descriptions are
written by hand.

## Links

- [Rex](https://www.superlogical.com/rex) and its [docs](https://www.superlogical.com/rex/docs)
- [Keyboard shortcuts](https://www.superlogical.com/rex/docs/customize/keyboard-shortcuts) and [key sequences](https://www.superlogical.com/rex/docs/customize/key-sequences), for changing the keys
- [CLI commands](https://www.superlogical.com/rex/docs/reference/cli)
- [Lua API](https://www.superlogical.com/rex/docs/reference/lua), for `init.lua`
- [Changelog](https://www.superlogical.com/rex/changelog)
- [tmux wiki](https://github.com/tmux/tmux/wiki)

## Acknowledgements

- [Superlogical](https://www.superlogical.com/rex), for Rex and for the docs this cheatsheet is checked against
- [GitHub's Git cheat sheet](https://education.github.com/git-cheat-sheet-education.pdf), which inspired the printable layout
- [Moshi's Rex cheat sheet](https://getmoshi.app/articles/rex-cheatsheet), a longer guide that also covers remote hosts and troubleshooting
- [Claude Code](https://claude.com/claude-code), which helped write the generator and tests

## License

[MIT](LICENSE), except `reference/mac-actions.md`. That file is a copy of a page
from Rex's docs, belongs to Superlogical, and is here only for the tests.

This project isn't affiliated with or endorsed by Superlogical.
