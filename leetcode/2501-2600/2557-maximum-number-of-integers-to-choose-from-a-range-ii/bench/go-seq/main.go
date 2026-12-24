// LeetCode #2557 bench -- Go: the star arm (binary search on the
// threshold against sorted banned prefix sums) on 20
// random cases from the LCG: 1..32768 banned values in
// [1, 10^9] each, n = 10^9, and a max_sum of 10^9..10^15
// in steps of 10^9, so the sort of the banned list is the
// work and the answer runs into the tens of millions.
package main

import (
	"fmt"
	"sort"
)

func maxCount(banned []int64, n int64, maxSum int64) int64 {
	if n <= 0 || maxSum <= 0 {
		return 0
	}
	var barred []int64
	for _, b := range banned {
		if b >= 1 && b <= n {
			barred = append(barred, b)
		}
	}
	sort.Slice(barred, func(i, j int) bool { return barred[i] < barred[j] })
	deduped := barred[:0]
	for _, b := range barred {
		if len(deduped) == 0 || b != deduped[len(deduped)-1] {
			deduped = append(deduped, b)
		}
	}
	barred = deduped
	prefix := make([]int64, len(barred))
	var sum int64
	for i, b := range barred {
		sum += b
		prefix[i] = sum
	}
	lo := int64(0)
	hi := n
	for lo < hi {
		mid := lo + (hi-lo+1)/2
		k := sort.Search(len(barred), func(i int) bool { return barred[i] > mid })
		var bannedSum int64
		if k > 0 {
			bannedSum = prefix[k-1]
		}
		if mid*(mid+1)/2-bannedSum <= maxSum {
			lo = mid
		} else {
			hi = mid - 1
		}
	}
	k := sort.Search(len(barred), func(i int) bool { return barred[i] > lo })
	return lo - int64(k)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func wideRandom(seed *int64) int64 {
	return nextRandom(seed)*32768 + nextRandom(seed)
}

func main() {
	var seed int64 = 2557
	var check int64
	for c := 0; c < 20; c++ {
		blen := 1 + nextRandom(&seed)%100000
		var banned []int64
		for i := int64(0); i < blen; i++ {
			banned = append(banned, 1+wideRandom(&seed)%1000000000)
		}
		maxSum := (wideRandom(&seed)%1000000 + 1) * 1000000000
		got := maxCount(banned, 1000000000, maxSum)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
