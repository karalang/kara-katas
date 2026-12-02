// LeetCode #3158 -- the ★ arm in Go: a count for each value from 1 to 50,
// every value counted twice folded into the xor.
package main

import "fmt"

func duplicateNumbersXor(nums []int64) int64 {
	var count [51]int64
	for _, x := range nums {
		count[x]++
	}
	var xor int64
	for v := int64(1); v <= 50; v++ {
		if count[v] == 2 {
			xor ^= v
		}
	}
	return xor
}

var seed int64 = 3158

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(top int64) []int64 {
	var nums []int64
	for v := int64(1); v <= top; v++ {
		copies := nextRandom() % 3
		if int64(len(nums))+copies <= 50 {
			for c := int64(0); c < copies; c++ {
				nums = append(nums, v)
			}
		}
	}
	if len(nums) == 0 {
		nums = append(nums, 1+nextRandom()%top)
	}
	for i := len(nums) - 1; i >= 1; i-- {
		j := nextRandom() % int64(i+1)
		nums[i], nums[j] = nums[j], nums[i]
	}
	return nums
}

func main() {
	cases := make([][]int64, 50000)
	for c := range cases {
		cases[c] = draw(50)
	}
	var total, check int64
	for r := 0; r < 16; r++ {
		for _, nums := range cases {
			x := duplicateNumbersXor(nums)
			total += x
			check = (check*31 + x) % 1000000007
		}
	}
	fmt.Printf("50000 arrays of up to 50 values, 16 rounds: xor sum %d, checksum %d\n", total, check)
}
