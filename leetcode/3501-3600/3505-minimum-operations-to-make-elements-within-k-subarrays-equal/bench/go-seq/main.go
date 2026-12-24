// LeetCode #3505 bench -- Go: the star arm's
// sliding-median window costs plus the two-row
// DP, on 10 arrays from the LCG (seed 3505),
// each 10000 values in -1000000..1000000 (two
// draws combined per value, since one draw only
// reaches 32767), x = 250, k = 15. Go has no
// ordered map in the standard library, so the
// window is kept in two Fenwick trees over the
// coordinate-compressed values, one holding
// counts and one sums; the count tree finds the
// median by binary lifting and the prefix
// counts/sums price the window. The checksum
// folds in each answer. Generation is inside
// the timed region.
package main

import (
	"fmt"
	"sort"
)

func bitAdd(bit []int64, m, at int, delta int64) {
	for i := at; i <= m; i += i & -i {
		bit[i] += delta
	}
}

func bitPrefix(bit []int64, at int) int64 {
	var total int64
	for i := at; i > 0; i -= i & -i {
		total += bit[i]
	}
	return total
}

// smallest 1-based position whose prefix count
// reaches rank, by binary lifting
func bitKth(bitCount []int64, m int, rank int64) int {
	idx := 0
	step := 1
	for step*2 <= m {
		step *= 2
	}
	for ; step > 0; step /= 2 {
		next := idx + step
		if next <= m && bitCount[next] < rank {
			idx = next
			rank -= bitCount[next]
		}
	}
	return idx + 1
}

func minOperations(nums []int64, x, k int) int64 {
	n := len(nums)
	sorted := make([]int64, n)
	copy(sorted, nums)
	sort.Slice(sorted, func(i, j int) bool { return sorted[i] < sorted[j] })
	vals := make([]int64, 0, n)
	for _, v := range sorted {
		if len(vals) == 0 || vals[len(vals)-1] != v {
			vals = append(vals, v)
		}
	}
	m := len(vals)
	bitCount := make([]int64, m+2)
	bitSum := make([]int64, m+2)
	indexOf := func(v int64) int {
		return sort.Search(m, func(i int) bool { return vals[i] >= v }) + 1
	}
	costs := make([]int64, n-x+1)
	var windowSum int64
	for i := 0; i < n; i++ {
		if i >= x {
			at := indexOf(nums[i-x])
			bitAdd(bitCount, m, at, -1)
			bitAdd(bitSum, m, at, -nums[i-x])
			windowSum -= nums[i-x]
		}
		at := indexOf(nums[i])
		bitAdd(bitCount, m, at, 1)
		bitAdd(bitSum, m, at, nums[i])
		windowSum += nums[i]
		if i+1 >= x {
			pos := bitKth(bitCount, m, int64((x+1)/2))
			med := vals[pos-1]
			leftN := bitPrefix(bitCount, pos)
			leftSum := bitPrefix(bitSum, pos)
			costs[i+1-x] = med*leftN - leftSum +
				(windowSum - leftSum) -
				med*(int64(x)-leftN)
		}
	}
	const inf = int64(1) << 62
	prev := make([]int64, n+1)
	for t := 0; t < k; t++ {
		cur := make([]int64, n+1)
		for i := range cur {
			cur[i] = inf
		}
		for i := 1; i <= n; i++ {
			cur[i] = cur[i-1]
			if i >= x && prev[i-x] != inf {
				cand := prev[i-x] + costs[i-x]
				if cand < cur[i] {
					cur[i] = cand
				}
			}
		}
		prev = cur
	}
	return prev[n]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3505
	var check int64
	for c := 0; c < 10; c++ {
		nums := make([]int64, 10000)
		for i := range nums {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			nums[i] = (hi*32768+lo)%2000001 - 1000000
		}
		got := minOperations(nums, 250, 15)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("10 random cases: checksum %d\n", check)
}
