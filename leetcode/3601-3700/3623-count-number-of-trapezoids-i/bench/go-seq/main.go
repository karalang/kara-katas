// Bench for LeetCode #3623: the
// star arm on 20 queries, each
// 100000 points (the constraint
// ceiling) generated in the loop
// from the LCG seeded 3623 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw =
// state / 65536 -- continuing
// across queries. Point i is
// [i - 50000, draw % 4096 -
// 2048], one draw per point, so
// x keeps points distinct and
// about 24 points share each of
// the 4096 y levels. Generation
// is inside the timed region for
// every implementation. The sink
// folds every answer as check =
// (check * 131 + got) %
// 1000000007 and prints "20
// cases: checksum N".

package main

import "fmt"

func trapezoids(points [][]int64) int64 {
	counts := make(map[int64]int64)
	for _, p := range points {
		if len(p) != 2 {
			return 0
		}
		counts[p[1]]++
	}
	var ans int64
	var prev int64
	for _, c := range counts {
		pairs := (c * (c - 1) / 2) % 1000000007
		ans = (ans + pairs*prev) % 1000000007
		prev = (prev + pairs) % 1000000007
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3623
	var check int64
	for q := 0; q < 20; q++ {
		points := make([][]int64, 0, 100000)
		for i := int64(0); i < 100000; i++ {
			r := nextRandom(&state)
			points = append(points,
				[]int64{i - 50000,
					r%4096 - 2048})
		}
		check = (check*131 +
			trapezoids(points)) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
