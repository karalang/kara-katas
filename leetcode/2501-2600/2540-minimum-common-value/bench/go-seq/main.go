// LeetCode #2540 bench, Go: the ★ arm (two pointers, the smaller value
// passed) over 40 pairs of sorted arrays of 100001 values, 10 passes.
package main

import (
	"fmt"
	"slices"
)

var seed int64 = 2540

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

func getCommon(a, b []int64) int64 {
	i, j := 0, 0
	for i < len(a) && j < len(b) {
		if a[i] == b[j] {
			return a[i]
		}
		if a[i] < b[j] {
			i++
		} else {
			j++
		}
	}
	return -1
}

func main() {
	as := make([][]int64, 40)
	bs := make([][]int64, 40)
	for c := range as {
		as[c] = make([]int64, 0, 100001)
		bs[c] = make([]int64, 0, 100001)
		for i := 0; i < 100000; i++ {
			as[c] = append(as[c], wideRandom()%500000000*2+2)
			bs[c] = append(bs[c], wideRandom()%500000000*2+1)
		}
		shared := wideRandom()%1000000000 + 1
		as[c] = append(as[c], shared)
		bs[c] = append(bs[c], shared)
		slices.Sort(as[c])
		slices.Sort(bs[c])
	}
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % 40
		for i := int64(0); i < 40; i++ {
			c := (start + i) % 40
			check = (check*131 + getCommon(as[c], bs[c]) + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 40 pairs of 100001 values: checksum %d\n", check)
}
