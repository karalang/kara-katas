# lib/search

A ripgrep-shaped search tool, written as a library package other code
imports, and a program that runs it the way a shell would.

- **The library** (`search/`, five modules and their tests).
  - `glob.kara`: `Glob`, shell globs as `.gitignore` and `-g` use them. `*`
    and `?` stay inside one path component, `**` crosses directories
    (`**/`, `/**` and a lone `**`), `[a-z]` and `[!a-z]` are classes, and
    `{a,b}` alternatives nest. A bad glob (`[z-a]`, an unclosed `{`) is a
    `GlobError` that says why.
  - `ignore.kara`: `Gitignore`, the rules of one `.gitignore`: comments,
    `\#` and `\!` escapes, `!` re-inclusion, a trailing `/` for directories
    only, and a leading or inner `/` anchoring the rule to its file's
    directory. The last rule that matches decides (`Verdict`).
  - `walk.kara`: `Walker`, a depth-first walk that skips hidden names unless
    asked, reads each directory's `.gitignore` and applies the ones above
    it, applies `-g` globs, stops at a depth, and lists a symbolic link
    without following it.
  - `searcher.kara`: `Options`, `run` and its `Report`. Matching is the
    library's regex engine (`std.regex`), with `-i`, `-w`, `-F` building the
    pattern; `-v`, `-c`, `-l`, `-o`, `-n`, `--column`, `-C N` context with
    `--` between groups, `-m N`, `--files`, `--stats`, and `--pre CMD` with
    `--pre-glob`, which runs a preprocessor on each matching file and
    searches its output. A file with a NUL byte, or bytes that are not
    UTF-8, is skipped as binary. The exit code is ripgrep's: 0 with a match, 1
    without, 2 on an error.
  - `cli.kara`: `parse_args`, the command line into `Options`.
- **The tests** (`search/src/*_test.kara`, 9 `test` blocks): `karac test`
  in `search/` runs them. They were Rust's `#[cfg(test)] mod tests` in
  three modules of the draft, and `karac fix` moved them.
- **The program** (`search_demo/`, a package depending on `../search` by
  path). It builds a small project tree in the temporary directory: source
  files, docs with non-ASCII names and text, logs, nested `.gitignore`
  files, a hidden directory, a binary file, a symbolic link to a directory,
  and an executable preprocessor script. Then it runs 25 searches over it,
  each printed as `== search <args>`, its output and `[exit N]`, with the
  tree's path printed as `$ROOT`. The last five are errors: a bad regex, a
  bad glob, an unknown flag, a count that is not a number, and a missing
  directory.

## Walk order

The walk is depth first, and a directory's entries are visited in the byte
order of their names (UTF-8 byte order, so `docs/` comes before
`docs.txt` because `/` is not part of the name, and `docs` < `docs.txt`).
The Python mirror sorts each directory's names the same way
(`sorted(os.listdir(d))`, whose code point order is the UTF-8 byte order),
so the two agree on every line, and the order does not depend on the file
system.

## The oracle

The mirror `search_demo.py` is the same globs, rules, walk, searcher and
command line in plain Python, over the same tree, with Python's `re` as the
regex engine (the patterns the demo uses mean the same in both); it wrote
`expected.out`. The Rust draft (`orig/`, built as a cargo workspace with the
`regex` crate) prints the same bytes.

Written 2026-12-03 by the real-world apps thread.

## How it is checked

A package is more than one corpus entry holds, so the corpus extract skips
this app (`package` in `app.toml`) and the kara repo pins it instead:
`tests/mir_search_package.rs` runs a copy of both packages
(`tests/fixtures/search/`) and checks

- the program's output against `expected.out` under `karac run --interp`
  (the MIR interpreter), `karac run` (the JIT) and a `karac build` binary,
  each at `KARAC_THREADS=1` and `4`;
- a build linked with the AddressSanitizer runtime (`KARAC_LINK_ARGS=
  -fsanitize=address`), which reports no leak and no bad free;
- the library's 9 tests on both `karac test` executors;
- that both packages check with no error.

The compiled lanes link the opt-in regex runtime archive
(`libkarac_runtime_regex.a`, kara's CLAUDE.md § Runtime archives).

`tests/search_mend_rows_2026_12_03.rs` also mends a copy of `orig/` with
`karac fix` and compares the result with the fixtures file by file. One
round of `karac fix` mends the whole draft.

There is no bench: the work is a few hundred small files' worth of walking
and matching, which measures the file system and the regex engine more
than the compiler.
