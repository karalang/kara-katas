// LeetCode #3018: Maximum Number of Removal Queries That Can Be
// Processed I -- the bench twin of queries.kara: best[i][j], the most
// queries answered with nums[i..=j] left, each from one more value on
// either side, and the last value left answering one more.
package main

import "fmt"

func maximumProcessableQueries(nums, queries []int64) int64 {
	n, m := len(nums), len(queries)
	answers := func(done int, value int64) int {
		if done < m && value >= queries[done] {
			return done + 1
		}
		return done
	}
	best := make([][]int, n)
	for i := range best {
		best[i] = make([]int, n)
	}
	for i := 0; i < n; i++ {
		for j := n - 1; j >= i; j-- {
			here := 0
			if i > 0 {
				here = max(here, answers(best[i-1][j], nums[i-1]))
			}
			if j+1 < n {
				here = max(here, answers(best[i][j+1], nums[j+1]))
			}
			best[i][j] = here
		}
	}
	most := 0
	for i := 0; i < n; i++ {
		most = max(most, answers(best[i][i], nums[i]))
	}
	return int64(most)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 20, 1000, int64(5)
	seed := int64(3018)
	numsAll := make([][]int64, count)
	queriesAll := make([][]int64, count)
	for c := 0; c < count; c++ {
		numsAll[c] = make([]int64, n)
		for i := range numsAll[c] {
			numsAll[c][i] = 1 + nextRandom(&seed)%1000
		}
		queriesAll[c] = make([]int64, n)
		for i := range queriesAll[c] {
			queriesAll[c][i] = 1 + nextRandom(&seed)%1000
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + maximumProcessableQueries(numsAll[c], queriesAll[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d values and %d queries, %d rounds: checksum %d\n", count, n, n, rounds, check)
}
