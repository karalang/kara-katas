// LeetCode #3533 bench -- Go: the
// star arm (subset remainder bitsets
// with greedy lexicographic
// construction) on 40 cases of n = 13
// with values in 1..=100000 and k in
// 90..=100, drawn from the LCG (seed
// 3533: the 13 values, then k, per
// case). Generation is inside the
// timed region. The checksum folds in
// each case's answer (its length, then
// each element).
// Go has no 128-bit integer, so a
// remainder bitset is a pair of uint64
// words (lo holds bits 0..63, hi bits
// 64..127) and the rotation within k
// bits is spelled out over the pair.
package main

import (
	"fmt"
	"sort"
)

type bitset struct {
	lo uint64
	hi uint64
}

func shl(b bitset, s uint) bitset {
	if s >= 64 {
		return bitset{0, b.lo << (s - 64)}
	}
	return bitset{b.lo << s,
		b.hi<<s | b.lo>>(64-s)}
}

func shr(b bitset, s uint) bitset {
	if s >= 64 {
		return bitset{b.hi >> (s - 64), 0}
	}
	return bitset{b.lo>>s | b.hi<<(64-s),
		b.hi >> s}
}

// rotate returns ((b << s) | (b >> (k-s)))
// masked to k bits: the remainder set
// shifted by s modulo k.
func rotate(b bitset, s int64, k int64) bitset {
	left := shl(b, uint(s))
	right := shr(b, uint(k-s))
	r := bitset{left.lo | right.lo,
		left.hi | right.hi}
	if k <= 64 {
		if k == 64 {
			r.hi = 0
		} else {
			r.lo &= (uint64(1) << uint(k)) - 1
			r.hi = 0
		}
	} else {
		r.hi &= (uint64(1) << uint(k-64)) - 1
	}
	return r
}

func hasBit(b bitset, i int64) bool {
	if i < 64 {
		return b.lo>>uint(i)&1 == 1
	}
	return b.hi>>uint(i-64)&1 == 1
}

func digitCount(v int64) int64 {
	d := int64(1)
	for v >= 10 {
		v /= 10
		d++
	}
	return d
}

func concatenatedDivisibility(nums []int64,
	k int64) []int64 {
	n := len(nums)
	if n == 0 {
		return []int64{}
	}
	vals := make([]int64, n)
	copy(vals, nums)
	sort.Slice(vals, func(i, j int) bool {
		return vals[i] < vals[j]
	})
	dig := make([]int64, n)
	for i := range vals {
		dig[i] = digitCount(vals[i])
	}
	masks := 1 << uint(n)
	totalDig := make([]int64, masks)
	for mask := 1; mask < masks; mask++ {
		i := 0
		for mask>>uint(i)&1 == 0 {
			i++
		}
		totalDig[mask] = totalDig[mask-(1<<uint(i))] +
			dig[i]
	}
	pow10 := []int64{1 % k}
	for i := int64(0); i < totalDig[masks-1]; i++ {
		pow10 = append(pow10,
			pow10[len(pow10)-1]*10%k)
	}
	dp := make([]bitset, masks)
	dp[0] = bitset{1, 0}
	for mask := 1; mask < masks; mask++ {
		var bits bitset
		for i := 0; i < n; i++ {
			if mask>>uint(i)&1 == 1 {
				sub := mask - (1 << uint(i))
				s := (vals[i] % k) *
					pow10[totalDig[sub]] % k
				rot := rotate(dp[sub], s, k)
				bits.lo |= rot.lo
				bits.hi |= rot.hi
			}
		}
		dp[mask] = bits
	}
	mask := masks - 1
	if !hasBit(dp[mask], 0) {
		return []int64{}
	}
	out := []int64{}
	var r int64
	for mask != 0 {
		prev := int64(-1)
		for i := 0; i < n; i++ {
			if mask>>uint(i)&1 == 1 &&
				vals[i] != prev {
				prev = vals[i]
				nr := (r*pow10[dig[i]] +
					vals[i]) % k
				sub := mask - (1 << uint(i))
				need := (k - nr*
					pow10[totalDig[sub]]%k) % k
				if hasBit(dp[sub], need) {
					out = append(out, vals[i])
					mask = sub
					r = nr
					break
				}
			}
		}
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func foldAnswer(check int64,
	answer []int64) int64 {
	c := (check*131 + int64(len(answer)) + 1) %
		1000000007
	for _, v := range answer {
		c = (c*131 + v) % 1000000007
	}
	return c
}

func main() {
	var seed int64 = 3533
	var check int64
	for tc := 0; tc < 40; tc++ {
		nums := make([]int64, 0, 13)
		for i := 0; i < 13; i++ {
			nums = append(nums,
				1+nextRandom(&seed)%100000)
		}
		k := 90 + nextRandom(&seed)%11
		check = foldAnswer(check,
			concatenatedDivisibility(nums, k))
	}
	fmt.Printf("40 cases: checksum %d\n", check)
}
