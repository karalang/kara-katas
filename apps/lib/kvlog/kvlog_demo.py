"""The mirror of kvlog_demo: the same store (log and snapshot formats,
recovery rules) and the same crash script, in plain Python. It wrote
expected.out."""

import os
import shutil
import struct
import zlib

DIR = "kvlog-demo-data"
MAGIC = b"KVSNAP1\n"


class EmptyKey(Exception):
    def __str__(self):
        return "a key may not be empty"


def crc(data):
    return zlib.crc32(data) & 0xFFFFFFFF


def put_bytes(out, b):
    out += struct.pack("<I", len(b)) + b


def put_op(out, op):
    if op[0] == "put":
        out.append(1)
        put_bytes(out, op[1].encode())
        put_bytes(out, op[2])
    else:
        out.append(2)
        put_bytes(out, op[1].encode())


def encode(seq, rec):
    body = bytearray(struct.pack("<Q", seq))
    if rec[0] == "single":
        put_op(body, rec[1])
    else:
        body.append(3)
        body += struct.pack("<I", len(rec[1]))
        for op in rec[1]:
            put_op(body, op)
    return struct.pack("<II", crc(bytes(body)), len(body)) + bytes(body)


class Bad(Exception):
    pass


class Reader:
    def __init__(self, data):
        self.data = data
        self.at = 0

    def take(self, n):
        if self.at + n > len(self.data):
            raise Bad(f"truncated record ({len(self.data)} of {self.at + n} bytes)")
        s = self.data[self.at:self.at + n]
        self.at += n
        return s

    def u32(self):
        return struct.unpack("<I", self.take(4))[0]

    def bytes_(self):
        return bytes(self.take(self.u32()))

    def text(self):
        try:
            return self.bytes_().decode("utf-8")
        except UnicodeDecodeError:
            raise Bad("a key is not UTF-8")

    def op(self, kind):
        if kind == 1:
            k = self.text()
            return ("put", k, self.bytes_())
        if kind == 2:
            return ("delete", self.text())
        raise Bad(f"unknown record kind {kind}")


def decode(data):
    head = Reader(data)
    stored = head.u32()
    n = head.u32()
    body = head.take(n)
    computed = crc(bytes(body))
    if stored != computed:
        raise Bad(f"checksum {stored:08x} does not match {computed:08x}")
    r = Reader(body)
    seq = struct.unpack("<Q", r.take(8))[0]
    kind = r.take(1)[0]
    if kind == 3:
        count = r.u32()
        ops = [r.op(r.take(1)[0]) for _ in range(count)]
        rec = ("batch", ops)
    else:
        rec = ("single", r.op(kind))
    return seq, rec, 8 + n


def replay(path):
    try:
        with open(path, "rb") as f:
            data = f.read()
    except FileNotFoundError:
        data = b""
    records, at, stop = [], 0, None
    while at < len(data):
        try:
            seq, rec, used = decode(data[at:])
        except Bad as e:
            stop = f"at byte {at}: {e}"
            break
        records.append((seq, rec))
        at += used
    return records, at, len(data), stop


def write_snapshot(d, seq, entries):
    out = bytearray(MAGIC) + struct.pack("<QI", seq, len(entries))
    for k in sorted(entries):
        kb = k.encode()
        out += struct.pack("<I", len(kb)) + kb + struct.pack("<I", len(entries[k])) + entries[k]
    out += struct.pack("<I", crc(bytes(out)))
    tmp = f"{d}/snapshot.tmp"
    with open(tmp, "wb") as f:
        f.write(out)
        f.flush()
        os.fsync(f.fileno())
    os.rename(tmp, f"{d}/snapshot")
    return len(out)


def read_snapshot(d):
    try:
        with open(f"{d}/snapshot", "rb") as f:
            data = f.read()
    except FileNotFoundError:
        return None
    if len(data) < len(MAGIC) + 16 or data[:len(MAGIC)] != MAGIC:
        raise RuntimeError("snapshot: not a snapshot file")
    end = len(data) - 4
    if struct.unpack("<I", data[end:])[0] != crc(data[:end]):
        raise RuntimeError("snapshot: checksum mismatch")
    at = len(MAGIC)
    seq, count = struct.unpack("<QI", data[at:at + 12])
    at += 12
    entries = {}
    for _ in range(count):
        kl = struct.unpack("<I", data[at:at + 4])[0]
        key = data[at + 4:at + 4 + kl].decode()
        at += 4 + kl
        vl = struct.unpack("<I", data[at:at + 4])[0]
        entries[key] = data[at + 4:at + 4 + vl]
        at += 4 + vl
    return seq, entries


def apply(m, op):
    if op[0] == "put":
        m[op[1]] = op[2]
    else:
        m.pop(op[1], None)


class Db:
    def __init__(self, d):
        os.makedirs(d, exist_ok=True)
        self.dir = d
        rec = dict(snapshot_entries=0, snapshot_seq=0, replayed=0, skipped=0,
                   dropped=0, stop=None, removed_tmp=False)
        tmp = f"{d}/snapshot.tmp"
        if os.path.exists(tmp):
            os.remove(tmp)
            rec["removed_tmp"] = True
        self.map = {}
        self.seq = 0
        snap = read_snapshot(d)
        if snap is not None:
            rec["snapshot_entries"] = len(snap[1])
            rec["snapshot_seq"] = snap[0]
            self.seq = snap[0]
            self.map = dict(snap[1])
        self.log_path = f"{d}/wal"
        records, valid, total, stop = replay(self.log_path)
        for s, r in records:
            if s <= rec["snapshot_seq"]:
                rec["skipped"] += 1
                continue
            for op in ([r[1]] if r[0] == "single" else r[1]):
                apply(self.map, op)
            self.seq = s
            rec["replayed"] += 1
        if valid < total:
            with open(self.log_path, "r+b") as f:
                f.truncate(valid)
            rec["dropped"] = total - valid
            rec["stop"] = stop
        self.rec = rec
        self.wal = open(self.log_path, "ab")
        self.size = os.path.getsize(self.log_path)
        self.stats = dict(puts=0, deletes=0, batches=0, compactions=0)

    def recovery(self):
        r = self.rec
        s = (f"snapshot {r['snapshot_entries']} entries at seq {r['snapshot_seq']}, "
             f"replayed {r['replayed']}, skipped {r['skipped']}")
        if r["dropped"] > 0:
            s += f", dropped {r['dropped']} bytes"
        if r["stop"] is not None:
            s += f" ({r['stop']})"
        if r["removed_tmp"]:
            s += ", removed an unfinished snapshot"
        return s

    def log(self, rec):
        seq = self.seq + 1
        b = encode(seq, rec)
        self.wal.write(b)
        self.wal.flush()
        os.fsync(self.wal.fileno())
        self.size += len(b)
        self.seq = seq
        for op in ([rec[1]] if rec[0] == "single" else rec[1]):
            apply(self.map, op)
        return seq

    def put(self, key, value):
        if not key:
            raise EmptyKey()
        self.stats["puts"] += 1
        return self.log(("single", ("put", key, value)))

    def delete(self, key):
        if key not in self.map:
            return False
        self.stats["deletes"] += 1
        self.log(("single", ("delete", key)))
        return True

    def write_batch(self, ops):
        if any(not op[1] for op in ops):
            raise EmptyKey()
        self.stats["batches"] += 1
        return self.log(("batch", ops))

    def scan_prefix(self, prefix):
        return [(k, self.map[k]) for k in sorted(self.map) if k.startswith(prefix)]

    def compact(self):
        n = write_snapshot(self.dir, self.seq, self.map)
        self.wal.truncate(0)
        self.wal.flush()
        os.fsync(self.wal.fileno())
        self.size = 0
        self.stats["compactions"] += 1
        return n

    def close(self):
        self.wal.close()


def show(v):
    if v and all(0x20 <= b < 0x7f for b in v):
        return f'"{v.decode()}"'
    return "[" + " ".join(f"{b:02x}" for b in v) + "]"


def open_db(label):
    db = Db(DIR)
    print(f"{label}: {db.recovery()}")
    return db


def put(db, key, value):
    try:
        seq = db.put(key, value)
        print(f"put {key} = {show(value)} -> seq {seq}")
    except EmptyKey as e:
        print(f'put "{key}" = {show(value)} -> error: {e}')


def dump(db, prefix):
    rows = db.scan_prefix(prefix)
    shown = ", ".join(f"{k}={show(v)}" for k, v in rows)
    print(f'scan "{prefix}": {len(rows)} key(s): {shown}')


def print_stats(db):
    s = db.stats
    print(f"seq {db.seq}, {len(db.map)} keys, log {db.size} bytes; puts {s['puts']}, "
          f"deletes {s['deletes']}, batches {s['batches']}, compactions {s['compactions']}")


def record_offsets(log):
    out, at = [], 0
    while at + 8 <= len(log):
        out.append(at)
        at += 8 + struct.unpack("<I", log[at + 4:at + 8])[0]
    return out


def read(path):
    with open(path, "rb") as f:
        return f.read()


def write(path, data):
    with open(path, "wb") as f:
        f.write(data)


def main():
    shutil.rmtree(DIR, ignore_errors=True)

    print("== a fresh store")
    db = open_db("open")
    put(db, "user:1", b"alice")
    put(db, "user:2", b"bob")
    put(db, "user:10", b"carol")
    put(db, "item:7", bytes([0x00, 0xFF, 0x10]))
    print(f"delete user:2 -> {str(db.delete('user:2')).lower()}")
    print(f"delete user:99 -> {str(db.delete('user:99')).lower()}")
    batch = [("put", "cart:1", b"3 apples"), ("put", "cart:2", b"1 pear"), ("delete", "item:7")]
    print(f"batch of {len(batch)} -> seq {db.write_batch(batch)}")
    put(db, "", b"nothing")
    dump(db, "user:")
    v = db.map.get("user:2")
    print(f"get user:2 -> {show(v) if v is not None else 'none'}")
    print_stats(db)
    log = db.log_path
    db.close()

    print("== reopen")
    db = open_db("open")
    dump(db, "")
    print_stats(db)
    db.close()

    print("== a write cut short")
    db = open_db("open")
    put(db, "note", b"this write is cut short by a crash")
    db.close()
    data = read(log)
    cut = len(data) - 5
    write(log, data[:cut])
    print(f"cut the log to {cut} bytes")
    db = open_db("open")
    v = db.map.get("note")
    print(f"get note -> {show(v) if v is not None else 'none'}")
    print_stats(db)
    db.close()

    print("== a damaged record")
    data = bytearray(read(log))
    offsets = record_offsets(data)
    at = offsets[2] + 14
    data[at] ^= 0x01
    write(log, bytes(data))
    print(f"flipped a bit at byte {at} of {len(offsets)} records")
    db = open_db("open")
    dump(db, "")
    put(db, "user:2", b"bob again")
    print_stats(db)
    db.close()

    print("== a compaction that dies before its rename")
    db = open_db("open")
    for i in range(1, 4):
        put(db, f"job:{i}", f"queued {i * 10}".encode())
    print(f"compact -> snapshot of {db.compact()} bytes")
    print_stats(db)
    put(db, "job:4", b"queued 40")
    db.close()
    write(f"{DIR}/snapshot.tmp", b"half a snapshot")
    db = open_db("open")
    dump(db, "job:")
    db.close()

    print("== a compaction that dies before the log is emptied")
    db = open_db("open")
    put(db, "job:5", b"queued 50")
    before = read(log)
    print(f"compact -> snapshot of {db.compact()} bytes")
    db.close()
    write(log, before)
    print(f"put back {len(before)} bytes of log")
    db = open_db("open")
    db.delete("job:1")
    dump(db, "job:")
    print_stats(db)
    db.close()

    print("== everything")
    db = open_db("open")
    dump(db, "")
    print_stats(db)
    print(f'checksum("123456789") = {crc(b"123456789"):08x}')
    db.close()
    shutil.rmtree(DIR, ignore_errors=True)


if __name__ == "__main__":
    main()
