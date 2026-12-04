// LeetCode #1818: Minimum Absolute Sum Difference -- the bench in Go: the
// ★ arm over 100 calls on runs of 50000 to 99999 positions cut from two
// lists of 10^5 values from 1 to 10^5, built once, each run's length drawn
// from the checksum so far.
package main

import (
	"fmt"
	"slices"
	"sort"
)

func minAbsoluteSumDiff(nums1, nums2 []int64) int64 {
	sorted := slices.Clone(nums1)
	slices.Sort(sorted)
	var total, gain int64
	for i := range nums1 {
		diff := nums1[i] - nums2[i]
		if diff < 0 {
			diff = -diff
		}
		total += diff
		at := sort.Search(len(sorted), func(j int) bool { return sorted[j] >= nums2[i] })
		if at < len(sorted) {
			gain = max(gain, diff-(sorted[at]-nums2[i]))
		}
		if at > 0 {
			gain = max(gain, diff-(nums2[i]-sorted[at-1]))
		}
	}
	return (total - gain) % 1000000007
}

var seed int64 = 1818

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	a := make([]int64, 0, 100000)
	b := make([]int64, 0, 100000)
	for i := 0; i < 100000; i++ {
		hi := nextRandom()
		a = append(a, 1+(hi*32768+nextRandom())%100000)
		hi = nextRandom()
		b = append(b, 1+(hi*32768+nextRandom())%100000)
	}
	var check int64
	for call := int64(0); call < 100; call++ {
		n := 50000 + (check+call)%50000
		got := minAbsoluteSumDiff(slices.Clone(a[:n]), slices.Clone(b[:n]))
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
