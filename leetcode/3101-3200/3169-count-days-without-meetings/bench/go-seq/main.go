// Mirror of days.kara's bench (the ★ arm).
package main

import (
	"fmt"
	"sort"
)

var seed int64 = 3169

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func value(top int64) int64 {
	hi := nextRandom()
	lo := nextRandom()
	return 1 + (hi*32768+lo)%top
}

type meeting struct {
	start, end int64
}

func countDays(days int64, meetings []meeting) int64 {
	sorted := append([]meeting(nil), meetings...)
	sort.Slice(sorted, func(a, b int) bool {
		if sorted[a].start != sorted[b].start {
			return sorted[a].start < sorted[b].start
		}
		return sorted[a].end < sorted[b].end
	})
	var free, covered int64
	for _, m := range sorted {
		if m.start > covered+1 {
			free += m.start - covered - 1
		}
		covered = max(covered, m.end)
	}
	return free + days - covered
}

func main() {
	longest := []int64{1000, 10000, 100000, 1000000}
	cases := make([][]meeting, 0, 16)
	for c := 0; c < 16; c++ {
		meetings := make([]meeting, 100000)
		for i := range meetings {
			start := value(1000000000)
			end := min(start+value(longest[c%4])-1, 1000000000)
			meetings[i] = meeting{start, end}
		}
		cases = append(cases, meetings)
	}
	var total, check int64
	for r := 0; r < 2; r++ {
		for _, meetings := range cases {
			free := countDays(1000000000, meetings)
			total += free
			check = (check*31 + free) % 1000000007
		}
	}
	fmt.Printf("16 cases of 100000 meetings, 2 rounds: %d free days, checksum %d\n", total, check)
}
