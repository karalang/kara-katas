// LeetCode #2917: Find the K-or of an Array -- the bench's Go mirror (see
// ../k_or.kara).
package main

import "fmt"

var seed int64 = 2917

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func findKOr(nums []int64, k int64) int64 {
	var answer int64
	for bit := 0; bit < 31; bit++ {
		var count int64
		for _, x := range nums {
			if (x>>bit)&1 == 1 {
				count++
			}
		}
		if count >= k {
			answer |= 1 << bit
		}
	}
	return answer
}

func main() {
	const count, rounds, n = 4000, 30, 50
	cases := make([][]int64, count)
	for c := range cases {
		odds := 2 + nextRandom()%7
		cases[c] = make([]int64, n)
		for i := range cases[c] {
			var x int64
			for bit := 0; bit < 31; bit++ {
				if nextRandom()%odds == 0 {
					x |= 1 << bit
				}
			}
			cases[c][i] = x
		}
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for c, nums := range cases {
			k := int64(1 + (c+round*7)%n)
			check = (check*31 + findKOr(nums, k)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d, %d rounds: checksum %d\n", count, n, rounds, check)
}
