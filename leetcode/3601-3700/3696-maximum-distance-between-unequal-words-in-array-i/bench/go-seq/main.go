// Bench for LeetCode #3696: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3696 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is an
// array of 100 words, the secondary constraint
// ceiling, each word "b" when the draw is a
// multiple of 8 and "a" otherwise, so about
// twelve words in a hundred are "b", the
// endpoints usually match, and the answer
// shrinks in from 100 by the run of "a"s at the
// nearer end (answers run from 57 to 100, with
// 4357 of the 20000 answering the full 100).
// Each case runs the two endpoint scans --
// first index differing from the last word,
// last index differing from the first -- and
// takes the wider span; generation is inside
// the timed region for every implementation.
// The sink folds each answer with
// fold(check, ans), where fold(check, v) =
// (check * 131 + v) % 1000000007, and prints
// "20000 cases: checksum N".

package main

import "fmt"

func maxDistanceWords(words []string) int64 {
	n := int64(len(words))
	if n < 2 {
		return 0
	}
	var best int64
	for i := int64(0); i < n; i++ {
		if words[i] != words[n-1] {
			best = n - i
			break
		}
	}
	for j := n - 1; j >= 0; j-- {
		if words[j] != words[0] {
			if j+1 > best {
				best = j + 1
			}
			break
		}
	}
	return best
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3696)
	var check int64
	for c := 0; c < 20000; c++ {
		words := make([]string, 0, 100)
		for i := 0; i < 100; i++ {
			if nextRandom(&state)%8 == 0 {
				words = append(words, "b")
			} else {
				words = append(words, "a")
			}
		}
		check = fold(check,
			maxDistanceWords(words))
	}
	fmt.Printf("20000 cases: checksum %d\n",
		check)
}
