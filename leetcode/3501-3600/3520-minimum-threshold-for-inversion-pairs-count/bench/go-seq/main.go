// LeetCode #3520 bench -- Go: the star arm
// (binary search the threshold, Fenwick
// counting of the pairs with difference
// in [1, x], early stop at k) on 6 arrays
// of n = 10000 values in 1..=1000000000
// from the LCG (seed 3520, two draws per
// value combined as
// (r1 * 32768 + r2) % 1000000000), each
// queried once with k = 12500000
// (n^2 / 8, about half the expected
// positive inversion pairs). Generation
// is inside the timed region; the queries
// dominate it. The checksum folds in each
// answer + 1.
package main

import (
	"fmt"
	"sort"
)

func fenwickAdd(bit []int64, idx int, delta int64) {
	i := idx + 1
	for i < len(bit) {
		bit[i] += delta
		i += i & -i
	}
}

func fenwickSum(bit []int64, idx int) int64 {
	var total int64
	i := idx
	for i > 0 {
		total += bit[i]
		i -= i & -i
	}
	return total
}

func countPairs(nums []int64, vals []int64,
	x int64, cap int64) int64 {
	bit := make([]int64, len(vals)+2)
	var total int64
	for _, v := range nums {
		lo := sort.Search(len(vals), func(i int) bool {
			return vals[i] >= v+1
		})
		hi := sort.Search(len(vals), func(i int) bool {
			return vals[i] > v+x
		})
		total += fenwickSum(bit, hi) - fenwickSum(bit, lo)
		if total >= cap {
			return total
		}
		idx := sort.Search(len(vals), func(i int) bool {
			return vals[i] >= v
		})
		fenwickAdd(bit, idx, 1)
	}
	return total
}

func minThreshold(nums []int64, k int64) int64 {
	if k < 1 || len(nums) < 2 {
		return -1
	}
	vals := make([]int64, len(nums))
	copy(vals, nums)
	sort.Slice(vals, func(i, j int) bool {
		return vals[i] < vals[j]
	})
	uniq := vals[:0]
	for _, v := range vals {
		if len(uniq) == 0 || uniq[len(uniq)-1] != v {
			uniq = append(uniq, v)
		}
	}
	vals = uniq
	lo := int64(1)
	hi := vals[len(vals)-1] - vals[0]
	if hi < 1 {
		return -1
	}
	ans := int64(-1)
	for lo <= hi {
		mid := lo + (hi-lo)/2
		if countPairs(nums, vals, mid, k) >= k {
			ans = mid
			hi = mid - 1
		} else {
			lo = mid + 1
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3520
	var check int64
	for a := 0; a < 6; a++ {
		nums := make([]int64, 10000)
		for i := range nums {
			r1 := nextRandom(&seed)
			r2 := nextRandom(&seed)
			nums[i] = 1 + (r1*32768+r2)%1000000000
		}
		ans := minThreshold(nums, 12500000)
		check = (check*131 + ans + 1) % 1000000007
	}
	fmt.Printf("6 arrays: checksum %d\n", check)
}
