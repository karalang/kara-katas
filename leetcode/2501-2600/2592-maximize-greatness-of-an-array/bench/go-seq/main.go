// LeetCode #2592: Maximize Greatness of an Array -- the ★ arm in Go,
// benched: the same sort and two pointers and the same workload as
// greatness.kara.
package main

import (
	"fmt"
	"sort"
)

func maximizeGreatness(nums []int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(i, j int) bool { return sorted[i] < sorted[j] })
	var j int64
	for _, x := range sorted {
		if x > sorted[j] {
			j++
		}
	}
	return j
}

var seed int64 = 2592

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func randomValue() int64 {
	return wide() % 1000
}

func main() {
	arrays := make([][]int64, 4)
	for a := range arrays {
		arrays[a] = make([]int64, 100000)
		for i := range arrays[a] {
			arrays[a][i] = randomValue()
		}
	}
	count := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 30; pass++ {
		for a := range arrays {
			at := wide() % 100000
			arrays[a][at] = randomValue()
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + maximizeGreatness(arrays[(start+i)%count]) + pass) % 1000000007
		}
	}
	fmt.Printf("30 passes over 4 arrays of 100000 values: checksum %d\n", check)
}
