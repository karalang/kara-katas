// LeetCode #3243 -- after each new road, a breadth-first search from
// city 0 over the roads so far, every road one unit long, gives the
// distance to city n - 1. O(q (n + q))
package main

import "fmt"

func shortestDistanceAfterQueries(n int, queries [][2]int) []int64 {
	roads := make([][]int, n)
	for i := 0; i+1 < n; i++ {
		roads[i] = append(roads[i], i+1)
	}
	answer := make([]int64, 0, len(queries))
	dist := make([]int64, n)
	for _, q := range queries {
		roads[q[0]] = append(roads[q[0]], q[1])
		for i := range dist {
			dist[i] = -1
		}
		dist[0] = 0
		queue := []int{0}
		for head := 0; head < len(queue); head++ {
			u := queue[head]
			for _, v := range roads[u] {
				if dist[v] < 0 {
					dist[v] = dist[u] + 1
					queue = append(queue, v)
				}
			}
		}
		answer = append(answer, dist[n-1])
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomQueries(n int64, count int, span int64, seed *int64) [][2]int {
	// roads u -> v with 2 <= v - u <= span + 1, distinct, up to count
	// of them, fewer when 50 tries a road do not find them
	seen := map[[2]int64]bool{}
	queries := [][2]int{}
	for tries := 0; len(queries) < count && tries < 50*count; {
		tries++
		u := nextRandom(seed) % (n - 2)
		v := u + 2 + nextRandom(seed)%span
		if v < n && !seen[[2]int64{u, v}] {
			seen[[2]int64{u, v}] = true
			queries = append(queries, [2]int{int(u), int(v)})
		}
	}
	return queries
}

func main() {
	// 100 cases of 500 cities and 500 roads, the constraints' most, each
	// road of length 2 to 40; all drawn before any is answered
	seed := int64(3243)
	cases := [][][2]int{}
	for t := 0; t < 100; t++ {
		cases = append(cases, randomQueries(500, 500, 39, &seed))
	}
	total, check := int64(0), int64(0)
	for _, queries := range cases {
		answer := shortestDistanceAfterQueries(500, queries)
		folded := int64(0)
		for _, d := range answer {
			folded = (folded*31 + d) % 1000000007
		}
		total += answer[len(answer)-1]
		check = (check*31 + folded) % 1000000007
	}
	fmt.Printf("100 cases of 500 cities and 500 roads: last-distance sum %d, checksum %d\n", total, check)
}
