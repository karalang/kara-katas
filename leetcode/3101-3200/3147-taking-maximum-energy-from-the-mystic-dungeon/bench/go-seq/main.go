// LeetCode #3147 -- the ★ arm in Go: the energy gained starting from i
// is energy[i] plus the energy gained starting from i + k, filled in one
// pass from the end, the largest kept.
package main

import (
	"fmt"
	"math"
)

func maximumEnergy(energy []int64, k int) int64 {
	n := len(energy)
	gained := make([]int64, n)
	best := int64(math.MinInt64)
	for i := n - 1; i >= 0; i-- {
		gained[i] = energy[i]
		if i+k < n {
			gained[i] += gained[i+k]
		}
		best = max(best, gained[i])
	}
	return best
}

var seed int64 = 3147

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	jumps := []int{1, 2, 7, 64, 317, 1000, 50000, 99999}
	dungeons := [][]int64{}
	for d := 0; d < 8; d++ {
		energy := make([]int64, 100000)
		for i := range energy {
			energy[i] = nextRandom()%2001 - 1000
		}
		dungeons = append(dungeons, energy)
	}
	check := int64(0)
	for r := 0; r < 40; r++ {
		for d := 0; d < 8; d++ {
			check = (check*31 + maximumEnergy(dungeons[d], jumps[d]) + 1000) % 1000000007
		}
	}
	fmt.Printf("8 dungeons of 100000 energies, 40 rounds: checksum %d\n", check)
}
