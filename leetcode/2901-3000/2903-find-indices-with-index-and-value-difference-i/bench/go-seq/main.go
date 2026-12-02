// LeetCode #2903: Find Indices With Index and Value Difference I -- the
// bench's Go mirror (see ../indices.kara).
package main

import "fmt"

var seed int64 = 2903

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func findIndices(nums []int64, d, v int64) [2]int64 {
	n := int64(len(nums))
	for i := int64(0); i < n; i++ {
		for j := i + d; j < n; j++ {
			if abs(nums[i]-nums[j]) >= v {
				return [2]int64{i, j}
			}
		}
	}
	return [2]int64{-1, -1}
}

func main() {
	const count, rounds, n = 100000, 20, 100
	type kase struct {
		nums []int64
		d, v int64
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, n)
		for i := range nums {
			nums[i] = nextRandom() % 51
		}
		d := nextRandom() % (n + 1)
		v := nextRandom() % 51
		cases = append(cases, kase{nums, d, v})
	}
	var found, check int64
	for round := int64(0); round < rounds; round++ {
		for _, k := range cases {
			pair := findIndices(k.nums, k.d, k.v)
			if pair[0] >= 0 {
				found++
			}
			check = (check*31 + (pair[0]+1)*101 + pair[1] + 1 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d, %d rounds: %d pairs found, checksum %d\n", count, n, rounds, found, check)
}
