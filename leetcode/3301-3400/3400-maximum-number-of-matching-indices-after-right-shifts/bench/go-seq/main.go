// LeetCode #3400 bench -- Go: the star arm (count offset
// votes: each equal pair (i, j) votes for shift
// (j - i) mod n, via a value-to-indices map) on 500 random
// array pairs from the LCG: length 2000..2500, values in
// 0..32767, so equal pairs are sparse (about n^2/32768 per
// case) and the work is building the index map. The
// checksum folds in each answer.
package main

import "fmt"

func maximumMatchingIndices(nums1 []int64, nums2 []int64) int64 {
	n := int64(len(nums1))
	pos := make(map[int64][]int64)
	for j, v := range nums2 {
		pos[v] = append(pos[v], int64(j))
	}
	counts := make(map[int64]int64)
	var best int64
	for i, v := range nums1 {
		for _, j := range pos[v] {
			k := (j - int64(i) + n) % n
			counts[k]++
			if counts[k] > best {
				best = counts[k]
			}
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3400
	var check int64
	for c := 0; c < 500; c++ {
		n := 2000 + nextRandom(&seed)%501
		nums1 := make([]int64, 0, n)
		for v := int64(0); v < n; v++ {
			nums1 = append(nums1, nextRandom(&seed))
		}
		nums2 := make([]int64, 0, n)
		for v := int64(0); v < n; v++ {
			nums2 = append(nums2, nextRandom(&seed))
		}
		check = (check*131 + maximumMatchingIndices(nums1, nums2)) % 1000000007
	}
	fmt.Printf("500 random cases: checksum %d\n", check)
}
