// LeetCode #3012: Minimize Length of Array Using Operations -- the bench
// twin of shrink.kara: 1 when some value is not a multiple of the
// smallest, else the smallest's copies paired off.
package main

import "fmt"

func minimumArrayLength(nums []int64) int64 {
	m := nums[0]
	for _, x := range nums[1:] {
		if x < m {
			m = x
		}
	}
	for _, x := range nums {
		if x%m != 0 {
			return 1
		}
	}
	copies := int64(0)
	for _, x := range nums {
		if x == m {
			copies++
		}
	}
	return (copies + 1) / 2
}

var seed int64 = 3012

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n, rounds := 100, int64(100000), int64(5)
	cases := make([][]int64, count)
	for c := range cases {
		base := 1 + nextRandom()%1000
		nums := make([]int64, n)
		for i := range nums {
			nums[i] = base * (1 + nextRandom()%1000)
		}
		if c%2 == 1 {
			nums[nextRandom()%n] = base*1000 + 1
		}
		cases[c] = nums
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + minimumArrayLength(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, %d rounds: checksum %d\n", count, n, rounds, check)
}
