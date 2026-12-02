// Mirror of pairs.kara's bench (the ★ arm).
package main

import "fmt"

var seed int64 = 3164

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func value(top int64) int64 {
	hi := nextRandom()
	lo := nextRandom()
	return 1 + (hi*32768+lo)%top
}

func numberOfPairs(nums1, nums2 []int64, k int64) int64 {
	var top int64
	for _, a := range nums1 {
		top = max(top, a/k)
	}
	quotients := make([]int64, top+1)
	for _, a := range nums1 {
		if a%k == 0 {
			quotients[a/k]++
		}
	}
	copies := make([]int64, top+1)
	for _, b := range nums2 {
		if b <= top {
			copies[b]++
		}
	}
	var good int64
	for b := int64(1); b <= top; b++ {
		if copies[b] == 0 {
			continue
		}
		for multiple := b; multiple <= top; multiple += b {
			good += copies[b] * quotients[multiple]
		}
	}
	return good
}

func main() {
	tops := []int64{1000000, 100000, 10000, 1000, 100}
	type kase struct {
		nums1, nums2 []int64
		k            int64
	}
	cases := make([]kase, 0, 10)
	for c := 0; c < 10; c++ {
		nums1 := make([]int64, 100000)
		for i := range nums1 {
			nums1[i] = value(1000000)
		}
		nums2 := make([]int64, 100000)
		for i := range nums2 {
			nums2[i] = value(tops[c%5])
		}
		cases = append(cases, kase{nums1, nums2, int64(1 + c%2)})
	}
	var total, check int64
	for _, cs := range cases {
		pairs := numberOfPairs(cs.nums1, cs.nums2, cs.k)
		total += pairs
		check = (check*31 + pairs) % 1000000007
	}
	fmt.Printf("10 cases of 100000 and 100000 values: %d good pairs, checksum %d\n", total, check)
}
