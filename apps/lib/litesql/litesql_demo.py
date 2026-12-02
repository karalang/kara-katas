"""Mirror of litesql and litesql_demo: the same binding to the system's
SQLite 3 library, through ctypes, and the same program. It wrote
expected.out. Run with `python3 -I -B litesql_demo.py` in a scratch
directory: it creates and removes litesql-demo.db there."""

import ctypes
import ctypes.util
import os

lib = ctypes.CDLL(ctypes.util.find_library("sqlite3"))

c_int, c_char_p, c_void_p, i64, f64 = (
    ctypes.c_int, ctypes.c_char_p, ctypes.c_void_p, ctypes.c_int64, ctypes.c_double)
P = c_void_p
PP = ctypes.POINTER(c_void_p)


def sig(name, res, *args):
    f = getattr(lib, name)
    f.restype = res
    f.argtypes = list(args)
    return f


open_v2 = sig("sqlite3_open_v2", c_int, c_char_p, PP, c_int, c_char_p)
close_v2 = sig("sqlite3_close_v2", c_int, P)
errmsg = sig("sqlite3_errmsg", P, P)
extended_errcode = sig("sqlite3_extended_errcode", c_int, P)
exec_ = sig("sqlite3_exec", c_int, P, c_char_p, P, P, PP)
free = sig("sqlite3_free", None, P)
changes = sig("sqlite3_changes", c_int, P)
last_insert_rowid = sig("sqlite3_last_insert_rowid", i64, P)
prepare_v2 = sig("sqlite3_prepare_v2", c_int, P, c_char_p, c_int, PP, PP)
finalize = sig("sqlite3_finalize", c_int, P)
reset = sig("sqlite3_reset", c_int, P)
clear_bindings = sig("sqlite3_clear_bindings", c_int, P)
bind_parameter_count = sig("sqlite3_bind_parameter_count", c_int, P)
bind_null = sig("sqlite3_bind_null", c_int, P, c_int)
bind_int64 = sig("sqlite3_bind_int64", c_int, P, c_int, i64)
bind_double = sig("sqlite3_bind_double", c_int, P, c_int, f64)
bind_text = sig("sqlite3_bind_text", c_int, P, c_int, c_char_p, c_int, ctypes.c_ssize_t)
bind_blob = sig("sqlite3_bind_blob", c_int, P, c_int, c_char_p, c_int, ctypes.c_ssize_t)
step = sig("sqlite3_step", c_int, P)
column_count = sig("sqlite3_column_count", c_int, P)
column_name = sig("sqlite3_column_name", P, P, c_int)
column_type = sig("sqlite3_column_type", c_int, P, c_int)
column_int64 = sig("sqlite3_column_int64", i64, P, c_int)
column_double = sig("sqlite3_column_double", f64, P, c_int)
column_text = sig("sqlite3_column_text", P, P, c_int)
column_blob = sig("sqlite3_column_blob", P, P, c_int)
column_bytes = sig("sqlite3_column_bytes", c_int, P, c_int)

SQLITE_OK, SQLITE_MISUSE, SQLITE_ROW, SQLITE_DONE = 0, 21, 100, 101
SQLITE_INTEGER, SQLITE_FLOAT, SQLITE_TEXT, SQLITE_BLOB = 1, 2, 3, 4
SQLITE_OPEN_READWRITE, SQLITE_OPEN_CREATE = 0x02, 0x04
SQLITE_TRANSIENT = -1


def cstr(p):
    return ctypes.string_at(p).decode("utf-8", "replace")


class Error(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code
        self.message = message

    def primary(self):
        return self.code & 0xFF

    def is_constraint(self):
        return self.primary() == 19

    def __str__(self):
        return f"{self.message} (code {self.code})"


# Values: None, int, float, str and bytes are SQLite's five classes.
def show(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        raise TypeError("no bool class")
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return f"{v:.2f}"
    if isinstance(v, str):
        return f"'{v}'"
    return "x'" + "".join(f"{b:02x}" for b in v) + "'"


def last_error(db):
    return Error(extended_errcode(db), cstr(errmsg(db)))


def c_text(s):
    if "\0" in s:
        raise Error(SQLITE_MISUSE, "text holds a NUL byte")
    return s.encode()


class Statement:
    def __init__(self, db, stmt):
        self.db, self.stmt = db, stmt

    def close(self):
        finalize(self.stmt)

    def check(self, rc):
        if rc != SQLITE_OK:
            raise last_error(self.db)

    def bind(self, index, v):
        if v is None:
            rc = bind_null(self.stmt, index)
        elif isinstance(v, int):
            rc = bind_int64(self.stmt, index, v)
        elif isinstance(v, float):
            rc = bind_double(self.stmt, index, v)
        elif isinstance(v, str):
            b = v.encode()
            rc = bind_text(self.stmt, index, b, len(b), SQLITE_TRANSIENT)
        else:
            rc = bind_blob(self.stmt, index, bytes(v), len(v), SQLITE_TRANSIENT)
        self.check(rc)

    def bind_all(self, params):
        for k, v in enumerate(params):
            self.bind(k + 1, v)

    def step(self):
        rc = step(self.stmt)
        if rc == SQLITE_ROW:
            return True
        if rc == SQLITE_DONE:
            return False
        raise last_error(self.db)

    def column_names(self):
        return [cstr(column_name(self.stmt, i)) for i in range(column_count(self.stmt))]

    def column(self, i):
        t = column_type(self.stmt, i)
        if t == SQLITE_INTEGER:
            return column_int64(self.stmt, i)
        if t == SQLITE_FLOAT:
            return column_double(self.stmt, i)
        if t == SQLITE_TEXT:
            p = column_text(self.stmt, i)
            n = column_bytes(self.stmt, i)
            return ctypes.string_at(p, n).decode("utf-8", "replace")
        if t == SQLITE_BLOB:
            n = column_bytes(self.stmt, i)
            if n == 0:
                return b""
            return ctypes.string_at(column_blob(self.stmt, i), n)
        return None

    def row(self):
        return [self.column(i) for i in range(column_count(self.stmt))]

    def reset(self):
        reset(self.stmt)
        clear_bindings(self.stmt)

    def query(self, params):
        self.reset()
        self.bind_all(params)
        rows = []
        while self.step():
            rows.append(self.row())
        return rows

    def execute(self, params):
        self.reset()
        self.bind_all(params)
        while self.step():
            pass
        return changes(self.db)


class Connection:
    def __init__(self, path):
        db = c_void_p()
        flags = SQLITE_OPEN_READWRITE | SQLITE_OPEN_CREATE
        rc = open_v2(c_text(path), ctypes.byref(db), flags, None)
        if rc != SQLITE_OK:
            err = Error(rc, "out of memory") if not db.value else last_error(db)
            close_v2(db)
            raise err
        self.db = db

    def close(self):
        close_v2(self.db)

    def execute_batch(self, sql):
        msg = c_void_p()
        rc = exec_(self.db, c_text(sql), None, None, ctypes.byref(msg))
        if rc == SQLITE_OK:
            return
        code = extended_errcode(self.db)
        if not msg.value:
            raise Error(code, "unknown error")
        message = cstr(msg.value)
        free(msg)
        raise Error(code, message)

    def prepare(self, sql):
        st = c_void_p()
        rc = prepare_v2(self.db, c_text(sql), -1, ctypes.byref(st), None)
        if rc != SQLITE_OK:
            raise last_error(self.db)
        return Statement(self.db, st)

    def execute(self, sql, params):
        st = self.prepare(sql)
        try:
            return st.execute(params)
        finally:
            st.close()

    def query(self, sql, params):
        st = self.prepare(sql)
        try:
            return st.query(params)
        finally:
            st.close()

    def query_one(self, sql, params):
        rows = self.query(sql, params)
        return rows[0][0] if rows and rows[0] else None

    def last_insert_rowid(self):
        return last_insert_rowid(self.db)

    def transaction(self, body):
        self.execute_batch("BEGIN")
        try:
            v = body(self)
        except Error:
            self.execute_batch("ROLLBACK")
            raise
        self.execute_batch("COMMIT")
        return v


# The program.

PATH = "litesql-demo.db"

SCHEMA = """
CREATE TABLE accounts (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    balance INTEGER NOT NULL CHECK (balance >= 0),
    rate REAL,
    avatar BLOB
);
CREATE TABLE ledger (
    id INTEGER PRIMARY KEY,
    src TEXT NOT NULL,
    dst TEXT NOT NULL,
    amount INTEGER NOT NULL,
    memo TEXT
);
"""


def show_row(row):
    return " | ".join(show(v) for v in row)


def print_query(db, title, sql):
    st = db.prepare(sql)
    try:
        rows = st.query([])
        print(f"{title} [{', '.join(st.column_names())}]:")
        for row in rows:
            print(f"  {show_row(row)}")
    finally:
        st.close()


def insert_account(db, name, balance, rate, avatar):
    n = db.execute(
        "INSERT INTO accounts (name, balance, rate, avatar) VALUES (?1, ?2, ?3, ?4)",
        [name, balance, rate, avatar])
    assert n == 1
    return db.last_insert_rowid()


def transfer(db, src, dst, amount, memo):
    def body(tx):
        for sql, who in (("UPDATE accounts SET balance = balance - ?2 WHERE name = ?1", src),
                         ("UPDATE accounts SET balance = balance + ?2 WHERE name = ?1", dst)):
            st = tx.prepare(sql)
            try:
                if st.execute([who, amount]) != 1:
                    raise Error(12, f"no account named {who}")
            finally:
                st.close()
        tx.execute("INSERT INTO ledger (src, dst, amount, memo) VALUES (?1, ?2, ?3, ?4)",
                   [src, dst, amount, memo])
    db.transaction(body)


def try_transfer(db, src, dst, amount, memo):
    try:
        transfer(db, src, dst, amount, memo)
        print(f"transfer {src} -> {dst} {amount}: committed")
    except Error as e:
        print(f"transfer {src} -> {dst} {amount}: rolled back: {e}")


def balances(db):
    rows = db.query("SELECT name, balance FROM accounts ORDER BY id", [])
    return " ".join(f"{r[0] if isinstance(r[0], str) else '?'}={show(r[1])}" for r in rows)


def main():
    if os.path.exists(PATH):
        os.remove(PATH)
    db = Connection(PATH)
    db.execute_batch(SCHEMA)
    tables = db.query_one("SELECT count(*) FROM sqlite_master WHERE type = 'table'", [])
    print(f"opened {PATH}: {show(tables)} tables")

    accounts = [
        ("ada", 120, 1.5, bytes([0, 1, 2, 255])),
        ("bob", 40, None, None),
        ("zoë", 75, 2.25, b""),
        ("chen", 0, 0.1 + 0.2, bytes([0x6B, 0x00, 0x61])),
    ]
    for name, balance, rate, avatar in accounts:
        rowid = insert_account(db, name, balance, rate, avatar)
        print(f"insert {show(name)} -> rowid {rowid}")

    for name, balance in (("bob", 10), (None, 10), ("eve", -5)):
        try:
            rowid = insert_account(db, name, balance, None, None)
            print(f"insert {show(name)} -> rowid {rowid}")
        except Error as e:
            print(f"insert {show(name)} -> {e} (constraint: {'true' if e.is_constraint() else 'false'})")

    print(f"balances: {balances(db)}")
    try_transfer(db, "ada", "bob", 30, "lunch, split 'evenly'")
    try_transfer(db, "bob", "chen", 500, "too much")
    try_transfer(db, "zoë", "dan", 5, "nobody")
    try_transfer(db, "chen", "zoë", 0, "café ☕")
    print(f"balances: {balances(db)}")

    print_query(db, "accounts", "SELECT name, balance, rate, avatar FROM accounts ORDER BY name")
    print_query(db, "ledger", "SELECT id, src, dst, amount, memo FROM ledger ORDER BY id")
    print_query(db, "totals",
                "SELECT count(*), sum(balance), avg(balance), total(rate), typeof(avg(balance)) FROM accounts")
    print_query(db, "classes",
                "SELECT name, typeof(rate), typeof(avatar), length(avatar) FROM accounts ORDER BY id")

    lookup = db.prepare("SELECT balance FROM accounts WHERE name = ?1")
    for name in ("zoë", "dan", "ada"):
        rows = lookup.query([name])
        if rows:
            print(f"lookup {name}: {show(rows[0][0])}")
        else:
            print(f"lookup {name}: no row")

    try:
        db.prepare("SELEC name FROM accounts").close()
        print("prepare: unexpectedly compiled")
    except Error as e:
        print(f"prepare: {e}")
    try:
        n = db.execute("INSERT INTO nowhere VALUES (?1)", [1])
        print(f"execute: {n} rows")
    except Error as e:
        print(f"execute: {e}")
    one = db.prepare("SELECT ?1 + 1")
    try:
        one.bind(2, 1)
        print("bind 2: bound")
    except Error as e:
        print(f"bind 2: {e}")
    try:
        db.execute_batch("UPDATE accounts SET balance = -1 WHERE name = 'ada'")
        print("batch: ran")
    except Error as e:
        print(f"batch: {e}")
    one.close()
    lookup.close()
    db.close()

    db = Connection(PATH)
    count = db.query_one("SELECT count(*) FROM accounts", [])
    total = db.query_one("SELECT sum(balance) FROM accounts", [])
    entries = db.query_one("SELECT count(*) FROM ledger", [])
    print(f"reopened: {show(count)} accounts, total balance {show(total)}, {show(entries)} ledger entries")
    db.close()
    os.remove(PATH)
    print(f"removed {PATH}")


main()
