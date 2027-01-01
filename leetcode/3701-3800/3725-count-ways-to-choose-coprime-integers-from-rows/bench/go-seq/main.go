// Bench for LeetCode #3725: the star
// arm on 100 cases generated in the
// loop, each a 60x60 matrix with values
// in 1..150, from the LCG seeded 3725
// (state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536),
// continuing across cases. Each case
// runs the Mobius inclusion: dp[d] is
// the product over rows of that row's
// count of multiples of d, and the
// answer is mu(d) * dp[d] summed over
// d, modulo 1000000007. Generation is
// inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// ((check * 131 + ans) % 1000000007 +
// 1000000007) % 1000000007 and prints
// "100 cases: checksum N".
// Untested: no Go toolchain here.
//
package main

import "fmt"

func mobius(d int64) int64 {
	n := d
	var cnt int64 = 0
	for p := int64(2); p*p <= n; p++ {
		if n%p == 0 {
			cnt++
			n /= p
			if n%p == 0 {
				return 0
			}
		}
	}
	if n > 1 {
		cnt++
	}
	if cnt%2 == 1 {
		return -1
	}
	return 1
}

func countCoprime(mat [][]int64) int64 {
	modv := int64(1000000007)
	var mx int64 = 0
	for _, row := range mat {
		for _, x := range row {
			if x > mx {
				mx = x
			}
		}
	}
	dp := make([]int64, mx+1)
	for d := range dp {
		dp[d] = 1
	}
	for _, row := range mat {
		freq := make([]int64, mx+1)
		for _, x := range row {
			freq[x]++
		}
		for d := int64(1); d <= mx; d++ {
			var cnt int64 = 0
			for mult := d; mult <= mx; mult += d {
				cnt += freq[mult]
			}
			dp[d] = dp[d] * cnt % modv
		}
	}
	var ans int64 = 0
	for d := int64(1); d <= mx; d++ {
		ans += mobius(d) * dp[d]
	}
	return ((ans % modv) + modv) % modv
}

func main() {
	var seed int64 = 3725
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 100; c++ {
		mat := make([][]int64, 0, 60)
		for r := 0; r < 60; r++ {
			row := make([]int64, 0, 60)
			for col := 0; col < 60; col++ {
				row = append(row, 1+next()%150)
			}
			mat = append(mat, row)
		}
		check = ((check*131+countCoprime(mat))%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("100 cases: checksum %d\n", check)
}
