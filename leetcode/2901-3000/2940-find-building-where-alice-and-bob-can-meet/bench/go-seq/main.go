// LeetCode #2940 bench -- mirror of meet.kara: queries that must look
// right of `r` wait there; the buildings are walked from the right with a
// stack of the ones nothing nearer is as tall as, and a binary search
// finds the nearest taller one.
package main

import "fmt"

type wait struct {
	needed int64
	q      int
}

func leftmostBuildingQueries(heights []int64, queries [][2]int64) []int64 {
	n := len(heights)
	answer := make([]int64, len(queries))
	waiting := make([][]wait, n)
	for q, pair := range queries {
		l, r := min(pair[0], pair[1]), max(pair[0], pair[1])
		answer[q] = -1
		if l == r || heights[l] < heights[r] {
			answer[q] = r
		} else {
			waiting[r] = append(waiting[r], wait{heights[l], q})
		}
	}
	stack := make([]int64, 0, n)
	for r := n - 1; r >= 0; r-- {
		for _, w := range waiting[r] {
			lo, hi := 0, len(stack)
			for lo < hi {
				mid := (lo + hi) / 2
				if heights[stack[mid]] > w.needed {
					lo = mid + 1
				} else {
					hi = mid
				}
			}
			if lo > 0 {
				answer[w.q] = stack[lo-1]
			}
		}
		for len(stack) > 0 && heights[stack[len(stack)-1]] <= heights[r] {
			stack = stack[:len(stack)-1]
		}
		stack = append(stack, int64(r))
	}
	return answer
}

var seed int64 = 2940

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 10, 8
	type kase struct {
		heights []int64
		queries [][2]int64
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		heights := make([]int64, 50000)
		for i := range heights {
			a := nextRandom()
			b := nextRandom()
			heights[i] = 1 + (a*32768+b)%1000000000
		}
		queries := make([][2]int64, 50000)
		for i := range queries {
			x := nextRandom() % 50000
			y := nextRandom() % 50000
			queries[i] = [2]int64{x, y}
		}
		cases = append(cases, kase{heights, queries})
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, k := range cases {
			for _, x := range leftmostBuildingQueries(k.heights, k.queries) {
				check = (check*31 + x + 2 + int64(round)) % 1000000007
			}
		}
	}
	fmt.Printf("%d cases of 50000, %d rounds: checksum %d\n", count, rounds, check)
}
