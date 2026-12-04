// LeetCode #3316 -- the bench, in Go, the same as removals.kara: one row
// over the pattern, best[j] the most targets removed from the letters
// read so far while they still hold the first j letters of the
// pattern; a letter is skipped, and removed if it is a target, or used
// for the next letter of the pattern, j running down.
package main

import "fmt"

func maxRemovals(source, pattern string, targets []int64) int64 {
	s := []byte(source)
	p := []byte(pattern)
	n := len(s)
	m := len(p)
	target := make([]bool, n)
	for _, i := range targets {
		target[i] = true
	}
	none := int64(-1)
	best := make([]int64, m+1)
	for j := range best {
		best[j] = none
	}
	best[0] = 0
	for i := 0; i < n; i++ {
		gain := int64(0)
		if target[i] {
			gain = 1
		}
		for j := m; j >= 0; j-- {
			value := none
			if best[j] != none {
				value = best[j] + gain
			}
			if j > 0 && s[i] == p[j-1] && best[j-1] != none && best[j-1] > value {
				value = best[j-1]
			}
			best[j] = value
		}
	}
	return best[m]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

type game struct {
	source, pattern string
	targets         []int64
}

func caseOf(n, m, letters, percent int64, seed *int64) game {
	src := make([]byte, n)
	for i := range src {
		src[i] = byte('a' + nextRandom(seed)%letters)
	}
	kept := make([]bool, n)
	chosen := int64(0)
	for chosen < m {
		i := nextRandom(seed) % n
		if !kept[i] {
			kept[i] = true
			chosen++
		}
	}
	pat := []byte{}
	for i := int64(0); i < n; i++ {
		if kept[i] {
			pat = append(pat, src[i])
		}
	}
	targets := []int64{}
	for i := int64(0); i < n; i++ {
		if nextRandom(seed)%100 < percent {
			targets = append(targets, i)
		}
	}
	return game{string(src), string(pat), targets}
}

func main() {
	// 30 sources of 3000 letters, the constraints' most, from the first 4,
	// each with a pattern of 400 of its letters and each place a target
	// with chance 1 in 2, all drawn before any is answered
	seed := int64(3316)
	cases := []game{}
	for k := 0; k < 30; k++ {
		cases = append(cases, caseOf(3000, 400, 4, 50, &seed))
	}
	total, check := int64(0), int64(0)
	for _, c := range cases {
		answer := maxRemovals(c.source, c.pattern, c.targets)
		total += answer
		check = (check*31 + answer + 1) % 1000000007
	}
	fmt.Printf("%d sources of 3000 letters: sum %d, checksum %d\n", len(cases), total, check)
}
