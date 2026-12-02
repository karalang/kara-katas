// LeetCode #3040: Maximum Number of Operations With the Same Score II
// -- the bench twin of score.kara: for each of the three scores the
// first operation can have, a table over every remaining stretch
// nums[i..j), filled from the short stretches up.
package main

import "fmt"

func maxOperations(nums []int64) int64 {
	n := len(nums)
	scores := []int64{nums[0] + nums[1], nums[n-2] + nums[n-1], nums[0] + nums[n-1]}
	var best int64
	for _, score := range scores {
		most := make([][]int64, n+1)
		for i := range most {
			most[i] = make([]int64, n+1)
		}
		for length := 2; length <= n; length++ {
			for i := 0; i+length <= n; i++ {
				j := i + length
				var here int64
				if nums[i]+nums[i+1] == score {
					here = max(here, 1+most[i+2][j])
				}
				if nums[j-2]+nums[j-1] == score {
					here = max(here, 1+most[i][j-2])
				}
				if nums[i]+nums[j-1] == score {
					here = max(here, 1+most[i+1][j-1])
				}
				most[i][j] = here
			}
		}
		best = max(best, most[0][n])
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, size = 10, 2000
	seed := int64(3040)
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, size)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom(&seed)%3
		}
	}
	var check int64
	for _, nums := range cases {
		check = (check*31 + maxOperations(nums)) % 1000000007
	}
	fmt.Printf("%d arrays of %d values: checksum %d\n", count, size, check)
}
