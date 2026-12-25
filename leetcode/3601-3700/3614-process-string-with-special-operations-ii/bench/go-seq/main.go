// Bench for LeetCode #3614: the
// star arm on 50 queries, each a
// string of 100000 operations
// generated in the loop from the
// LCG seeded 3614 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state /
// 65536 -- continuing across
// queries. Each operation draws
// once: a '#' every 2000
// operations while the tracked
// result length is positive and
// at most 490000000000000 (so
// the length doubles 39
// times and ends near 9 * 10^14,
// huge but under the 10^15
// ceiling), otherwise a letter
// (draw % 10 < 6, the letter
// (draw / 10) % 26), a '*'
// (draw % 10 in 6..7) or a '%'
// (draw % 10 in 8..9), the
// tracked length updated as the
// result would be. Then k is
// four draws folded as
// k = (k * 32768 + draw) %
// 1000000000000000. Generation
// is inside the timed region for
// every implementation. The sink
// folds every answer's character
// code as check = (check * 131 +
// code) % 1000000007 and prints
// "50 cases: checksum N".

package main

import "fmt"

func processStrK(cs []byte, k int64) byte {
	lens := make([]int64, 1, len(cs)+1)
	var length int64
	for _, c := range cs {
		switch c {
		case '*':
			if length > 0 {
				length--
			}
		case '#':
			if length > 500000000000000000 {
				length = 1000000000000000000
			} else {
				length *= 2
			}
		case '%':
		default:
			if length < 1000000000000000000 {
				length++
			}
		}
		lens = append(lens, length)
	}
	if k < 0 || k >= lens[len(cs)] {
		return '.'
	}
	idx := k
	for i := len(cs) - 1; i >= 0; i-- {
		c := cs[i]
		prev := lens[i]
		switch c {
		case '*':
		case '#':
			if idx >= prev {
				idx -= prev
			}
		case '%':
			idx = prev - 1 - idx
		default:
			if idx == prev {
				return c
			}
		}
	}
	return '.'
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3614
	var check int64
	for q := 0; q < 50; q++ {
		s := make([]byte, 0, 100000)
		var length int64
		for i := 0; i < 100000; i++ {
			r := nextRandom(&state)
			if i%2000 == 1999 && length > 0 &&
				length <= 490000000000000 {
				s = append(s, '#')
				length *= 2
			} else if r%10 < 6 {
				s = append(s,
					byte('a'+(r/10)%26))
				length++
			} else if r%10 < 8 {
				s = append(s, '*')
				if length > 0 {
					length--
				}
			} else {
				s = append(s, '%')
			}
		}
		var k int64
		for j := 0; j < 4; j++ {
			k = (k*32768 +
				nextRandom(&state)) %
				1000000000000000
		}
		check = (check*131 +
			int64(processStrK(s, k))) %
			1000000007
	}
	fmt.Printf("50 cases: checksum %d\n",
		check)
}
