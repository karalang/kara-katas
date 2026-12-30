// Bench for LeetCode #3682: the star arm on
// 20 cases generated in the loop. Each case
// is two arrays of 100000 -- the length
// ceiling -- drawn from the 20001 values
// -10000..10000 by the LCG seeded 3682,
// state = (state * 1103515245 + 12345) %
// 2147483648, continuing across cases and
// across the two arrays, one step per
// element giving (state / 65536) % 20001 -
// 10000. About 19900 distinct values land
// in nums2's first-index map and nearly
// every nums1 element finds its value
// there, so both the map build and the
// lookup scan run hot; the answers land
// between 38 and 299. Generation is inside
// the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + ans + 1)
// % 1000000007 and prints "20 cases:
// checksum N".

package main

import "fmt"

func minimumSum(nums1, nums2 []int64) int64 {
	first := make(map[int64]int64)
	for j, x := range nums2 {
		if _, ok := first[x]; !ok {
			first[x] = int64(j)
		}
	}
	best := int64(-1)
	for i, x := range nums1 {
		if j, ok := first[x]; ok {
			cand := int64(i) + j
			if best == -1 || cand < best {
				best = cand
			}
		}
	}
	return best
}

func main() {
	state := int64(3682)
	var check int64
	for c := 0; c < 20; c++ {
		nums1 := make([]int64, 0, 100000)
		nums2 := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums1 = append(nums1,
				(state/65536)%20001-10000)
		}
		for i := 0; i < 100000; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums2 = append(nums2,
				(state/65536)%20001-10000)
		}
		ans := minimumSum(nums1, nums2)
		check = (check*131 + ans + 1) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
