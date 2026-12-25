// Bench for LeetCode #3605: the
// star arm on 8 cases generated in
// the loop. Each case has n =
// 20000 values drawn from the LCG
// seeded 3605 -- state = (state *
// 1103515245 + 12345) %
// 2147483648, draw = state / 65536
// -- continuing across cases.
// First max_c is drawn uniform in
// 0..2000. Then each value is
// 1 + (draw * 32768 + draw) %
// 1000000000, two draws per
// element, so values lie in
// 1..1000000000. Generation is
// inside the timed region for
// every implementation. The sink
// folds every answer as check =
// (check * 131 + ans) % 1000000007
// and prints "8 cases: checksum
// N".

package main

import "fmt"

func starGcd(a0 int64, b0 int64) int64 {
	a := a0
	if a < 0 {
		a = -a
	}
	b := b0
	if b < 0 {
		b = -b
	}
	for b != 0 {
		t := a % b
		a = b
		b = t
	}
	return a
}

func starFeasible(st [][]int64,
	logs []int64, n int64,
	maxC int64, k int64) bool {
	if k >= n {
		return true
	}
	length := k + 1
	j := logs[length]
	span := int64(1) << j
	var used int64
	last := int64(-1)
	for l := int64(0); l < n-k; l++ {
		if last >= l {
			continue
		}
		g := starGcd(st[j][l],
			st[j][l+length-span])
		if g >= 2 {
			used++
			if used > maxC {
				return false
			}
			last = l + k
		}
	}
	return true
}

func minStable(nums []int64,
	maxC int64) int64 {
	n := int64(len(nums))
	if n == 0 {
		return 0
	}
	budget := maxC
	if budget < 0 {
		budget = 0
	}
	logs := make([]int64, n+1)
	for i := int64(2); i < n+1; i++ {
		logs[i] = logs[i/2] + 1
	}
	row0 := make([]int64, n)
	copy(row0, nums)
	st := [][]int64{row0}
	for j := int64(1); (int64(1) << j) <= n; j++ {
		span := int64(1) << j
		half := span / 2
		row := make([]int64, 0, n-span+1)
		for i := int64(0); i < n-span+1; i++ {
			row = append(row,
				starGcd(st[j-1][i],
					st[j-1][i+half]))
		}
		st = append(st, row)
	}
	lo := int64(0)
	hi := n
	ans := n
	for lo <= hi {
		mid := lo + (hi-lo)/2
		if starFeasible(st, logs, n,
			budget, mid) {
			ans = mid
			hi = mid - 1
		} else {
			lo = mid + 1
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	n := int64(20000)
	state := int64(3605)
	var check int64
	for c := 0; c < 8; c++ {
		maxC := nextRandom(&state) % 2001
		nums := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			hi := nextRandom(&state)
			lo := nextRandom(&state)
			nums = append(nums, 1+
				(hi*32768+lo)%1000000000)
		}
		ans := minStable(nums, maxC)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("8 cases: checksum %d\n", check)
}
