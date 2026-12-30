// Bench for LeetCode #3697: the star arm on
// 500000 cases generated in the loop. The
// LCG seeded 3697 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- continues across cases,
// and each case combines two draws as n = 1
// + (d1 * 32768 + d2) % 1000000000, so n
// ranges over the constraint span toward the
// 10^9 ceiling and most cases are nine-digit
// numbers with a mix of zero and non-zero
// digits. Each case peels digits from the
// right, pushes digit * place for each
// non-zero digit, and reverses into
// descending order; generation is inside the
// timed region for every implementation. The
// sink folds the answer length and then each
// component in order with fold(check, v) =
// (check * 131 + v) % 1000000007, and prints
// "500000 cases: checksum N".

package main

import "fmt"

func decimalRepresentation(n int64) []int64 {
	var ans []int64
	m := n
	var place int64 = 1
	for m > 0 {
		digit := m % 10
		if digit != 0 {
			ans = append(ans, digit*place)
		}
		m /= 10
		place *= 10
	}
	for i, j := 0, len(ans)-1; i < j; i, j = i+1, j-1 {
		ans[i], ans[j] = ans[j], ans[i]
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3697)
	var check int64
	for c := 0; c < 500000; c++ {
		n := 1 + (nextRandom(&state)*32768+
			nextRandom(&state))%1000000000
		ans := decimalRepresentation(n)
		check = (check*131 + int64(len(ans))) % 1000000007
		for _, x := range ans {
			check = (check*131 + x) % 1000000007
		}
	}
	fmt.Printf("500000 cases: checksum %d\n", check)
}
