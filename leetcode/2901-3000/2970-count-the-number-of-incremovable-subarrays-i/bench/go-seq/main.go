// LeetCode #2970: Count the Number of Incremovable Subarrays I -- Go
// mirror of removable.kara (★): every subarray tried, and the numbers
// left around it read in order to see that each is above the one before.
package main

import "fmt"

func incremovableSubarrayCount(nums []int64) int64 {
	n := len(nums)
	var count int64
	for i := 0; i < n; i++ {
		for j := i; j < n; j++ {
			var last int64
			rising := true
			for t := 0; t < n; t++ {
				if t >= i && t <= j {
					continue
				}
				if nums[t] <= last {
					rising = false
					break
				}
				last = nums[t]
			}
			if rising {
				count++
			}
		}
	}
	return count
}

var seed int64 = 2970

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 2000, 3
	cases := make([][]int64, count)
	for c := range cases {
		v := make([]int64, 50)
		var x int64
		for i := range v {
			x += 1 + nextRandom()%2
			v[i] = x
		}
		at := nextRandom() % 50
		v[at] = max(v[at]-3, 1)
		cases[c] = v
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + incremovableSubarrayCount(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of 50 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
