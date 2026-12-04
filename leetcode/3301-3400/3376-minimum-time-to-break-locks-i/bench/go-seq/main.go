// LeetCode #3376 -- the bench in Go, the ★ arm: breaking a lock of strength
// s with factor x takes ceil(s / x) minutes, and the factor after j locks
// is 1 + j k; a table over the subsets of locks broken, each holding the
// least time to break them.
package main

import (
	"fmt"
	"math"
	"math/bits"
)

func findMinimumTime(strength []int64, k int64) int64 {
	n := len(strength)
	full := 1 << n
	best := make([]int64, full)
	for m := range best {
		best[m] = math.MaxInt64
	}
	best[0] = 0
	for mask := 0; mask < full; mask++ {
		if best[mask] == math.MaxInt64 {
			continue
		}
		x := 1 + int64(bits.OnesCount(uint(mask)))*k
		for i := 0; i < n; i++ {
			if mask&(1<<i) == 0 {
				next := mask | (1 << i)
				time := best[mask] + (strength[i]+x-1)/x
				if time < best[next] {
					best[next] = time
				}
			}
		}
	}
	return best[full-1]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func strengthDraw(seed *int64) int64 {
	// two draws a strength, since a draw is less than 32768
	a := nextRandom(seed)
	b := nextRandom(seed)
	return 1 + (a*32768+b)%1000000
}

func main() {
	// 8 locks, the constraints' most, strengths up to 10^6, drawn once;
	// then 20000 rounds, the r-th drawing one strength anew and answering
	// with k = 1 + r % 10
	seed := int64(3376)
	strength := make([]int64, 8)
	for i := range strength {
		strength[i] = strengthDraw(&seed)
	}
	var total, check int64
	for r := int64(0); r < 20000; r++ {
		strength[r%8] = strengthDraw(&seed)
		got := findMinimumTime(strength, 1+r%10)
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("20000 rounds over 8 locks: sum %d, checksum %d\n", total, check)
}
