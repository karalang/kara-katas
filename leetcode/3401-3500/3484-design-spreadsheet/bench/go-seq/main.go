// LeetCode #3484 bench -- Go: the star arm (sparse
// map keyed by cell name) on one sheet of 1000 rows
// driven through 500000 calls generated from the
// LCG, three draws per call: the kind is set 5/10,
// reset 2/10, get 3/10; the cell is a uniform column
// and a row in 1..1000; a set stores
// (ra * 3 + rb) % 100001; a get builds a formula
// naming that cell plus, alternating by the kind
// draw, a constant (ra + rb) % 100001 or the
// transposed cell. Every get_value result folds into
// the checksum by (check * 131 + got) % 1000000007.
// Cell names and formula strings are built inside
// the timed region for every implementation, and
// every implementation parses them back.

package main

import (
	"fmt"
	"strconv"
	"strings"
)

type spreadsheet struct {
	cells map[string]int64
	rows  int64
}

func newSpreadsheet(rows int64) *spreadsheet {
	return &spreadsheet{
		cells: make(map[string]int64),
		rows:  rows,
	}
}

func (s *spreadsheet) setCell(cell string, value int64) {
	s.cells[cell] = value
}

func (s *spreadsheet) resetCell(cell string) {
	delete(s.cells, cell)
}

func (s *spreadsheet) operand(part string) int64 {
	if part[0] >= 'A' && part[0] <= 'Z' {
		return s.cells[part]
	}
	value, _ := strconv.ParseInt(part, 10, 64)
	return value
}

func (s *spreadsheet) getValue(formula string) int64 {
	var total int64
	for _, part := range strings.Split(formula[1:], "+") {
		total += s.operand(part)
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func fold(check, got int64) int64 {
	return (check*131 + got) % 1000000007
}

func cellName(col, row int64) string {
	return string(rune('A'+col)) +
		strconv.FormatInt(row, 10)
}

func main() {
	var seed int64 = 3484
	var check int64
	sheet := newSpreadsheet(1000)
	for i := 0; i < 500000; i++ {
		rk := nextRandom(&seed)
		ra := nextRandom(&seed)
		rb := nextRandom(&seed)
		cell := cellName(ra%26, 1+rb%1000)
		switch {
		case rk%10 < 5:
			sheet.setCell(cell, (ra*3+rb)%100001)
		case rk%10 < 7:
			sheet.resetCell(cell)
		default:
			var formula string
			if rk%2 == 0 {
				formula = "=" + cell + "+" +
					strconv.FormatInt((ra+rb)%100001, 10)
			} else {
				formula = "=" + cell + "+" +
					cellName(rb%26, 1+ra%1000)
			}
			check = fold(check, sheet.getValue(formula))
		}
	}
	fmt.Printf("500000 ops: checksum %d\n", check)
}
