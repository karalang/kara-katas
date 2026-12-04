// LeetCode #3347 -- the bench in Go, the ★ arm: sorted, and for each
// distinct value `v` the targets `v - k`, `v` and `v + k` tried,
// `sort.Search` counting the values in `[x - k, x + k]` and those equal
// to `x`.
package main

import (
	"fmt"
	"sort"
)

func maxFrequency(nums []int64, k, numOperations int64) int64 {
	s := append([]int64(nil), nums...)
	sort.Slice(s, func(i, j int) bool { return s[i] < s[j] })
	n := len(s)
	var best int64
	for i := 0; i < n; i++ {
		if i > 0 && s[i] == s[i-1] {
			continue
		}
		v := s[i]
		for _, x := range [3]int64{v - k, v, v + k} {
			from := sort.Search(n, func(j int) bool { return s[j] >= x-k })
			to := sort.Search(n, func(j int) bool { return s[j] > x+k })
			equal := sort.Search(n, func(j int) bool { return s[j] > x }) - sort.Search(n, func(j int) bool { return s[j] >= x })
			best = max(best, min(int64(to-from), int64(equal)+numOperations))
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

type kase struct {
	nums   []int64
	k, ops int64
}

func main() {
	// 20 arrays of 100000 values, the constraints' most, all drawn before
	// any is answered: values up to a top of 10^3 to 10^9, k up to 10^6,
	// and up to 100000 operations
	seed := int64(3347)
	cases := []kase{}
	for c := 0; c < 20; c++ {
		top := int64(1)
		e := 3 + nextRandom(&seed)%7
		for i := int64(0); i < e; i++ {
			top *= 10
		}
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			a := nextRandom(&seed)
			b := nextRandom(&seed)
			nums = append(nums, 1+(a*32768+b)%top)
		}
		k := nextRandom(&seed) * 32 % 1000001
		ops := nextRandom(&seed) * 4 % 100001
		cases = append(cases, kase{nums, k, ops})
	}
	var total, check int64
	for _, c := range cases {
		best := maxFrequency(c.nums, c.k, c.ops)
		total += best
		check = (check*31 + best) % 1000000007
	}
	fmt.Printf("%d arrays of 100000 values: sum %d, checksum %d\n", len(cases), total, check)
}
