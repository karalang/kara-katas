// LeetCode #1855: Maximum Distance Between a Pair of Values -- the bench
// in Go: the ★ arm over 400 calls on 20 lists of 10^5 numbers, built once,
// each falling from 10^5 by 0 to 1 a step for the first ten and by 0 to 2
// for the rest, each call's two lists drawn from the checksum so far. Each
// call is handed slices of the lists, not copies.
package main

import "fmt"

func maxDistance(nums1, nums2 []int64) int64 {
	best := int64(0)
	i, j := 0, 0
	for i < len(nums1) && j < len(nums2) {
		if nums1[i] > nums2[j] {
			i++
		} else {
			if int64(j-i) > best {
				best = int64(j - i)
			}
			j++
		}
	}
	return best
}

var seed int64 = 1855

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 20)
	for l := range lists {
		step := int64(3)
		if l < 10 {
			step = 2
		}
		v := make([]int64, 100000)
		at := int64(100000)
		for i := range v {
			at -= nextRandom() % step
			if at < 1 {
				at = 1
			}
			v[i] = at
		}
		lists[l] = v
	}
	check := int64(0)
	for call := int64(0); call < 400; call++ {
		a := (check + call) % 20
		b := (check*7 + call) % 20
		check = (check*31 + maxDistance(lists[a], lists[b])) % 1000000007
	}
	fmt.Printf("400 calls: checksum %d\n", check)
}
