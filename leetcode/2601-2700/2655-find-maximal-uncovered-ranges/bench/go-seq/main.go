// LeetCode #2655 bench -- Go: the star arm (sort the
// ranges, sweep once keeping the rightmost covered cell)
// on 24 random cases from the LCG at seed 2655, each
// with n = 1000000 and 100000 ranges whose left end is
// drawn over the whole line and whose length is 0..999,
// clamped at n - 1; each case folds n, the range count,
// the answer's length and every answer endpoint into
// the checksum.

package main

import (
	"fmt"
	"sort"
)

func findMaximalUncoveredRanges(n int, ranges [][2]int) [][2]int {
	sorted := append([][2]int(nil), ranges...)
	sort.Slice(sorted, func(i, j int) bool {
		if sorted[i][0] != sorted[j][0] {
			return sorted[i][0] < sorted[j][0]
		}
		return sorted[i][1] < sorted[j][1]
	})
	var out [][2]int
	last := -1
	for _, r := range sorted {
		if last+1 < r[0] {
			out = append(out, [2]int{last + 1, r[0] - 1})
		}
		if r[1] > last {
			last = r[1]
		}
	}
	if last+1 < n {
		out = append(out, [2]int{last + 1, n - 1})
	}
	return out
}

var seed int64 = 2655

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func fold(check, got int64) int64 {
	return (check*131 + got) % 1000000007
}

func main() {
	var check int64
	for t := 0; t < 24; t++ {
		ranges := make([][2]int, 0, 100000)
		for i := 0; i < 100000; i++ {
			l := int(nextRandom() % 1000000)
			r := l + int(nextRandom()%1000)
			if r > 999999 {
				r = 999999
			}
			ranges = append(ranges, [2]int{l, r})
		}
		ans := findMaximalUncoveredRanges(1000000, ranges)
		check = fold(fold(fold(check, 1000000), 100000), int64(len(ans)))
		for _, r := range ans {
			check = fold(fold(check, int64(r[0])), int64(r[1]))
		}
	}
	fmt.Printf("24 random cases: checksum %d\n", check)
}
