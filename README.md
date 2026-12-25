# Rex cheatsheet

Mac shortcuts, CLI commands and tmux equivalents for
[Rex](https://www.superlogical.com/rex), the terminal multiplexer from
Superlogical. Every shortcut and command is tested against Rex's docs and CLI,
so nothing here is made up.

**[View online](https://usmandroid.github.io/rex-cheatsheet/)** ·
**[Print the PDF](rex-cheatsheet.pdf)** ·
**[Markdown, with tmux equivalents](rex-cheatsheet.md)**

[![Page 1 of the Rex cheatsheet, listing keyboard shortcuts](preview.png)](https://usmandroid.github.io/rex-cheatsheet/)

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

Edit `sheet.py`, then run `make`. It generates `rex-cheatsheet.md`,
`index.html`, `rex-cheatsheet.pdf` and `preview.png`, so don't edit those.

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
- poppler, for the preview image and tests, and tmux, for the tests: `brew install poppler tmux`

## What the tests check

| Content | Checked against |
| --- | --- |
| Default shortcuts | [Rex's shortcut reference](https://www.superlogical.com/rex/docs/reference/mac-actions), downloaded to `reference/` |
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

## More from the Rex community

- [Devhints Rex cheatsheet](https://devhints.io/rex): another good quick reference, which also covers installing Rex and targeting sessions and panes from scripts
- [A deep dive into Rex](https://flaviocopes.com/rex/) by Flavio Copes
- [Rex terminal guide](https://www.vimninja.com/guides/rex-terminal) by VimNinja
- [rex-config](https://github.com/makyinmars/rex-config): tmux-style keys with a `Ctrl+L` leader and Vim navigation
- [rexmacs](https://github.com/millionco/rexmacs): Emacs key bindings

## Acknowledgements

- [Moshi's Rex cheat sheet](https://getmoshi.app/articles/rex-cheatsheet) by Joel, which came first and helped decide what to cover here. It goes further on remote hosts, installing, agents and troubleshooting, so read it too.
- [Superlogical](https://www.superlogical.com/rex), for Rex and for the docs this cheatsheet is checked against
- [GitHub's Git cheat sheet](https://education.github.com/git-cheat-sheet-education.pdf), which inspired the printable layout
- [Claude Code](https://claude.com/claude-code), which helped write the generator and tests

## License

[MIT](LICENSE)

This project isn't affiliated with or endorsed by Superlogical.
