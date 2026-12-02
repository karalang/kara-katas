// LeetCode #3141 -- the ★ arm in Go: m less the fewest bit flips from
// each value to the complement of some value, found by one breadth-first
// search over all 2^m masks from every complement at once.
package main

import "fmt"

func maxHammingDistances(nums []int64, m int64) []int64 {
	size := int64(1) << m
	full := size - 1
	flips := make([]int64, size)
	for i := range flips {
		flips[i] = -1
	}
	queue := make([]int64, 0, size)
	for _, x := range nums {
		target := x ^ full
		if flips[target] == -1 {
			flips[target] = 0
			queue = append(queue, target)
		}
	}
	for head := 0; head < len(queue); head++ {
		mask := queue[head]
		for bit := int64(0); bit < m; bit++ {
			next := mask ^ (int64(1) << bit)
			if flips[next] == -1 {
				flips[next] = flips[mask] + 1
				queue = append(queue, next)
			}
		}
	}
	out := make([]int64, len(nums))
	for i, x := range nums {
		out[i] = m - flips[x]
	}
	return out
}

var seed int64 = 3141

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	cases := [][]int64{}
	for width := int64(14); width <= 17; width++ {
		nums := make([]int64, 100000)
		for i := range nums {
			a := nextRandom()
			b := nextRandom()
			nums[i] = (a*32768 + b) % (int64(1) << width)
		}
		cases = append(cases, nums)
	}
	check := int64(0)
	for r := 0; r < 6; r++ {
		for _, nums := range cases {
			for _, a := range maxHammingDistances(nums, 17) {
				check = (check*31 + a) % 1000000007
			}
		}
	}
	fmt.Printf("4 arrays of 100000 values of 17 bits, 6 rounds: checksum %d\n", check)
}
