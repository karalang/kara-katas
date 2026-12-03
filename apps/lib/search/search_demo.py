"""The search demo in plain Python: the same globs, .gitignore rules, walk,
searcher and command line as the Kara library, over the same tree, with
Python's `re` as the regex engine. Its output is expected.out."""

import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile


# -- globs --------------------------------------------------------------

class GlobError(Exception):
    def __init__(self, glob, reason):
        self.glob, self.reason = glob, reason

    def __str__(self):
        return f"glob '{self.glob}': {self.reason}"


def parse_glob(chars, i, nested):
    out = []
    while i < len(chars):
        c = chars[i]
        if nested and c in ",}":
            return out, i
        if c == "\\":
            if i + 1 == len(chars):
                raise ValueError("dangling '\\'")
            out.append(("char", chars[i + 1]))
            i += 2
        elif c == "?":
            out.append(("any",))
            i += 1
        elif c == "*":
            double = i + 1 < len(chars) and chars[i + 1] == "*"
            whole = i == 0 or chars[i - 1] == "/"
            if double and whole and i + 2 == len(chars):
                if i == 0:
                    out.append(("all",))
                else:
                    out.pop()
                    out.append(("rest",))
                i += 2
            elif double and whole and chars[i + 2] == "/":
                out.append(("recursive",))
                i += 3
            else:
                out.append(("star",))
                i += 2 if double else 1
        elif c == "[":
            token, i = parse_class(chars, i)
            out.append(token)
        elif c == "{":
            if nested:
                raise ValueError("nested '{'")
            alts = []
            j = i + 1
            while True:
                alt, end = parse_glob(chars, j, True)
                alts.append(alt)
                if end == len(chars):
                    raise ValueError("unclosed '{'")
                j = end + 1
                if chars[end] == "}":
                    break
            out.append(("alt", alts))
            i = j
        else:
            out.append(("char", c))
            i += 1
    return out, i


def parse_class(chars, start):
    i = start + 1
    negated = False
    if i < len(chars) and chars[i] in "!^":
        negated = True
        i += 1
    ranges = []
    first = True
    while True:
        if i >= len(chars):
            raise ValueError("unclosed character class")
        lo = chars[i]
        if lo == "]" and not first:
            return ("class", negated, ranges), i + 1
        first = False
        if i + 2 < len(chars) and chars[i + 1] == "-" and chars[i + 2] != "]":
            hi = chars[i + 2]
            if hi < lo:
                raise ValueError(f"invalid range '{lo}-{hi}'")
            ranges.append((lo, hi))
            i += 3
        else:
            ranges.append((lo, lo))
            i += 1


def glob_match(tokens, text, at):
    if not tokens:
        return at == len(text)
    tok, rest = tokens[0], tokens[1:]
    kind = tok[0]
    if kind == "char":
        return at < len(text) and text[at] == tok[1] and glob_match(rest, text, at + 1)
    if kind == "any":
        return at < len(text) and text[at] != "/" and glob_match(rest, text, at + 1)
    if kind == "class":
        if at >= len(text) or text[at] == "/":
            return False
        c = text[at]
        inside = any(lo <= c <= hi for lo, hi in tok[2])
        return inside != tok[1] and glob_match(rest, text, at + 1)
    if kind == "star":
        end = at
        while True:
            if glob_match(rest, text, end):
                return True
            if end == len(text) or text[end] == "/":
                return False
            end += 1
    if kind == "recursive":
        if glob_match(rest, text, at):
            return True
        return any(text[i] == "/" and glob_match(rest, text, i + 1) for i in range(at, len(text)))
    if kind == "rest":
        return at + 1 < len(text) and text[at] == "/" and glob_match(rest, text, len(text))
    if kind == "all":
        return glob_match(rest, text, len(text))
    if kind == "alt":
        return any(glob_match(alt + rest, text, at) for alt in tok[1])
    raise AssertionError(kind)


class Glob:
    def __init__(self, text):
        try:
            self.tokens, _ = parse_glob(list(text), 0, False)
        except ValueError as e:
            raise GlobError(text, str(e))
        self.text = text

    def has_slash(self):
        return "/" in self.text

    def is_match(self, path):
        return glob_match(self.tokens, list(path), 0)


# -- .gitignore ---------------------------------------------------------

NONE, IGNORE, WHITELIST = "none", "ignore", "whitelist"


def lines_of(text):
    """Rust's str::lines: split on \\n, no last empty line, drop a \\r."""
    parts = text.split("\n")
    if parts and parts[-1] == "":
        parts.pop()
    return [p[:-1] if p.endswith("\r") else p for p in parts]


class Gitignore:
    def __init__(self, d, text):
        self.dir = d
        self.rules = []
        for raw in lines_of(text):
            line = raw.rstrip()
            if not line or line.startswith("#"):
                continue
            negated = line.startswith("!")
            pat = line[1:] if negated else line
            dir_only = pat.endswith("/")
            if dir_only:
                pat = pat[:-1]
            anchored = "/" in pat
            if pat.startswith("/"):
                pat = pat[1:]
            self.rules.append((Glob(pat), negated, dir_only, anchored))

    def verdict(self, path, is_dir):
        if self.dir == "":
            rel = path
        else:
            if not path.startswith(self.dir + "/"):
                return NONE
            rel = path[len(self.dir) + 1:]
        name = rel.rsplit("/", 1)[-1]
        for glob, negated, dir_only, anchored in reversed(self.rules):
            if dir_only and not is_dir:
                continue
            if glob.is_match(rel if anchored else name):
                return WHITELIST if negated else IGNORE
        return NONE


# -- the walk -----------------------------------------------------------

class WalkReadError(Exception):
    def __init__(self, rel):
        self.rel = rel


def join(root, rel):
    return root if rel == "" else f"{root}/{rel}"


class Walker:
    def __init__(self, root, hidden, ignore, max_depth, globs):
        self.root, self.hidden, self.ignore, self.max_depth = root, hidden, ignore, max_depth
        self.overrides = []
        for g in globs:
            if g.startswith("!"):
                self.overrides.append((Glob(g[1:]), False))
            else:
                self.overrides.append((Glob(g), True))

    def files(self):
        out = []
        self.visit("", 0, [], out)
        return out

    def visit(self, rel, depth, ignores, out):
        d = join(self.root, rel)
        pushed = False
        if self.ignore:
            try:
                with open(f"{d}/.gitignore", encoding="utf-8") as f:
                    text = f.read()
            except OSError:
                text = None
            if text is not None:
                ignores.append(Gitignore(rel, text))
                pushed = True
        try:
            names = sorted(os.listdir(d))  # code point order = UTF-8 byte order
        except OSError:
            raise WalkReadError(rel)
        for name in names:
            if not self.hidden and name.startswith("."):
                continue
            path = name if rel == "" else f"{rel}/{name}"
            try:
                st = os.lstat(join(self.root, path))
            except OSError:
                continue
            if stat.S_ISLNK(st.st_mode):
                continue
            is_dir = stat.S_ISDIR(st.st_mode)
            if self.skipped(path, name, is_dir, ignores):
                continue
            if is_dir:
                if self.max_depth is None or depth + 1 < self.max_depth:
                    self.visit(path, depth + 1, ignores, out)
            else:
                out.append(path)
        if pushed:
            ignores.pop()

    def skipped(self, path, name, is_dir, ignores):
        decided = None
        for glob, include in self.overrides:
            if glob.is_match(path if glob.has_slash() else name):
                decided = include
        if decided is not None:
            return not decided
        if not is_dir and any(inc for _, inc in self.overrides):
            return True
        for gi in reversed(ignores):
            v = gi.verdict(path, is_dir)
            if v == IGNORE:
                return True
            if v == WHITELIST:
                return False
        return False


# -- the searcher -------------------------------------------------------

class SearchError(Exception):
    pass


class Options:
    def __init__(self):
        self.pattern = ""
        self.root = "."
        self.ignore_case = self.word = self.fixed = self.invert = False
        self.count = self.files_with_matches = self.only_matching = False
        self.line_number = self.column = False
        self.context = 0
        self.max_count = None
        self.hidden = self.no_ignore = False
        self.max_depth = None
        self.globs = []
        self.list_files = False
        self.pre = None
        self.pre_glob = None
        self.stats = False


class Report:
    def __init__(self):
        self.lines, self.errors = [], []
        self.files_searched = self.files_matched = self.matched_lines = self.binary_skipped = 0

    def exit_code(self):
        if self.errors:
            return 2
        return 0 if self.files_matched > 0 else 1

    def stats(self):
        return (f"{self.files_searched} files searched, {self.files_matched} matched, "
                f"{self.matched_lines} matched lines, {self.binary_skipped} binary skipped")


def build_regex(o):
    pat = re.escape(o.pattern) if o.fixed else o.pattern
    if o.word:
        pat = rf"\b(?:{pat})\b"
    if o.ignore_case:
        pat = "(?i)" + pat
    try:
        return re.compile(pat)
    except re.error:
        raise SearchError(f"invalid pattern '{o.pattern}'")


def decode(data):
    if b"\0" in data:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def run_pre(cmd, root, path):
    try:
        p = subprocess.run([cmd, path], cwd=root, capture_output=True)
    except OSError:
        raise SearchError(f"pre command did not run on {path}")
    if p.returncode != 0:
        if p.returncode < 0:
            raise SearchError(f"pre command failed on {path} with exit None")
        raise SearchError(f"pre command failed on {path} with exit {p.returncode}")
    return decode(p.stdout)


def byte_col(line, start):
    return len(line[:start].encode("utf-8"))


def prefix(o, path, line, col, sep):
    s = path + sep
    if o.line_number:
        s += f"{line + 1}{sep}"
    if o.column and sep == ":":
        s += f"{col + 1}{sep}"
    return s


def search_text(o, rx, path, text, report, grouped):
    lines = lines_of(text)
    selected = []
    for i, line in enumerate(lines):
        if (rx.search(line) is not None) != o.invert:
            if o.max_count is not None and len(selected) == o.max_count:
                break
            selected.append(i)
    if not selected:
        return grouped
    report.files_matched += 1
    report.matched_lines += len(selected)
    if o.files_with_matches:
        report.lines.append(path)
        return grouped
    if o.count:
        report.lines.append(f"{path}:{len(selected)}")
        return grouped
    if o.only_matching and not o.invert:
        for i in selected:
            for m in rx.finditer(lines[i]):
                report.lines.append(prefix(o, path, i, byte_col(lines[i], m.start()), ":") + m.group(0))
        return grouped
    printed_to = None
    chosen = set(selected)
    for i in selected:
        start = max(i - o.context, 0)
        end = min(i + o.context + 1, len(lines))
        if printed_to is not None and start <= printed_to:
            frm = printed_to
        else:
            if o.context > 0 and grouped:
                report.lines.append("--")
            frm = start
        for j in range(frm, end):
            hit = j in chosen
            col = 0
            if hit and not o.invert:
                m = rx.search(lines[j])
                col = byte_col(lines[j], m.start()) if m else 0
            sep = ":" if hit else "-"
            report.lines.append(prefix(o, path, j, col, sep) + lines[j])
        printed_to = max(end, printed_to or 0)
        grouped = True
    return grouped


def file_name(path):
    return path.rsplit("/", 1)[-1]


def run(o):
    try:
        walker = Walker(o.root, o.hidden, not o.no_ignore, o.max_depth, o.globs)
        files = walker.files()
    except GlobError as e:
        raise SearchError(str(e))
    except WalkReadError as e:
        raise SearchError(f"cannot read directory '{e.rel or '.'}'")
    report = Report()
    if o.list_files:
        report.lines.extend(files)
        report.files_matched = len(files)
        return report
    rx = build_regex(o)
    try:
        pre_glob = Glob(o.pre_glob) if o.pre_glob is not None else None
    except GlobError as e:
        raise SearchError(str(e))
    grouped = False
    for path in files:
        use_pre = o.pre is not None and (pre_glob is None or pre_glob.is_match(file_name(path)))
        if use_pre:
            try:
                text = run_pre(o.pre, o.root, path)
            except SearchError as e:
                report.errors.append(str(e))
                continue
        else:
            try:
                with open(f"{o.root}/{path}", "rb") as f:
                    data = f.read()
            except OSError:
                report.errors.append(f"cannot read {path}")
                continue
            text = decode(data)
        if text is None:
            report.binary_skipped += 1
            continue
        report.files_searched += 1
        grouped = search_text(o, rx, path, text, report, grouped)
    return report


# -- the command line -----------------------------------------------------

def parse_args(args):
    o = Options()
    positional = []
    i = 0

    def take(flag):
        nonlocal i
        i += 1
        if i >= len(args):
            raise SearchError(f"usage: {flag} needs a value")
        return args[i]

    def number(s, flag):
        if not s.isdigit() or not s.isascii():
            raise SearchError(f"usage: {flag} takes a number, not '{s}'")
        return int(s)

    flags = {"-i": "ignore_case", "-w": "word", "-F": "fixed", "-v": "invert", "-c": "count",
             "-l": "files_with_matches", "-o": "only_matching", "-n": "line_number",
             "--hidden": "hidden", "--no-ignore": "no_ignore", "--files": "list_files",
             "--stats": "stats"}
    while i < len(args):
        a = args[i]
        if a in flags:
            setattr(o, flags[a], True)
        elif a == "--column":
            o.column = o.line_number = True
        elif a == "-C":
            o.context = number(take(a), a)
        elif a == "-m":
            o.max_count = number(take(a), a)
        elif a == "--max-depth":
            o.max_depth = number(take(a), a)
        elif a == "-g":
            o.globs.append(take(a))
        elif a == "--pre":
            o.pre = take(a)
        elif a == "--pre-glob":
            o.pre_glob = take(a)
        elif a.startswith("-") and len(a) > 1:
            raise SearchError(f"usage: unknown flag {a}")
        else:
            positional.append(a)
        i += 1
    rest = iter(positional)
    if not o.list_files:
        o.pattern = next(rest, None)
        if o.pattern is None:
            raise SearchError("usage: no pattern given")
    root = next(rest, None)
    if root is not None:
        o.root = root
    extra = next(rest, None)
    if extra is not None:
        raise SearchError(f"usage: unexpected argument {extra}")
    return o


# -- the demo -------------------------------------------------------------

TREE = [
    (".gitignore", "# build outputs\ntarget/\n*.log\n!keep.log\n/build\ndocs/**/draft*\n\\#notes\n"),
    (".hidden/notes.txt", "hidden fn note\n"),
    ("#notes", "fn in an ignored file named with a hash\n"),
    ("README.md", "# Demo project\n\nA tree to search. Version 1.4.2.\n"),
    ("docs.txt", "see docs/ for more\n"),
    ("src/main.rs",
     "use std::collections::HashMap;\n\nfn main() {\n    let args: Vec<String> = std::env::args().collect();\n"
     "    let id = parse_id(&args[1]).unwrap();\n    // TODO: handle a missing id\n"
     "    println!(\"user {}\", id);\n}\n\nfn parse_id(s: &str) -> Result<u32, String> {\n"
     "    s.parse().map_err(|e| format!(\"bad id: {}\", e))\n}\n"),
    ("src/lib.rs",
     "pub mod util;\n\npub fn version() -> &'static str {\n    \"1.4.2\"\n}\n\n"
     "pub fn valid_id(id: u32) -> bool {\n    id > 0 && id < 10_000\n}\n"),
    ("src/util/strings.rs",
     "/// Pads `s` to `width` with spaces.\npub fn pad(s: &str, width: usize) -> String {\n"
     "    let mut out = s.to_string();\n    while out.len() < width {\n        out.push(' ');\n"
     "    }\n    out\n}\n\npub fn identity(x: i32) -> i32 {\n    x\n}\n// todo: unicode width\n"),
    ("src/util/.gitignore", "generated_*.rs\n"),
    ("src/util/generated_table.rs", "pub const TABLE: [u8; 4] = [1, 2, 3, 4]; // fn not a function\n"),
    ("target/debug/out.txt", "fn compiled output error\n"),
    ("build/script.sh", "echo error building\n"),
    ("sub/build/notes.txt", "this build dir is not at the root, so it is searched\nerror: none\n"),
    ("logs/app.log", "2026-12-01 error: disk 93.5% full\n"),
    ("logs/keep.log", "2026-12-02 error: retry 3 of 5 after 2.5s\n"),
    ("docs/README.md", "# Docs\n\nVersion 1.4.2 notes. See guide/intro.md.\n\nlet x = 1;\nlet y = 2;\n"),
    ("docs/guide/intro.md",
     "Intro\n\nThe café serves naïve tests: a.b(c) is literal here.\nlet z = value.unwrap();\n"
     "next line\n\nfar line\nlast.unwrap() call\n"),
    ("docs/guide/draft-1.md", "draft: error everywhere\n"),
    ("docs/café.md", "# Café\n\nMenu 2.0 and TODO items.\n"),
    ("data/upper.up", "please shout this\nquietly\n"),
    ("data/bad.up", "this one fails\n"),
]

PRE_SCRIPT = ("#!/bin/sh\ncase \"$1\" in\n  *bad*) echo \"cannot convert $1\" >&2; exit 3 ;;\nesac\n"
              "tr 'a-z' 'A-Z' < \"$1\"\n")

QUERIES = [
    ["--files", "$ROOT"],
    ["--files", "--hidden", "$ROOT"],
    ["--files", "--no-ignore", "$ROOT"],
    ["--files", "--max-depth", "1", "$ROOT"],
    ["--files", "-g", "*.rs", "$ROOT"],
    ["--files", "-g", "!src/**", "-g", "!*.md", "$ROOT"],
    ["--files", "-g", "**/{guide,util}/*", "$ROOT"],
    ["-n", r"fn \w+\(", "$ROOT"],
    ["-i", "todo", "$ROOT"],
    ["-w", "-n", "id", "$ROOT"],
    ["-c", "-v", r"^\s*$", "$ROOT"],
    ["-l", "error", "$ROOT"],
    ["-o", "-n", r"\d+\.\d+", "$ROOT"],
    ["-F", "-n", "a.b(c)", "$ROOT"],
    ["-n", "-C", "1", "unwrap", "$ROOT"],
    ["--column", "café|naïve", "$ROOT"],
    ["-m", "1", "-n", "let", "$ROOT"],
    ["-n", "-g", "*.up", "SHOUT", "$ROOT"],
    ["-n", "--pre", "$PRE", "--pre-glob", "*.up", "SHOUT", "$ROOT"],
    ["--stats", "-c", "fn", "$ROOT"],
    ["(unclosed", "$ROOT"],
    ["--files", "-g", "[z-a]", "$ROOT"],
    ["-x", "$ROOT"],
    ["-C", "two", "x", "$ROOT"],
    ["fn", "$ROOT/missing"],
]


def build(root, pre):
    for path, text in TREE:
        full = f"{root}/{path}"
        os.makedirs(full.rsplit("/", 1)[0], exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    with open(f"{root}/data/blob.bin", "wb") as f:
        f.write(bytes([0x7F, ord("E"), ord("L"), ord("F"), 0, 1, 2, ord("f"), ord("n"), ord(" "), ord("x")]))
    os.symlink("src", f"{root}/link_to_src")
    os.makedirs(f"{root}/tools", exist_ok=True)
    with open(pre, "w", encoding="utf-8", newline="") as f:
        f.write(PRE_SCRIPT)
    os.chmod(pre, 0o755)


def main():
    root = f"{tempfile.gettempdir()}/search-demo-py-{os.getpid()}"
    pre = f"{root}/tools/upcase.sh"
    shutil.rmtree(root, ignore_errors=True)
    build(root, pre)
    out = []
    for query in QUERIES:
        args = [a.replace("$ROOT", root).replace("$PRE", pre) for a in query]
        out.append("== search " + " ".join(query))
        try:
            o = parse_args(args)
            report = run(o)
            out.extend(report.lines)
            out.extend(f"search: {e}" for e in report.errors)
            if o.stats:
                out.append(report.stats())
            code = report.exit_code()
        except SearchError as e:
            out.append("search: " + str(e).replace(root, "$ROOT"))
            code = 2
        out.append(f"[exit {code}]")
    shutil.rmtree(root)
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
