// Bench for LeetCode #3699: the star arm on
// 20 cases generated in the loop. The LCG
// seeded 3699 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case draws
// a length n uniform in 250..500, a width m
// uniform in 250..500 and l uniform in
// 1..1500 (so r = l + m - 1 stays within the
// 2000 ceiling), about 2.47 million DP cells
// in all. Each case runs the symmetry-folded
// suffix DP: one up array, a reverse suffix
// pass and a forward copy per round, the
// answer twice the final sum modulo 10^9 + 7;
// generation is inside the timed region for
// every implementation. The sink folds each
// answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "20 cases: checksum
// N".

package main

import "fmt"

func zigZagArrays(n, l, r int64) int64 {
	m := r - l + 1
	if n <= 0 || m <= 0 {
		return 0
	}
	if n == 1 {
		return m % 1000000007
	}
	up := make([]int64, m)
	for i := range up {
		up[i] = 1
	}
	suf := make([]int64, m+1)
	for round := int64(1); round < n; round++ {
		var run int64
		for i := m - 1; i >= 0; i-- {
			run = (run + up[i]) % 1000000007
			suf[i] = run
		}
		for j := int64(0); j < m; j++ {
			up[j] = suf[m-j]
		}
	}
	var total int64
	for i := int64(0); i < m; i++ {
		total = (total + up[i]) % 1000000007
	}
	return (2 * total) % 1000000007
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3699)
	var check int64
	for c := 0; c < 20; c++ {
		n := 250 + nextRandom(&state)%251
		m := 250 + nextRandom(&state)%251
		l := 1 + nextRandom(&state)%1500
		check = fold(check,
			zigZagArrays(n, l, l+m-1))
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
