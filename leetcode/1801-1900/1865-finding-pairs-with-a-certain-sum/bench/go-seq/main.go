// LeetCode #1865: Finding Pairs With a Certain Sum -- the bench in Go: the
// same ★ algorithm and workload as find_sum_pairs.kara.
package main

import "fmt"

type FindSumPairs struct {
	nums1  []int64
	nums2  []int64
	counts map[int64]int64
}

func newFindSumPairs(nums1, nums2 []int64) *FindSumPairs {
	counts := make(map[int64]int64)
	for _, x := range nums2 {
		counts[x]++
	}
	return &FindSumPairs{nums1, nums2, counts}
}

func (p *FindSumPairs) add(index, val int64) {
	old := p.nums2[index]
	p.counts[old]--
	p.nums2[index] = old + val
	p.counts[old+val]++
}

func (p *FindSumPairs) count(tot int64) int64 {
	var pairs int64
	for _, x := range p.nums1 {
		pairs += p.counts[tot-x]
	}
	return pairs
}

var seed int64 = 1865

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	nums1 := make([]int64, 1000)
	for i := range nums1 {
		nums1[i] = 1 + nextRandom()%1000
	}
	nums2 := make([]int64, 100000)
	for i := range nums2 {
		nums2[i] = 1 + nextRandom()%1000
	}
	p := newFindSumPairs(nums1, nums2)
	var check int64
	for call := int64(0); call < 400000; call++ {
		r := check*7 + call
		if r%2 == 0 {
			p.add(r%100000, 1+r%1000)
			check = (check*31 + 1) % 1000000007
		} else {
			check = (check*31 + p.count(2+r%2000)) % 1000000007
		}
	}
	fmt.Printf("400000 calls: checksum %d\n", check)
}
