// LeetCode #2605: Form Smallest Number From Two Digit Arrays -- the ★
// arm in Go, benched: the same masks and the same workload as
// digits.kara.
package main

import "fmt"

func maskOf(digits []int64) int64 {
	var mask int64
	for _, d := range digits {
		mask |= 1 << d
	}
	return mask
}

func lowestDigit(mask int64) int64 {
	d := int64(1)
	for (mask>>d)&1 == 0 {
		d++
	}
	return d
}

func minNumber(nums1, nums2 []int64) int64 {
	a, b := maskOf(nums1), maskOf(nums2)
	if a&b != 0 {
		return lowestDigit(a & b)
	}
	x, y := lowestDigit(a), lowestDigit(b)
	return min(x, y)*10 + max(x, y)
}

var seed int64 = 2605

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	pool := make([][]int64, 0, 4096)
	for k := 0; k < 4096; k++ {
		list := []int64{}
		for d := int64(1); d < 10; d++ {
			if nextRandom()%3 == 0 {
				at := nextRandom() % int64(len(list)+1)
				list = append(list, 0)
				copy(list[at+1:], list[at:])
				list[at] = d
			}
		}
		if len(list) == 0 {
			list = append(list, nextRandom()%9+1)
		}
		pool = append(pool, list)
	}
	var check int64
	for pass := int64(0); pass < 10000000; pass++ {
		i := nextRandom() % 4096
		j := nextRandom() % 4096
		check = (check*31 + minNumber(pool[i], pool[j]) + pass) % 1000000007
	}
	fmt.Printf("10000000 passes over 4096 digit lists: checksum %d\n", check)
}
