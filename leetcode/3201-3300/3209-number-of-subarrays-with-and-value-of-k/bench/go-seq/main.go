// Mirror of subarrays.kara (the ★ arm) and its bench.
package main

import "fmt"

type pair struct{ value, starts int64 }

func countSubarrays(nums []int64, k int64) int64 {
	var ending []pair
	var count int64
	for _, x := range nums {
		var next []pair
		for _, p := range ending {
			v := p.value & x
			if len(next) > 0 && next[len(next)-1].value == v {
				next[len(next)-1].starts += p.starts
			} else {
				next = append(next, pair{v, p.starts})
			}
		}
		if len(next) > 0 && next[len(next)-1].value == x {
			next[len(next)-1].starts++
		} else {
			next = append(next, pair{x, 1})
		}
		for _, p := range next {
			if p.value == k {
				count += p.starts
			}
		}
		ending = next
	}
	return count
}

var seed int64 = 3209

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var arrays [][]int64
	var ks []int64
	for t := 0; t < 4; t++ {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = 536870911 ^ (1 << (nextRandom() % 29))
		}
		start := nextRandom() % 99990
		k := int64(536870911)
		for _, v := range nums[start : start+4] {
			k &= v
		}
		arrays = append(arrays, nums)
		ks = append(ks, k)
	}
	var total, check int64
	for round := 0; round < 3; round++ {
		for t, nums := range arrays {
			count := countSubarrays(nums, ks[t])
			total += count
			check = (check*31 + count) % 1000000007
		}
	}
	fmt.Printf("4 arrays of 100000 values, 3 rounds: count sum %d, checksum %d\n", total, check)
}
