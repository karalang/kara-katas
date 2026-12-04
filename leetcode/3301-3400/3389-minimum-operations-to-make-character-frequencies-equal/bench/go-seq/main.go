// LeetCode #3389 bench -- mirrors good.kara: every letter ends at 0 or at
// a common count t; for each t, the letters walked in order, a letter
// short of t able to take the excess of the letter before it at the
// larger of the two, not their sum.
package main

import (
	"fmt"
	"math"
)

func makeStringGood(s string) int64 {
	var counts [26]int64
	for k := 0; k < len(s); k++ {
		counts[s[k]-'a']++
	}
	var top int64
	for _, c := range counts {
		top = max(top, c)
	}
	best := int64(math.MaxInt64)
	for t := int64(1); t <= top; t++ {
		var twoBack, oneBack int64
		for i := 0; i < 26; i++ {
			x := counts[i]
			var alone int64
			if x >= t {
				alone = x - t
			} else {
				alone = min(x, t-x)
			}
			here := oneBack + alone
			if i > 0 && x < t {
				p := counts[i-1]
				excess := p
				if p >= t {
					excess = p - t
				}
				here = min(here, twoBack+max(excess, t-x))
			}
			twoBack = oneBack
			oneBack = here
		}
		best = min(best, oneBack)
	}
	return best
}

// ---- the bench --------------------------------------------------------

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 2 * 10^4 letters, the constraints' most, from the first 4, drawn
	// once; then 200 rounds, the r-th setting one letter anew and
	// answering again
	seed := int64(3389)
	n := 20000
	letters := make([]byte, n)
	for k := range letters {
		letters[k] = byte('a' + nextRandom(&seed)%4)
	}
	var total, check int64
	for r := 0; r < 200; r++ {
		letters[r*7919%n] = byte('a' + nextRandom(&seed)%4)
		got := makeStringGood(string(letters))
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("200 rounds over 20000 letters: sum %d, checksum %d\n", total, check)
}
