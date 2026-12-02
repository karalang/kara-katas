// LeetCode #1968 bench: ten lists of 10^5 distinct values from 0 to 10^5,
// in random orders, drawn once; then 100 calls of the ★ arm, each on the
// list the checksum so far picks, the answer folded into the checksum.

package main

import (
	"fmt"
	"slices"
)

func rearrangeArray(nums []int64) []int64 {
	// sorted, then each pair after the first swapped, which zigzags the
	// values: every middle element is above both neighbours or below both,
	// so with distinct values none is their average
	a := slices.Clone(nums)
	slices.Sort(a)
	for i := 1; i+1 < len(a); i += 2 {
		a[i], a[i+1] = a[i+1], a[i]
	}
	return a
}

var seed int64 = 1968

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 10)
	for k := range lists {
		pool := make([]int64, 100001)
		for i := range pool {
			pool[i] = int64(i)
		}
		for i := int64(100000); i >= 1; i-- {
			j := nextRandom() % (i + 1)
			pool[i], pool[j] = pool[j], pool[i]
		}
		lists[k] = pool[:100000]
	}
	var check int64
	for r := 0; r < 100; r++ {
		a := rearrangeArray(lists[check%10])
		for _, x := range a {
			check = (check*31 + x) % 1000000007
		}
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
