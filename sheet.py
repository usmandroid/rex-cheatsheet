"""All cheatsheet content. Edit this, then run `make`: it rebuilds and tests.

Shortcut: (description, [(action, key), ...], tmux)
  Several pairs are alternatives ("or") unless the description has " / ".
  "arrows" expands to the action's .left/.right/.up/.down; "1-9" to nine digits.
  tmux is None or (key, start of the tmux command that key must be bound to).
Command: (description, command). UPPERCASE words are placeholders.
"""

START = ("Start here", "", [
    ("Command palette, find any action by name", [("client.palette.toggle", "shift+cmd+p")], None),
    ("Go to anything: pane, tab, session, agent", [("pane.go_to", "cmd+p")], None),
    ("Change / switch session", [("session.switch", "cmd+k")], ("s", "choose-tree")),
    ("Undo close, reopen the last closed pane", [("session.undo_close", "shift+cmd+t")], None),
    ("Activity: what is working, blocked, done", [("client.sidebar.activity.toggle", "cmd+.")], None),
])

SHORTCUTS = [
    START,
    ("Panes (splits)", "", [
        ("Split, best fit", [("pane.split.auto", "cmd+enter")], None),
        ("Split right", [("pane.split.right", "cmd+d")], ("%", "split-window -h")),
        ("Split down", [("pane.split.down", "shift+cmd+d")], ('"', "split-window")),
        ("Split in any direction", [("pane.split", "shift+cmd+arrows")], None),
        ("Focus pane in a direction", [("pane.focus", "alt+cmd+arrows")], ("Up", "select-pane -U")),
        ("Next / previous pane", [("pane.focus_next", "cmd+]"), ("pane.focus_previous", "cmd+[")], ("o", "select-pane -t :.+")),
        ("Back / forward through visited panes", [("client.navigate.back", "alt+cmd+["), ("client.navigate.forward", "alt+cmd+]")], None),
        ("Move pane in a direction", [("pane.move", "alt+shift+cmd+arrows")], None),
        ("Zoom, maximize and restore", [("pane.zoom", "shift+cmd+enter")], ("z", "resize-pane -Z")),
        ("Close pane, else tab, else window", [("client.close", "cmd+w")], ("x", "confirm-before -p \"kill-pane")),
    ]),
    ("Floating panes", "", [
        ("Float pane, or dock it again", [("pane.float", "alt+cmd+enter")], None),
        ("Minimize or restore one", [("pane.minimize_floating", "alt+cmd+m")], None),
        ("Minimize or restore all", [("pane.minimize_all_floating", "alt+shift+cmd+enter")], None),
    ]),
    ("Tabs", "", [
        ("New tab", [("client.tab.new", "cmd+t")], ("c", "new-window")),
        ("Close tab", [("client.tab.close", "alt+cmd+w")], ("&", "confirm-before -p \"kill-window")),
        ("Go to tab N", [("client.tab.goto", "cmd+1-9")], ("1", "select-window")),
        ("Next tab", [("client.tab.next", "ctrl+tab"), ("client.tab.next", "shift+cmd+]")], ("n", "next-window")),
        ("Previous tab", [("client.tab.previous", "ctrl+shift+tab"), ("client.tab.previous", "shift+cmd+[")], ("p", "previous-window")),
        ("Move tab back / forward", [("client.tab.move.backward", "ctrl+shift+up"), ("client.tab.move.forward", "ctrl+shift+down")], None),
        ("Mark tab unread, or read again", [("client.tab.unread", "alt+cmd+u")], None),
        ("Filter tabs", [("client.sidebar.filter.focus", "alt+cmd+f")], None),
    ]),
    ("Sessions and app windows", "", [
        ("New session", [("session.new", "cmd+n")], None),
        ("New session on another host", [("session.new.on_host", "alt+cmd+n")], None),
        ("Refresh sessions", [("session.refresh", "cmd+r")], None),
        ("New / close app window", [("client.window.new", "shift+cmd+n"), ("client.window.close", "shift+cmd+w")], None),
        ("Full screen", [("client.window.fullscreen.toggle", "ctrl+cmd+f")], None),
    ]),
    ("Scroll and search", "", [
        ("Jump to previous / next prompt", [("client.prompt.previous", "cmd+up"), ("client.prompt.next", "cmd+down")], None),
        ("Scroll page up / down", [("client.scroll.page_up", "cmd+pageup"), ("client.scroll.page_down", "cmd+pagedown")], None),
        ("Top / bottom of scrollback", [("client.scroll.top", "cmd+home"), ("client.scroll.bottom", "cmd+end")], None),
        ("Find", [("client.find.open", "cmd+f")], None),
        ("Find next / previous", [("client.find.next", "cmd+g"), ("client.find.previous", "shift+cmd+g")], None),
    ]),
    ("Copy mode", "vi-style keys, active after the first shortcut.", [
        ("Enter copy mode", [("pane.copy_mode.enter", "shift+cmd+c")], ("[", "copy-mode")),
        ("Left / down / up / right", [("pane.copy_mode.move", k) for k in "hjkl"], None),
        ("Word forward / back / end", [("pane.copy_mode.move", k) for k in "wbe"], None),
        ("Line start / end", [("pane.copy_mode.move", "0"), ("pane.copy_mode.move", "shift+4")], None),
        ("Top / bottom of history", [("pane.copy_mode.move", "g"), ("pane.copy_mode.move", "shift+g")], None),
        ("Half page up / down", [("pane.copy_mode.move", "ctrl+u"), ("pane.copy_mode.move", "ctrl+d")], None),
        ("Select characters / lines / block", [("pane.copy_mode.select", k) for k in ("v", "shift+v", "ctrl+v")], None),
        ("Search forward / back", [("pane.copy_mode.search", "/"), ("pane.copy_mode.search", "shift+/")], None),
        ("Next / previous match", [("pane.copy_mode.search_again", "n"), ("pane.copy_mode.search_again", "shift+n")], None),
        ("Copy (yank) and leave", [("pane.copy_mode.yank", "y"), ("pane.copy_mode.yank", "enter")], None),
        ("Leave without copying", [("pane.copy_mode.exit", "esc"), ("pane.copy_mode.exit", "q")], None),
    ]),
    ("Files, view, settings", "", [
        ("Go to directory", [("pane.go_to_directory", "shift+cmd+g")], None),
        ("Insert a file path at the cursor", [("pane.insert_path", "ctrl+cmd+i")], None),
        ("Quick Look files and links on screen", [("client.quick_look", "cmd+y")], None),
        ("Toggle sidebar", [("client.sidebar.toggle", "cmd+/")], None),
        ("Switch toolbar layout", [("client.tab_style.toggle", "shift+cmd+s")], None),
        ("Font bigger / smaller / reset", [("client.font.increase", "cmd+="), ("client.font.decrease", "cmd+-"), ("client.font.reset", "cmd+0")], None),
        ("Settings", [("client.settings", "cmd+,")], None),
    ]),
]

# Checked against `rex keymap`, i.e. the live init.lua.
MINE = [
    ("Reload config", [("client.config.reload", "shift+cmd+r")], None),
    ("Scroll half a page up / down", [("client.scroll.pages", "ctrl+up"), ("client.scroll.pages", "ctrl+down")], None),
]

# Checked to exist and to have no default key.
UNBOUND = [
    ("client.quick_terminal.toggle", "Drop a terminal over any app"),
    ("client.visibility.toggle", "Show or hide Rex from any app"),
    ("pane.new_floating", "Open a floating scratch pane"),
    ("pane.balance", "Even out all the splits"),
    ("pane.move_to_new_tab", "Turn a pane into its own tab"),
    ("pane.view_activity", "List running programs and agents"),
]

COMMANDS = [
    ("Sessions", "They keep running when you close the app.", [
        ("List sessions", "rex ls"),
        ("New session in a directory", "rex new NAME -c DIR"),
        ("Rename this session", "rex session rename NAME"),
        ("Kill a session and every program in it", "rex kill SESSION"),
    ]),
    ("Tabs", "The CLI calls a tab a window.", [
        ("New tab", "rex window new NAME"),
        ("List tabs", "rex window ls"),
        ("Go to the second tab", "rex focus 2"),
        ("Rename this tab", "rex window rename NAME"),
        ("Close a tab and all its panes", "rex window close TAB"),
    ]),
    ("Panes", "The CLI calls a pane a block.", [
        ("List panes and their IDs", "rex block ls"),
        ("Split right", "rex split"),
        ("Split below, using 30% of the space", "rex split --split=below --ratio 30"),
        ("Focus by direction, or next / prev", "rex focus left"),
        ("Toggle zoom", "rex zoom"),
        ("Swap two panes", "rex swap PANE OTHER"),
        ("Move a pane beside another", "rex move PANE right OTHER"),
        ("Close a pane", "rex block close PANE"),
    ]),
    ("Run commands", "Rex options go before --, your command after.", [
        ("Run in a new tab", "rex run -- CMD"),
        ("Run in a new pane beside this one", "rex split -- CMD"),
        ("Run in the background, keep focus here", "rex run --focus=false -- CMD"),
        ("Run, wait, return the exit status", "rex run --wait -- CMD"),
        ("Keep the pane open after it exits", "rex run --keep-open -- CMD"),
    ]),
    ("Control other panes", "PANE is a label or an ID.", [
        ("Type text, without pressing Return", "rex send -b PANE TEXT"),
        ("Press Return", "rex send-key -b PANE enter"),
        ("Interrupt the program", "rex send-key -b PANE ctrl+c"),
        ("Read its screen and scrollback", "rex capture -b PANE --trim"),
        ("Wait for its program to end", "rex wait PANE --for 10m"),
        ("Stream events as JSON", "rex events --json"),
    ]),
    ("Other machines", "", [
        ("Save a remote host", "rex hosts add NAME ssh://HOST"),
        ("Run any rex command on it", "rex -S HOST ls"),
        ("Copy files to it", "rex cp -r FILE HOST:DIR/"),
        ("Copy files from it", "rex cp -r HOST:FILE DIR"),
        ("Forward its port 3000 and open it", "rex -S HOST forward open 3000"),
        ("Forward a port, like ssh -L", "rex -S HOST forward new -L 8080:localhost:3000"),
        ("Open on the computer running the app", "rex open URL"),
    ]),
    ("Config, server, help", "", [
        ("Check init.lua for mistakes", "rex config check"),
        ("Reload init.lua, Rex does not watch it", "rex config reload"),
        ("List the keys my config binds", "rex keymap"),
        ("Find the app's label or ID", "rex client ls"),
        ("List every action you can bind", "rex -C CLIENT actions"),
        ("Where am I: session, tab, pane IDs", "rex whoami"),
        ("Server status and version", "rex server status"),
        ("Server logs", "rex server logs"),
        ("Stop the server and EVERY running program", "rex server stop"),
        ("Teach coding agents to use Rex", "rex skill setup"),
    ]),
]

SNIPPETS = [
    ("Bind and unbind", "Goes in ~/.config/rex/init.lua.", '''\
rex.bind("cmd+e", "pane.zoom")
rex.unbind("cmd+d")'''),
    ("tmux-style prefix", "Join keys with > to press them in sequence. Esc cancels.", '''\
rex.bind("ctrl+b>c", "client.tab.new")
rex.bind("ctrl+b>n", "client.tab.next")
rex.bind("ctrl+b>z", "pane.zoom")
rex.bind("ctrl+b>x", "pane.close")
-- Press twice to send a real ctrl+b
rex.bind("ctrl+b>ctrl+b", "pane.send_key",
  { key = "ctrl+b" })'''),
    ("Resize mode", "Cmd+R, then plain arrows until Esc. Replaces Refresh Sessions.", '''\
rex.mode("resize", { exclusive = true })
rex.bind("cmd+r", "client.mode.enter",
  { name = "resize" })
rex.bind("resize/left", "pane.resize",
  { direction = "left" })
rex.bind("resize/right", "pane.resize",
  { direction = "right" })
rex.bind("resize/up", "pane.resize",
  { direction = "up" })
rex.bind("resize/down", "pane.resize",
  { direction = "down" })
rex.bind("resize/=", "pane.balance")'''),
]
