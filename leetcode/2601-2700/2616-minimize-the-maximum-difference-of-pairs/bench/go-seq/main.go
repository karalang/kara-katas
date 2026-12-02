// LeetCode #2616: Minimize the Maximum Difference of Pairs -- the ★ arm in
// Go, benched: sorted, the limit binary-searched, the pairs within it
// counted greedily over neighbours, and the same workload as pairs.kara.
package main

import (
	"fmt"
	"sort"
)

var seed int64 = 2616

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func pairsWithin(s []int64, limit int64) int64 {
	var pairs int64
	for i := 1; i < len(s); {
		if s[i]-s[i-1] <= limit {
			pairs++
			i += 2
		} else {
			i++
		}
	}
	return pairs
}

func minimizeMax(nums []int64, p int64) int64 {
	s := append([]int64(nil), nums...)
	sort.Slice(s, func(a, b int) bool { return s[a] < s[b] })
	lo, hi := int64(0), s[len(s)-1]-s[0]
	for lo < hi {
		mid := (lo + hi) / 2
		if pairsWithin(s, mid) >= p {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return lo
}

func main() {
	const n = 20000
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = wide() % 1000000000
	}
	var check int64
	for pass := int64(0); pass < 600; pass++ {
		for j := 0; j < 100; j++ {
			at := wide() % n
			nums[at] = wide() % 1000000000
		}
		p := wide() % (n/2 + 1)
		check = (check*31 + minimizeMax(nums, p)%1000000007 + pass) % 1000000007
	}
	fmt.Printf("600 passes over 20000 numbers: checksum %d\n", check)
}
