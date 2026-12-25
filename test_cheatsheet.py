"""Fail if the cheatsheet has a shortcut, command or snippet Rex does not have.

Nothing here runs a listed command: commands are checked against `--help`.
"""
import functools, json, re, shlex, subprocess, tempfile, unittest
import build, sheet

def run(*a, **kw): return subprocess.run(a, capture_output=True, text=True, timeout=30, **kw)

# ---- official shortcut reference
def load_docs(text):
    docs = {}
    for line in text.splitlines():
        cells = re.split(r"(?<!\\) \| ", line.strip().strip("|"))
        name = re.match(r"\s*`([a-z_.]+)`", cells[1]) if line.startswith("| <span") and len(cells) > 2 else None
        if name:
            raw = re.findall(r"`([^`]+)`", cells[2])
            docs[name[1]] = {norm(k) for k in raw}
    return docs

def norm(key):
    p = re.sub(r"\[Digit(\d)\]", r"\1", key.lower() if "[" not in key[:-1] else key).split("+")
    return "+".join(sorted(p[:-1]) + p[-1:])

DOCS = load_docs(build.DOCS.read_text())

def expand(action, key):
    if key.endswith("arrows"): return [(f"{action}.{d}", key.replace("arrows", d)) for d in ("left", "right", "up", "down")]
    if key.endswith("1-9"): return [(action, key[:-3] + str(n)) for n in range(1, 10)]
    return [(action, key)]

def shortcut_error(action, key):
    if action not in DOCS: return f"no such action: {action}"
    if norm(key) not in DOCS[action]: return f"{action} is on {sorted(DOCS[action])}, not {key}"

# ---- the CLI's own help
@functools.lru_cache(None)
def help_for(path): return run("rex", *path, "--help").stdout

def flags_in(text):
    found = {}
    for short, long, meta in re.findall(r"^\s+(?:(-\w), +)?(--[\w-]+)(?: ([A-Z]+))?(?=\s|$)", text, re.M):
        found[long] = bool(meta)
        if short: found[short] = bool(meta)
    return found

def usage(path):
    m = re.search(r"^Usage:\n\s+(.+)$", help_for(path), re.M)
    return m[1] if m else ""

def command_error(cmd):
    words = shlex.split(cmd)
    if words[0] != "rex": return "not a rex command"
    words = words[1:words.index("--")] if "--" in words else words[1:]
    path, args, flags, i = (), [], dict(flags_in(help_for(()))), 0
    while i < len(words):
        w = words[i]; i += 1
        if w.startswith("-"):
            name, eq, value = w.partition("=")
            if name not in flags: return f"unknown flag {name} for rex {' '.join(path)}"
            if flags[name] and not eq:
                if i == len(words): return f"{name} needs a value"
                value = words[i]; i += 1
            if flags[name] and re.fullmatch("[a-z]+", value) and not re.search(rf"\b{value}\b", help_for(path)):
                return f"{name} does not take {value}"
        elif not args and (usage(path + (w,)) + " ").startswith(" ".join(("rex",) + path + (w,)) + " "):
            path += (w,); flags.update(flags_in(help_for(path)))
        else: args.append(w)
    use = usage(path)
    if not path or "[command]" in use: return f"no such subcommand: {cmd}"
    # Argument count, from the usage line.
    spec = re.sub(r"\[?-- COMMAND\.\.\.\]?|\[flags\]|\[-\w\]", "", use[len(" ".join(("rex",) + path)):])
    spec = re.sub(r"\(.*\)", "TARGET", spec).split()
    need = sum(not s.startswith("[") for s in spec)
    most = 99 if any("..." in s for s in spec) else len(spec)
    if not need <= len(args) <= most: return f"takes {' '.join(spec) or 'no arguments'}, got {args}"
    for a in args:
        if re.fullmatch("[a-z]+", a) and not re.search(rf"\b{a}\b", help_for(path)): return f"does not accept {a}"

def all_shortcuts():
    for _, _, rows in sheet.SHORTCUTS:
        for desc, keys, _ in rows:
            for a, k in keys:
                for pair in expand(a, k): yield (desc,) + pair

def app_actions():
    clients = json.loads(run("rex", "client", "ls", "--json").stdout)["clients"]
    app = [c["client_id"] for c in clients if c.get("info", {}).get("kind") == "app"]
    if not app: raise unittest.SkipTest("open the Rex app to check its actions")
    return {a["name"] for a in json.loads(run("rex", "-C", app[0], "actions", "--json").stdout)["actions"]}

class Shortcuts(unittest.TestCase):
    def test_reference_parsed(self):
        self.assertGreater(len(DOCS), 100)

    def test_every_shortcut_is_an_official_default(self):
        for desc, action, key in all_shortcuts():
            with self.subTest(desc, key=key): self.assertIsNone(shortcut_error(action, key))

    def test_unbound_actions_really_have_no_default(self):
        for action, _ in sheet.UNBOUND:
            with self.subTest(action): self.assertEqual(DOCS.get(action), set())

    def test_every_action_exists_in_the_running_app(self):
        used = {a for _, a, _ in all_shortcuts()} | {a for a, _ in sheet.UNBOUND} | {a for _, ks, _ in sheet.MINE for a, _ in ks}
        self.assertEqual(used - app_actions(), set())

    def test_my_bindings_match_live_config_exactly(self):
        live = {(b["action"], norm(k)) for b in json.loads(run("rex", "keymap", "--json").stdout)["bindings"] for k in b["keys"]}
        self.assertEqual({(a, norm(k)) for _, ks, _ in sheet.MINE for a, k in ks}, live)

    def test_tmux_equivalents_match_stock_tmux(self):
        sock = "rexsheet-test"  # private server, no config: never touches real sessions
        r = run("tmux", "-L", sock, "-f", "/dev/null", "start-server", ";", "list-keys", "-T", "prefix")
        bound = {}
        for line in r.stdout.splitlines():
            m = re.match(r"bind-key\s+(?:-r\s+)?-T prefix\s+(\S+)\s+(.*)", line)
            if m: bound[m[1].lstrip("\\") or "\\"] = m[2]
        for _, _, rows in sheet.SHORTCUTS:
            for desc, _, tmux in rows:
                if tmux:
                    with self.subTest(desc): self.assertTrue(bound.get(tmux[0], "").startswith(tmux[1]), bound.get(tmux[0]))

class Commands(unittest.TestCase):
    def test_every_command(self):
        for _, _, rows in sheet.COMMANDS:
            for _, cmd in rows:
                with self.subTest(cmd): self.assertIsNone(command_error(cmd))

    def test_snippets_load_and_use_real_actions(self):
        real = app_actions()
        for title, _, code in sheet.SNIPPETS:
            with self.subTest(title), tempfile.NamedTemporaryFile("w", suffix=".lua") as f:
                f.write(code); f.flush()
                r = run("rex", "config", "check", "--json", f.name)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertEqual(set(re.findall(r'"((?:pane|client|session)\.[\w.]+)"', code)) - real, set())

class CheckersCatchFakes(unittest.TestCase):
    def test_fake_commands(self):
        for cmd in ("rex teleport", "rex window teleport", "rex window", "rex split --sideways", "rex split --split=diagonal",
                    "rex kill", "rex swap PANE", "rex zoom ONE TWO", "rex move PANE sideways OTHER", "rex capture -b"):
            with self.subTest(cmd): self.assertIsNotNone(command_error(cmd))

    def test_fake_shortcuts(self):
        self.assertIsNotNone(shortcut_error("pane.zoom", "cmd+z"))
        self.assertIsNotNone(shortcut_error("pane.teleport", "cmd+d"))

class Output(unittest.TestCase):
    def test_files_match_the_source(self):
        self.assertEqual(build.MD.read_text(), build.render_md(), "run make")
        self.assertEqual(build.HTML.read_text(), build.render_html(), "run make")

    def test_pdf_is_two_pages_with_nothing_cut_off(self):
        self.assertRegex(run("pdfinfo", str(build.PDF)).stdout, r"Pages:\s+2\b")
        text = run("pdftotext", "-layout", str(build.PDF), "-").stdout
        flat = re.sub(r"\s+", " ", text)
        for _, _, rows in sheet.COMMANDS:
            for _, cmd in rows: self.assertIn(cmd, flat)
        box = run("pdftotext", "-bbox", str(build.PDF), "-").stdout
        xs = [float(x) for x in re.findall(r'<word .*?xMax="([\d.]+)"', box)]
        ys = [float(y) for y in re.findall(r'<word .*?yMax="([\d.]+)"', box)]
        self.assertGreater(len(xs), 500)
        self.assertLess(max(xs), 842 - 25); self.assertLess(max(ys), 595 - 15)

if __name__ == "__main__": unittest.main()
