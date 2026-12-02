// LeetCode #1979 bench: ten lists of 1000 values up to 1000, each the
// multiples of its own factor, drawn once; then 250000 calls of the ★ arm,
// each on the list the checksum so far picks.
package main

import "fmt"

// the smallest and the largest in one walk, then Euclid's algorithm, the
// larger replaced by the remainder until it is zero
func findGCD(nums []int64) int64 {
	small, large := nums[0], nums[0]
	for _, x := range nums {
		small = min(small, x)
		large = max(large, x)
	}
	a, b := large, small
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

var seed int64 = 1979

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 10)
	for k := range lists {
		factor := 1 + nextRandom()%30
		list := make([]int64, 1000)
		for i := range list {
			list[i] = factor * (1 + nextRandom()%(1000/factor))
		}
		lists[k] = list
	}
	var check int64
	for c := 0; c < 250000; c++ {
		check = (check*31 + findGCD(lists[check%10])) % 1000000007
	}
	fmt.Printf("250000 calls: checksum %d\n", check)
}
