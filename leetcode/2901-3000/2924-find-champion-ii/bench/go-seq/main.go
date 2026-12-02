// LeetCode #2924: Find Champion II -- the bench's Go mirror (see
// ../champion.kara).
package main

import "fmt"

var seed int64 = 2924

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func findChampion(n int, edges [][2]int64) int64 {
	indegree := make([]int64, n)
	for _, e := range edges {
		indegree[e[1]]++
	}
	champion := int64(-1)
	for team := 0; team < n; team++ {
		if indegree[team] == 0 {
			if champion >= 0 {
				return -1
			}
			champion = int64(team)
		}
	}
	return champion
}

func main() {
	const count, rounds, n = 2000, 100, 100
	odds := []int64{1, 3, 20, 200}
	cases := make([][][2]int64, count)
	for c := 0; c < count; c++ {
		order := make([]int64, n)
		for i := range order {
			order[i] = int64(i)
		}
		for i := n - 1; i >= 1; i-- {
			j := nextRandom() % int64(i+1)
			order[i], order[j] = order[j], order[i]
		}
		var edges [][2]int64
		for a := 0; a < n; a++ {
			for b := a + 1; b < n; b++ {
				if nextRandom()%odds[c%4] == 0 {
					edges = append(edges, [2]int64{order[a], order[b]})
				}
			}
		}
		cases[c] = edges
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, edges := range cases {
			check = (check*31 + findChampion(n, edges) + 1 + round) % 1000000007
		}
	}
	fmt.Printf("%d DAGs of %d, %d rounds: checksum %d\n", count, n, rounds, check)
}
