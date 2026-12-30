// Bench for LeetCode #3692: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3692 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is a
// string of 100 lowercase letters, the
// constraint ceiling, each letter 'a' +
// draw % 26 after one LCG step, so each of
// the 26 letters occurs about 4 times and the
// majority group runs from 4 to 14 distinct
// characters, about 7 on average. Each case
// counts its letters into the 26-slot table,
// builds the group-size table, picks the
// majority group (most distinct, ties toward
// larger k) and collects it sorted;
// generation is inside the timed region for
// every implementation. The sink folds each
// result as fold(check, result length) then
// fold(check, char code) per character, where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "20000 cases:
// checksum N".
//

package main

import (
	"fmt"
	"sort"
)

type pair struct {
	c     rune
	count int64
}

func majorityFreq(s string) string {
	runes := []rune(s)
	n := int64(len(runes))
	if n == 0 {
		return ""
	}
	var counts [26]int64
	var other []pair
	for _, c := range runes {
		idx := int64(c) - 'a'
		if idx >= 0 && idx < 26 {
			counts[idx]++
		} else {
			found := false
			for i := range other {
				if other[i].c == c {
					other[i].count++
					found = true
				}
			}
			if !found {
				other = append(other,
					pair{c, 1})
			}
		}
	}
	groups := make([]int64, n+1)
	for i := 0; i < 26; i++ {
		if counts[i] > 0 {
			groups[counts[i]]++
		}
	}
	for _, p := range other {
		groups[p.count]++
	}
	var bestK int64
	var bestSize int64
	for k := int64(1); k <= n; k++ {
		if groups[k] > bestSize ||
			(groups[k] == bestSize &&
				groups[k] > 0) {
			bestSize = groups[k]
			bestK = k
		}
	}
	var picked []rune
	for i := 0; i < 26; i++ {
		if counts[i] == bestK {
			picked = append(picked,
				rune('a'+i))
		}
	}
	for _, p := range other {
		if p.count == bestK {
			picked = append(picked, p.c)
		}
	}
	sort.Slice(picked, func(i, j int) bool {
		return picked[i] < picked[j]
	})
	return string(picked)
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3692)
	var check int64
	for c := 0; c < 20000; c++ {
		cs := make([]rune, 0, 100)
		for i := 0; i < 100; i++ {
			cs = append(cs, rune('a'+
				nextRandom(&state)%26))
		}
		ans := majorityFreq(string(cs))
		check = fold(check,
			int64(len([]rune(ans))))
		for _, ch := range ans {
			check = fold(check, int64(ch))
		}
	}
	fmt.Printf("20000 cases: checksum %d\n",
		check)
}
