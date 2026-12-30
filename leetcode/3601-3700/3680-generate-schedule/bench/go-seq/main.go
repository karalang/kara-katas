// Bench for LeetCode #3680: the star arm
// generating the n = 50 schedule -- the size
// ceiling, 2450 matches -- 400 times. Each
// case runs the full star arm, the
// circle-method rounds with the
// disjoint-first boundary rule and the home
// and away legs, then validates the schedule
// (all ordered pairs once, no team on
// consecutive days) and checksums it match by
// match as c = (c * 131 + home * 64 + away) %
// 1000000007. The sink folds each case's
// validity * 10000 + length and then its
// schedule checksum, check = (check * 131 +
// code) % 1000000007, and prints "400 cases:
// checksum N". Generation, validation and
// checksumming are inside the timed region
// for every implementation, and every mirror
// replicates the star arm exactly, so the
// schedule checksum pins the schedule itself,
// not just its validity.
//
package main

import "fmt"

func generateSchedule(n int64) [][]int64 {
	if n <= 4 {
		return nil
	}
	bigN := n
	if n%2 == 1 {
		bigN = n + 1
	}
	var rounds [][][]int64
	for r := int64(0); r < bigN-1; r++ {
		var round [][]int64
		if r < n && bigN-1 < n {
			round = append(round, []int64{r, bigN - 1})
		}
		for k := int64(1); k < bigN/2; k++ {
			a := (r + k) % (bigN - 1)
			b := (r - k + bigN - 1) % (bigN - 1)
			if a < n && b < n {
				round = append(round, []int64{a, b})
			}
		}
		rounds = append(rounds, round)
	}
	var schedule [][]int64
	for leg := int64(0); leg < 2; leg++ {
		var order []int64
		if n == 5 && leg == 0 {
			order = []int64{0, 2, 1, 3, 4}
		} else if n == 5 {
			order = []int64{1, 0, 3, 2, 4}
		} else {
			for r := range rounds {
				order = append(order, int64(r))
			}
		}
		for _, ri := range order {
			var matches [][]int64
			for _, m := range rounds[ri] {
				if leg == 0 {
					matches = append(matches, []int64{m[0], m[1]})
				} else {
					matches = append(matches, []int64{m[1], m[0]})
				}
			}
			start := 0
			if len(schedule) > 0 {
				p := schedule[len(schedule)-1][0]
				q := schedule[len(schedule)-1][1]
				for matches[start][0] == p || matches[start][0] == q ||
					matches[start][1] == p || matches[start][1] == q {
					start++
				}
			}
			for offset := range matches {
				idx := offset
				if offset == 0 {
					idx = start
				} else if offset <= start {
					idx = offset - 1
				}
				schedule = append(schedule, matches[idx])
			}
		}
	}
	return schedule
}

func validSchedule(n int64, schedule [][]int64) int64 {
	if n <= 4 {
		if len(schedule) == 0 {
			return 1
		}
		return 0
	}
	if int64(len(schedule)) != n*(n-1) {
		return 0
	}
	seen := make([]int64, n*n)
	for i, match := range schedule {
		if len(match) != 2 {
			return 0
		}
		a, b := match[0], match[1]
		if a < 0 || a >= n || b < 0 || b >= n || a == b || seen[a*n+b] == 1 {
			return 0
		}
		seen[a*n+b] = 1
		if i > 0 {
			p, q := schedule[i-1][0], schedule[i-1][1]
			if a == p || a == q || b == p || b == q {
				return 0
			}
		}
	}
	return 1
}

func scheduleChecksum(schedule [][]int64) int64 {
	var c int64
	for _, m := range schedule {
		c = (c*131 + m[0]*64 + m[1]) % 1000000007
	}
	return c
}

func main() {
	var check int64
	for c := 0; c < 400; c++ {
		schedule := generateSchedule(50)
		code := validSchedule(50, schedule)*10000 + int64(len(schedule))
		check = (check*131 + code) % 1000000007
		check = (check*131 + scheduleChecksum(schedule)) % 1000000007
	}
	fmt.Printf("400 cases: checksum %d\n", check)
}
