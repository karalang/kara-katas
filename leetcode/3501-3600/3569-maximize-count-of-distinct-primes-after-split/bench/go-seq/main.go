// LeetCode #3569 bench -- Go: the star
// arm (sieve, per-prime occurrence
// sets, lazy segment tree over split
// positions with range-add and root
// maximum; each answer is the distinct
// prime count plus the largest number
// of prime intervals [first, last)
// covering one split position) on 20
// cases of n = 20000 and q = 20000
// generated in the loop from the LCG
// (seed 3569, continuing across cases):
// each value combines two draws as (hi
// * 32768 + lo) % 100000 + 1, and each
// query is an index draw modulo 20000
// followed by a value drawn the same
// way. Generation is inside the timed
// region for every implementation, and
// so is the sieve and occurrence-set
// build inside maximum_count, which
// runs once per case. The sink folds
// every answer as check = (check * 131
// + got) % 1000000007. Occurrence sets
// are sorted slices, one per value,
// read through their first and last
// elements. Untested: no Go toolchain.
package main

import (
	"fmt"
	"sort"
)

func sieve(maxv int64) []bool {
	isPrime := make([]bool, maxv+1)
	for i := range isPrime {
		isPrime[i] = true
	}
	isPrime[0] = false
	if maxv >= 1 {
		isPrime[1] = false
	}
	for i := int64(2); i*i <= maxv; i++ {
		if isPrime[i] {
			for j := i * i; j <= maxv; j += i {
				isPrime[j] = false
			}
		}
	}
	return isPrime
}

func segAdd(mx, lz []int64, node, lo, hi,
	ql, qr, delta int64) {
	if qr <= lo || hi <= ql {
		return
	}
	if ql <= lo && hi <= qr {
		mx[node] += delta
		lz[node] += delta
		return
	}
	mid := (lo + hi) / 2
	segAdd(mx, lz, node*2, lo, mid,
		ql, qr, delta)
	segAdd(mx, lz, node*2+1, mid, hi,
		ql, qr, delta)
	left := mx[node*2]
	right := mx[node*2+1]
	if right > left {
		left = right
	}
	mx[node] = left + lz[node]
}

func occInsert(set []int64, x int64) []int64 {
	i := sort.Search(len(set),
		func(i int) bool { return set[i] >= x })
	if i < len(set) && set[i] == x {
		return set
	}
	set = append(set, 0)
	copy(set[i+1:], set[i:])
	set[i] = x
	return set
}

func occRemove(set []int64, x int64) []int64 {
	i := sort.Search(len(set),
		func(i int) bool { return set[i] >= x })
	if i >= len(set) || set[i] != x {
		return set
	}
	return append(set[:i], set[i+1:]...)
}

func bump(occ [][]int64, mx, lz []int64,
	splits, value, delta int64) {
	set := occ[value]
	if len(set) >= 2 {
		first := set[0]
		last := set[len(set)-1]
		if first < last {
			segAdd(mx, lz, 1, 0, splits,
				first, last, delta)
		}
	}
}

func maximumCount(nums []int64,
	queries [][2]int64) []int64 {
	n := int64(len(nums))
	if n <= 1 {
		return make([]int64, len(queries))
	}
	a := make([]int64, n)
	copy(a, nums)
	maxv := int64(2)
	for _, x := range a {
		if x > maxv {
			maxv = x
		}
	}
	for _, q := range queries {
		if q[1] > maxv {
			maxv = q[1]
		}
	}
	isPrime := sieve(maxv)
	occ := make([][]int64, maxv+1)
	for i := int64(0); i < n; i++ {
		x := a[i]
		if x >= 2 && isPrime[x] {
			occ[x] = occInsert(occ[x], i)
		}
	}
	splits := n - 1
	mx := make([]int64, 4*splits+4)
	lz := make([]int64, 4*splits+4)
	var distinct int64
	for v := int64(2); v <= maxv; v++ {
		if isPrime[v] && len(occ[v]) > 0 {
			distinct++
			bump(occ, mx, lz, splits, v, 1)
		}
	}
	ans := make([]int64, 0, len(queries))
	for _, q := range queries {
		idx, val := q[0], q[1]
		old := a[idx]
		if old != val {
			if old >= 2 && isPrime[old] {
				bump(occ, mx, lz, splits,
					old, -1)
				occ[old] = occRemove(
					occ[old], idx)
				if len(occ[old]) == 0 {
					distinct--
				} else {
					bump(occ, mx, lz, splits,
						old, 1)
				}
			}
			a[idx] = val
			if val >= 2 && isPrime[val] {
				if len(occ[val]) == 0 {
					distinct++
				} else {
					bump(occ, mx, lz, splits,
						val, -1)
				}
				occ[val] = occInsert(
					occ[val], idx)
				bump(occ, mx, lz, splits,
					val, 1)
			}
		}
		ans = append(ans, distinct+mx[1])
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func nextValue(seed *int64) int64 {
	hi := nextRandom(seed)
	lo := nextRandom(seed)
	return (hi*32768+lo)%100000 + 1
}

func main() {
	seed := int64(3569)
	var check int64
	for c := 0; c < 20; c++ {
		nums := make([]int64, 0, 20000)
		for i := 0; i < 20000; i++ {
			nums = append(nums,
				nextValue(&seed))
		}
		queries := make([][2]int64, 0, 20000)
		for i := 0; i < 20000; i++ {
			idx := nextRandom(&seed) % 20000
			queries = append(queries,
				[2]int64{idx,
					nextValue(&seed)})
		}
		for _, got := range maximumCount(
			nums, queries) {
			check = (check*131 + got) %
				1000000007
		}
	}
	fmt.Printf("20 cases: checksum %d\n",
		check)
}
