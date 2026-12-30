// Bench for LeetCode #3662: the star
// arm on 120 cases generated in the
// loop. Each case is a string of n =
// 25000 lowercase letters drawn from
// the LCG seeded 3662 -- state = (state
// * 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across cases. The first draw of a
// case sets k to 950 or 1000 by its
// parity; each letter is then 'a' +
// draw % 26, so each of the 26 letters
// occurs about 962 times and roughly
// half of them fall below either
// threshold: kept results run from 4645
// to all 25000 characters, about 15676
// on average, and every case counts all
// 25000 letters and builds its result,
// so no case exits early. The work is
// the two passes over the string --
// counting into the 26-slot table, then
// filtering into the output -- on top
// of the same generation loop every
// implementation runs. Generation is
// inside the timed region for every
// implementation. The sink folds each
// result as fold(check, result length)
// then fold(check, char code) per
// character, where fold(check, v) =
// (check * 131 + v) % 1000000007, and
// prints "120 cases: checksum N".

package main

import "fmt"

type pair struct {
	c     rune
	count int64
}

func filterCharacters(s string, k int64) string {
	if k <= 1 {
		return ""
	}
	var counts [26]int64
	var other []pair
	for _, c := range s {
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
	out := make([]rune, 0, len(s))
	for _, c := range s {
		idx := int64(c) - 'a'
		var copies int64
		if idx >= 0 && idx < 26 {
			copies = counts[idx]
		} else {
			for _, p := range other {
				if p.c == c {
					copies = p.count
				}
			}
		}
		if copies < k {
			out = append(out, c)
		}
	}
	return string(out)
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3662)
	var check int64
	for c := 0; c < 120; c++ {
		k := int64(1000)
		if nextRandom(&state)%2 == 0 {
			k = 950
		}
		cs := make([]rune, 0, 25000)
		for i := 0; i < 25000; i++ {
			cs = append(cs, rune('a'+
				nextRandom(&state)%26))
		}
		ans := filterCharacters(string(cs), k)
		check = fold(check,
			int64(len([]rune(ans))))
		for _, ch := range ans {
			check = fold(check, int64(ch))
		}
	}
	fmt.Printf("120 cases: checksum %d\n", check)
}
