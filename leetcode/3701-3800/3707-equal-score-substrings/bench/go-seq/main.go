// Bench for LeetCode #3707: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3707 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is a
// 100-character string (the length ceiling)
// drawn one character at a time over the full
// alphabet (draw % 26); generation is inside
// the timed region for every implementation.
// Each case sums the total, rejects an odd
// total, and walks the prefix toward half the
// total. The sink folds each answer as a bit
// with fold(check, bit), where fold(check, v)
// = (check * 131 + v) % 1000000007, and prints
// "20000 cases: checksum N" (741 of the cases
// answer true).
//

package main

import "fmt"

func equalScoreSubstrings(s string) bool {
	cs := []rune(s)
	if len(cs) < 2 {
		return false
	}
	var total int64
	for _, c := range cs {
		total += int64(c) - 96
	}
	if total%2 == 1 {
		return false
	}
	target := total / 2
	var prefix int64
	for i := 0; i < len(cs)-1; i++ {
		prefix += int64(cs[i]) - 96
		if prefix == target {
			return true
		}
		if prefix > target {
			return false
		}
	}
	return false
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func bit(ans bool) int64 {
	if ans {
		return 1
	}
	return 0
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	alpha := []rune("abcdefghijklmnopqrstuvwxyz")
	state := int64(3707)
	var check int64
	for c := 0; c < 20000; c++ {
		runes := make([]rune, 0, 100)
		for t := 0; t < 100; t++ {
			k := nextRandom(&state) % 26
			runes = append(runes, alpha[k])
		}
		s := string(runes)
		check = fold(check, bit(equalScoreSubstrings(s)))
	}
	fmt.Printf("20000 cases: checksum %d\n", check)
}
