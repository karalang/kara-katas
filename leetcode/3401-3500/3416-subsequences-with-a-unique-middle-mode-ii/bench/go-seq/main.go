// LeetCode #3416 bench -- Go: the star arm (fix the
// middle, sweep aggregate sums over compressed values) on 10
// random arrays from the LCG: 80000..100000 values over
// 0..7, so eight distinct values at the constraint scale and
// the O(n) sweep is the work. The checksum folds in each
// answer.
package main

import (
	"fmt"
	"sort"
)

const mod = 1000000007

func choose2(x int64) int64 { return x * (x - 1) / 2 }

func mulMod(a, b int64) int64 { return (a % mod) * (b % mod) % mod }

func subMod(a, b int64) int64 { return (a - b + mod) % mod }

func subsequencesWithMiddleMode(nums []int64) int64 {
	n := int64(len(nums))
	if n < 5 {
		return 0
	}
	vals := make([]int64, len(nums))
	copy(vals, nums)
	sort.Slice(vals, func(i, j int) bool { return vals[i] < vals[j] })
	deduped := make([]int64, 0, len(vals))
	for i, v := range vals {
		if i == 0 || v != vals[i-1] {
			deduped = append(deduped, v)
		}
	}
	vals = deduped
	codes := make([]int64, len(nums))
	for i, x := range nums {
		codes[i] = int64(sort.Search(len(vals), func(j int) bool { return vals[j] >= x }))
	}
	d := int64(len(vals))
	left := make([]int64, d)
	right := make([]int64, d)
	for i := int64(0); i < 2; i++ {
		left[codes[i]]++
	}
	for i := int64(3); i < n; i++ {
		right[codes[i]]++
	}
	// Aggregate sums over all values: pp/ss/ps/pss/spp for
	// sum left^2, sum right^2, sum left*right,
	// sum left*right^2 and sum left^2*right.
	var pp, ss, ps, pss, spp int64
	for v := int64(0); v < d; v++ {
		pp += left[v] * left[v]
		ss += right[v] * right[v]
		ps += left[v] * right[v]
		pss += left[v] * right[v] * right[v]
		spp += left[v] * left[v] * right[v]
	}
	var ans int64
	for i := int64(2); i < n-2; i++ {
		a := codes[i]
		la := left[a]
		ra := right[a]
		lo := i - la
		ro := n - 1 - i - ra
		leftPairs := (lo*lo - (pp - la*la)) / 2
		rightPairs := (ro*ro - (ss - ra*ra)) / 2
		tripleLeft := lo*rightPairs - ro*(ps-la*ra) + (pss - la*ra*ra)
		tripleRight := ro*leftPairs - lo*(ps-la*ra) + (spp - la*la*ra)
		cur := mulMod(choose2(i), choose2(n-1-i))
		cur = subMod(cur, mulMod(choose2(lo), choose2(ro)))
		cur = subMod(cur, mulMod(mulMod(la, lo), choose2(ro)))
		cur = subMod(cur, mulMod(mulMod(choose2(lo), ra), ro))
		cur = (cur + mulMod(la, tripleLeft)) % mod
		cur = (cur + mulMod(ra, tripleRight)) % mod
		ans = (ans + cur) % mod
		// codes[i] joins the left side, then codes[i+1]
		// leaves the right side; the aggregate updates run in
		// sequence, so they compose when the codes agree.
		l, r := left[a], right[a]
		pp += 2*l + 1
		ps += r
		pss += r * r
		spp += (2*l + 1) * r
		left[a]++
		b := codes[i+1]
		l, r = left[b], right[b]
		ss += -2*r + 1
		ps -= l
		pss += l * (-2*r + 1)
		spp -= l * l
		right[b]--
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3416
	var check int64
	for c := 0; c < 10; c++ {
		n := 80000 + nextRandom(&seed)%20001
		nums := make([]int64, 0, n)
		for v := int64(0); v < n; v++ {
			nums = append(nums, nextRandom(&seed)%8)
		}
		check = (check*131 + subsequencesWithMiddleMode(nums)) % 1000000007
	}
	fmt.Printf("10 random cases: checksum %d\n", check)
}
