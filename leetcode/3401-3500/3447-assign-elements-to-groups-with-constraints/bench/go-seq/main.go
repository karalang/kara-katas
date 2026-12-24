// LeetCode #3447 bench -- Go: the star arm (sieve
// over group sizes: each distinct element value
// claims its still-unclaimed multiples, in index
// order) on 16 random cases from the LCG: 40000
// groups of 1..100000 and 40000 elements of
// 2..100000 (never 1, so the sieve never exits
// early). The checksum folds in each assigned
// index + 1. Generation is inside the timed
// region.
package main

import "fmt"

func assignElements(groups []int64, elements []int64) []int64 {
	var biggest int64
	for _, g := range groups {
		a := g
		if a < 0 {
			a = -a
		}
		if a > biggest {
			biggest = a
		}
	}
	best := make([]int64, biggest+1)
	for y := range best {
		best[y] = -1
	}
	seen := make(map[int64]bool)
	var firstPositive int64 = -1
	for j, x := range elements {
		if x >= 1 {
			if firstPositive < 0 {
				firstPositive = int64(j)
			}
			if x <= biggest && !seen[x] {
				seen[x] = true
				for y := x; y <= biggest; y += x {
					if best[y] < 0 {
						best[y] = int64(j)
					}
				}
				if x == 1 {
					break
				}
			}
		}
	}
	best[0] = firstPositive
	ans := make([]int64, len(groups))
	for i, g := range groups {
		a := g
		if a < 0 {
			a = -a
		}
		ans[i] = best[a]
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3447
	var check int64
	for c := 0; c < 16; c++ {
		groups := make([]int64, 0, 40000)
		for i := 0; i < 40000; i++ {
			groups = append(groups, 1+nextRandom(&seed)%100000)
		}
		elements := make([]int64, 0, 40000)
		for j := 0; j < 40000; j++ {
			elements = append(elements, 2+nextRandom(&seed)%99999)
		}
		ans := assignElements(groups, elements)
		for _, x := range ans {
			check = (check*131 + x + 1) % 1000000007
		}
	}
	fmt.Printf("16 queries: checksum %d\n", check)
}
