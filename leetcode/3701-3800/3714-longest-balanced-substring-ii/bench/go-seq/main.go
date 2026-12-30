// Bench for LeetCode #3714: the star arm
// on 20 cases generated in the loop, each a
// 20000-character string over 'a'..'c' from
// the LCG seeded 3714 (state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536), continuing across cases.
// Each case splits by distinct count:
// longest run, per-pair prefix-difference
// maps with the third character as barrier,
// and a map from the pair of prefix
// differences to its first position;
// generation is inside the timed region for
// every implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "20 cases: checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

func pairBest(cs []rune, x rune, y rune) int64 {
	first := map[int64]int64{0: -1}
	var diff int64 = 0
	var best int64 = 0
	for i := 0; i < len(cs); i++ {
		if cs[i] != x && cs[i] != y {
			first = map[int64]int64{0: int64(i)}
			diff = 0
		} else {
			if cs[i] == x {
				diff++
			} else {
				diff--
			}
			if j, ok := first[diff]; ok {
				if int64(i)-j > best {
					best = int64(i) - j
				}
			} else {
				first[diff] = int64(i)
			}
		}
	}
	return best
}

func longestBalanced(s string) int64 {
	cs := []rune(s)
	var best int64 = 0
	var run int64 = 0
	for i := 0; i < len(cs); i++ {
		if i > 0 && cs[i] == cs[i-1] {
			run++
		} else {
			run = 1
		}
		if run > best {
			best = run
		}
	}
	for _, p := range [][2]rune{{'a', 'b'}, {'a', 'c'}, {'b', 'c'}} {
		if got := pairBest(cs, p[0], p[1]); got > best {
			best = got
		}
	}
	type key struct{ d1, d2 int64 }
	first := map[key]int64{{0, 0}: -1}
	var ca, cb, cc int64 = 0, 0, 0
	for i := 0; i < len(cs); i++ {
		if cs[i] == 'a' {
			ca++
		} else if cs[i] == 'b' {
			cb++
		} else {
			cc++
		}
		k := key{ca - cb, ca - cc}
		if j, ok := first[k]; ok {
			if int64(i)-j > best {
				best = int64(i) - j
			}
		} else {
			first[k] = int64(i)
		}
	}
	return best
}

func main() {
	letters := "abc"
	var seed int64 = 3714
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 20; c++ {
		buf := make([]byte, 0, 20000)
		for t := 0; t < 20000; t++ {
			buf = append(buf, letters[next()%3])
		}
		check = (check*131 + longestBalanced(string(buf))) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
