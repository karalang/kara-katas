// Bench for LeetCode #3700: the star arm on 16
// cases generated in the loop. The LCG seeded
// 3700 -- state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continues across cases, and each case draws m
// uniform in 28..36 then n = 1000000000 - draw
// % 1000000, just below the n ceiling, with l =
// 1 and r = m. Each case runs the symmetry-
// reduced matrix exponentiation: the m by m
// matrix T[y][z] = 1 exactly when y + z > m -
// 1, applied to the length-2 up-count vector
// A[y] = y by binary exponentiation over n - 2,
// answering 2 * sum(A) modulo 1000000007;
// generation is inside the timed region for
// every implementation. The sink folds each
// answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "16 cases: checksum
// N".
//

package main

import "fmt"

func matMul(a, b [][]int64, m int64) [][]int64 {
	c := make([][]int64, m)
	for i := int64(0); i < m; i++ {
		c[i] = make([]int64, m)
		var since int64
		for k := int64(0); k < m; k++ {
			aik := a[i][k]
			if aik != 0 {
				for j := int64(0); j < m; j++ {
					c[i][j] += aik * b[k][j]
				}
				since++
				if since == 8 {
					for j := int64(0); j < m; j++ {
						c[i][j] %= 1000000007
					}
					since = 0
				}
			}
		}
		for j := int64(0); j < m; j++ {
			c[i][j] %= 1000000007
		}
	}
	return c
}

func zigzagArraysII(n, l, r int64) int64 {
	m := r - l + 1
	if n <= 0 || m <= 0 {
		return 0
	}
	if n == 1 {
		return m % 1000000007
	}
	base := make([][]int64, m)
	for y := int64(0); y < m; y++ {
		base[y] = make([]int64, m)
		for z := int64(0); z < m; z++ {
			if y+z > m-1 {
				base[y][z] = 1
			}
		}
	}
	vec := make([]int64, m)
	for y := int64(0); y < m; y++ {
		vec[y] = y
	}
	e := n - 2
	for e > 0 {
		if e&1 == 1 {
			next := make([]int64, m)
			for i := int64(0); i < m; i++ {
				var acc int64
				for k := int64(0); k < m; k++ {
					acc = (acc + base[i][k]*vec[k]) % 1000000007
				}
				next[i] = acc
			}
			vec = next
		}
		e >>= 1
		if e > 0 {
			base = matMul(base, base, m)
		}
	}
	var total int64
	for y := int64(0); y < m; y++ {
		total = (total + vec[y]) % 1000000007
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
	state := int64(3700)
	var check int64
	for c := 0; c < 16; c++ {
		m := 28 + nextRandom(&state)%9
		n := 1000000000 - nextRandom(&state)%1000000
		check = fold(check, zigzagArraysII(n, 1, m))
	}
	fmt.Printf("16 cases: checksum %d\n", check)
}
