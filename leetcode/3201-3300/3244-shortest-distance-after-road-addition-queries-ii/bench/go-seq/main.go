// LeetCode #3244 -- no two new roads cross, so a road u -> v whose
// start is still on the shortest route takes every city strictly
// between u and v off it for good, and the distance is the number of
// cities left on it, less one. Each city keeps the next city on the
// route; a road walks that chain from u to v, marking each city it
// passes as gone. Every city goes at most once. O(n + q)
package main

import "fmt"

var seed int64 = 3244

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func shortestDistanceAfterQueries(n int64, queries [][]int64) []int64 {
	// next[i]: the city after i on the route, or -1 once i is off it
	next := make([]int64, n)
	for i := int64(0); i < n; i++ {
		next[i] = i + 1
	}
	left := n
	answer := make([]int64, 0, len(queries))
	for _, q := range queries {
		u, v := q[0], q[1]
		if next[u] >= 0 && next[u] < v {
			i := next[u]
			for i < v {
				after := next[i]
				next[i] = -1
				left--
				i = after
			}
			next[u] = v
		}
		answer = append(answer, left-1)
	}
	return answer
}

func splitRoads(n int64) [][]int64 {
	// the span 0 .. n - 1 cut at a random city, and each part cut again
	// until it is shorter than 2; each part of length 2 or more is a
	// road on a coin flip, so no two cross; then shuffled
	queries := [][]int64{}
	stack := [][2]int64{{0, n - 1}}
	for len(stack) > 0 {
		top := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		lo, hi := top[0], top[1]
		if hi-lo >= 2 {
			if nextRandom()%2 == 0 {
				queries = append(queries, []int64{lo, hi})
			}
			mid := lo + 1 + nextRandom()%(hi-lo-1)
			stack = append(stack, [2]int64{lo, mid}, [2]int64{mid, hi})
		}
	}
	for i := len(queries) - 1; i >= 1; i-- {
		j := nextRandom() % int64(i+1)
		queries[i], queries[j] = queries[j], queries[i]
	}
	return queries
}

func fold(answer []int64) (int64, int64) {
	check := int64(0)
	for _, d := range answer {
		check = (check*31 + d) % 1000000007
	}
	return answer[len(answer)-1], check
}

func main() {
	// 60 cases of 50000 cities, the roads of a random nested split, all
	// drawn before any is answered
	cases := make([][][]int64, 60)
	for c := range cases {
		cases[c] = splitRoads(50000)
	}
	total, check, roads := int64(0), int64(0), 0
	for _, queries := range cases {
		roads += len(queries)
		last, folded := fold(shortestDistanceAfterQueries(50000, queries))
		total += last
		check = (check*31 + folded) % 1000000007
	}
	fmt.Printf("60 cases of 50000 cities, %d roads: last-distance sum %d, checksum %d\n", roads, total, check)
}
