// LeetCode #3428 bench -- Go: the star arm (sort,
// then a[i] * (F[i] + F[n-1-i]) with F from a
// truncated Pascal row) on 10 arrays from the LCG,
// each 20000 values in 0..32767 with k = 70, the
// constraint maximum for k at a fifth of the
// maximum n, so the O(n k) counting is measurable.
// The checksum folds in each answer. Generation is
// inside the timed region.
package main

import (
	"fmt"
	"sort"
)

func minMaxSums(nums []int64, k int64) int64 {
	n := int64(len(nums))
	if k <= 0 || n == 0 {
		return 0
	}
	kk := k
	if kk > n {
		kk = n
	}
	a := make([]int64, n)
	copy(a, nums)
	sort.Slice(a, func(i, j int) bool { return a[i] < a[j] })
	cur := make([]int64, kk)
	cur[0] = 1
	f := make([]int64, n)
	f[0] = 1
	for m := int64(0); m < n-1; m++ {
		v := (2*f[m] - cur[kk-1]) % 1000000007
		if v < 0 {
			v += 1000000007
		}
		f[m+1] = v
		for t := kk - 1; t >= 1; t-- {
			cur[t] = (cur[t] + cur[t-1]) % 1000000007
		}
	}
	var ans int64
	for i := int64(0); i < n; i++ {
		ways := f[i] + f[n-1-i]
		x := a[i] % 1000000007
		if x < 0 {
			x += 1000000007
		}
		ans = (ans + x*ways) % 1000000007
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3428
	var check int64
	for q := 0; q < 10; q++ {
		nums := make([]int64, 0, 20000)
		for v := 0; v < 20000; v++ {
			nums = append(nums, nextRandom(&seed))
		}
		got := minMaxSums(nums, 70)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("10 queries: checksum %d\n", check)
}
