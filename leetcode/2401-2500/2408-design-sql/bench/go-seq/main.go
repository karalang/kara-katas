// LeetCode #2408 bench -- Go: the star arm (map from table
// name to its rows, empty tombstones for removals) on 200
// cases of 400 operations from the LCG: eight tables a..h with
// 1..3 columns, each operation drawing kind, table (one past
// the last is the unknown "zz"), row width and one-letter
// cells, row id 0..15 and column id 0..4, in that order.
package main

import (
	"fmt"
	"strconv"
	"strings"
)

type sql struct {
	tables  map[string][][]string
	columns map[string]int64
}

func newSQL(names []string, columns []int64) *sql {
	s := &sql{
		tables:  make(map[string][][]string),
		columns: make(map[string]int64),
	}
	for i, name := range names {
		s.tables[name] = nil
		s.columns[name] = columns[i]
	}
	return s
}

func (s *sql) ins(name string, row []string) bool {
	width, ok := s.columns[name]
	if !ok || int64(len(row)) != width {
		return false
	}
	s.tables[name] = append(s.tables[name], row)
	return true
}

func (s *sql) rmv(name string, rowID int64) {
	rows, ok := s.tables[name]
	if ok && rowID >= 1 && rowID <= int64(len(rows)) {
		rows[rowID-1] = nil
	}
}

func (s *sql) sel(name string, rowID, columnID int64) string {
	rows, ok := s.tables[name]
	if !ok || rowID < 1 || rowID > int64(len(rows)) {
		return "<null>"
	}
	row := rows[rowID-1]
	if columnID < 1 || columnID > int64(len(row)) {
		return "<null>"
	}
	return row[columnID-1]
}

func (s *sql) exp(name string) []string {
	var out []string
	rows, ok := s.tables[name]
	if !ok {
		return out
	}
	for i, row := range rows {
		if len(row) > 0 {
			out = append(out, strconv.Itoa(i+1)+","+strings.Join(row, ","))
		}
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func tally(answer string, check int64) int64 {
	for _, c := range answer {
		check = (check*131 + int64(c)) % 1000000007
	}
	return (check*131 + 1) % 1000000007
}

func main() {
	names := []string{"a", "b", "c", "d", "e", "f", "g", "h"}
	columns := []int64{1, 2, 3, 1, 2, 3, 1, 2}
	var seed int64 = 2408
	var check int64
	for tc := 0; tc < 200; tc++ {
		db := newSQL(names, columns)
		for op := 0; op < 400; op++ {
			kind := nextRandom(&seed) % 4
			table := nextRandom(&seed) % 9
			name := "zz"
			if table != 8 {
				name = names[table]
			}
			width := 1 + nextRandom(&seed)%4
			row := make([]string, 0, width)
			for c := int64(0); c < width; c++ {
				row = append(row, string(rune(97+nextRandom(&seed)%26)))
			}
			rowID := nextRandom(&seed) % 16
			columnID := nextRandom(&seed) % 5
			var answer string
			switch kind {
			case 0:
				answer = strconv.FormatBool(db.ins(name, row))
			case 1:
				db.rmv(name, rowID)
				answer = "null"
			case 2:
				answer = db.sel(name, rowID, columnID)
			default:
				answer = "[" + strings.Join(db.exp(name), ";") + "]"
			}
			check = tally(answer, check)
		}
	}
	fmt.Printf("200 cases of 400 operations: checksum %d\n", check)
}
