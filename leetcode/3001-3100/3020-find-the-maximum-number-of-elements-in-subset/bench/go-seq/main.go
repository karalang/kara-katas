// LeetCode #3020: Find the Maximum Number of Elements in Subset -- the
// bench twin of subset.kara: counts in a map, and from each value above
// 1 the chain squared while two copies are there; the 1s any odd number.
package main

import "fmt"

func maximumLength(nums []int64) int64 {
	counts := make(map[int64]int64)
	for _, x := range nums {
		counts[x]++
	}
	ones := counts[1]
	best := ones - 1
	if ones%2 == 1 {
		best = ones
	}
	best = max(best, 1)
	for x := range counts {
		if x == 1 {
			continue
		}
		var size int64
		v := x
		for {
			c := counts[v]
			if c == 0 {
				size--
				break
			}
			if c == 1 || v > 1000000000/v {
				size++
				break
			}
			size += 2
			v = v * v
		}
		best = max(best, size)
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 50, 100000, int64(3)
	seed := int64(3020)
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, n)
		for i := range cases[c] {
			base := 1 + nextRandom(&seed)%2000
			if nextRandom(&seed)%4 == 0 {
				cases[c][i] = base * base
			} else {
				cases[c][i] = base
			}
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + maximumLength(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, %d rounds: checksum %d\n", count, n, rounds, check)
}
