// Bench for LeetCode #3675: the star arm on 120
// cases generated in the loop. Each case is a
// string of n = 25000 lowercase letters drawn from
// the LCG seeded 3675 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw = state /
// 65536 -- continuing across cases. The first draw
// of a case sets a base letter, draw % 23, and each
// letter is then base + draw % 4, so a case uses a
// four-letter window of the alphabet and its
// answer, set by the smallest non-'a' letter
// present, varies from case to case (4 to 25 over
// these 120 cases) instead of saturating at 25 as a
// full-alphabet string of this length would. Every
// case scans all 25000 letters taking the maximum
// distance to 'a', so no case exits early.
// Generation is inside the timed region for every
// implementation. The sink folds each answer as
// check = (check * 131 + ans) % 1000000007 and
// prints "120 cases: checksum N".

package main

import "fmt"

func minOperations(s string) int64 {
	var best int64
	for _, c := range s {
		if c >= 'a' && c <= 'z' {
			dist := (26 - (int64(c) - 'a')) % 26
			if dist > best {
				best = dist
			}
		}
	}
	return best
}

func fold(check, ans int64) int64 {
	return (check*131 + ans) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3675)
	var check int64
	for c := 0; c < 120; c++ {
		base := nextRandom(&state) % 23
		cs := make([]rune, 0, 25000)
		for i := 0; i < 25000; i++ {
			cs = append(cs, rune('a'+base+
				nextRandom(&state)%4))
		}
		check = fold(check,
			minOperations(string(cs)))
	}
	fmt.Printf("120 cases: checksum %d\n", check)
}
