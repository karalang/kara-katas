// LeetCode #3509 bench -- Go: the star arm (a
// DP over products whose states are bitsets of
// alternating sums, sentinel bucket for
// products over limit) on 60 random cases of
// 150 values in 0..=12 with k in -100..=100 and
// limit 5000 from the LCG (seed 3509; per case
// the 150 values are drawn first, then k).
// Generation is inside the timed region. The
// checksum folds in each answer + 1, so -1 and
// 0 fold differently.
package main

import (
	"fmt"
	"sort"
)

func maxProduct(nums []int64, k int64, limit int64) int64 {
	n := int64(len(nums))
	bound := 12 * ((n + 1) / 2)
	if k > bound || k < -bound {
		return -1
	}
	sent := limit + 1
	words := (2*bound + 64) / 64
	dp := make([]uint64, (limit+2)*2*words)
	reach := make([]bool, limit+2)
	var products []int64
	src0 := make([]uint64, words)
	src1 := make([]uint64, words)
	for i, x := range nums {
		// Sums after i + 1 elements lie within
		// span of 0, i.e. bit positions bound - span
		// to bound + span: only those words move.
		span := 12 * ((int64(i) + 2) / 2)
		lo := (bound - span) / 64
		hi := (bound + span) / 64
		var pending []int64
		if x == 0 {
			for w := lo; w <= hi; w++ {
				src0[w] = 0
				src1[w] = 0
			}
			for _, p := range products {
				base := p * 2 * words
				for w := lo; w <= hi; w++ {
					src0[w] |= dp[base+w]
					src1[w] |= dp[base+words+w]
				}
			}
			for w := lo; w <= hi; w++ {
				dp[w] |= src1[w]
				dp[words+w] |= src0[w]
			}
			if !reach[0] {
				reach[0] = true
				pending = append(pending, 0)
			}
		} else {
			for idx := len(products) - 1; idx >= 0; idx-- {
				p := products[idx]
				q := p * x
				if q > limit {
					q = sent
				}
				base := p * 2 * words
				for w := lo; w <= hi; w++ {
					src0[w] = dp[base+w]
					src1[w] = dp[base+words+w]
				}
				dst := q * 2 * words
				for w := lo; w <= hi; w++ {
					// par 0, take x: sum += x, par 1
					up := src0[w] << uint(x)
					if w > lo {
						up |= src0[w-1] >> uint(64-x)
					}
					dp[dst+words+w] |= up
					// par 1, take x: sum -= x, par 0
					down := src1[w] >> uint(x)
					if w < hi {
						down |= src1[w+1] << uint(64-x)
					}
					dp[dst+w] |= down
				}
				if !reach[q] {
					reach[q] = true
					pending = append(pending, q)
				}
			}
		}
		// Start a fresh subsequence [x].
		p0 := x
		if p0 > limit {
			p0 = sent
		}
		pos := x + bound
		cell := (p0*2+1)*words + pos/64
		dp[cell] |= 1 << uint(pos%64)
		if !reach[p0] {
			reach[p0] = true
			pending = append(pending, p0)
		}
		if len(pending) > 0 {
			products = append(products, pending...)
			sort.Slice(products, func(a, b int) bool {
				return products[a] < products[b]
			})
		}
	}
	pos := k + bound
	word := pos / 64
	bit := uint64(1) << uint(pos%64)
	for p := limit; p >= 0; p-- {
		if reach[p] &&
			(dp[p*2*words+word]&bit != 0 ||
				dp[(p*2+1)*words+word]&bit != 0) {
			return p
		}
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3509
	var check int64
	for c := 0; c < 60; c++ {
		nums := make([]int64, 150)
		for i := range nums {
			nums[i] = nextRandom(&seed) % 13
		}
		k := nextRandom(&seed)%201 - 100
		got := maxProduct(nums, k, 5000)
		check = (check*131 + (got + 1)) % 1000000007
	}
	fmt.Printf("60 random cases: checksum %d\n", check)
}
