// LeetCode #2594: Minimum Time to Repair Cars -- the ★ arm in Go,
// benched: the same binary search, the integer square root taken from
// math.Sqrt and corrected by a step either way, and the same workload as
// repair.kara.
package main

import (
	"fmt"
	"math"
)

func isqrt(x int64) int64 {
	r := int64(math.Sqrt(float64(x)))
	for r*r > x {
		r--
	}
	for (r+1)*(r+1) <= x {
		r++
	}
	return r
}

func repairable(ranks []int64, t int64) int64 {
	var done int64
	for _, r := range ranks {
		done += isqrt(t / r)
	}
	return done
}

func repairCars(ranks []int64, cars int64) int64 {
	best := ranks[0]
	for _, r := range ranks {
		if r < best {
			best = r
		}
	}
	lo, hi := int64(1), best*cars*cars
	for lo < hi {
		mid := lo + (hi-lo)/2
		if repairable(ranks, mid) >= cars {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return lo
}

var seed int64 = 2594

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	teams := make([][]int64, 4)
	for t := range teams {
		teams[t] = make([]int64, 10000)
		for i := range teams[t] {
			teams[t][i] = nextRandom()%100 + 1
		}
	}
	count := int64(len(teams))
	var check int64
	for pass := int64(0); pass < 20; pass++ {
		for t := range teams {
			at := nextRandom() % 10000
			teams[t][at] = nextRandom()%100 + 1
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + repairCars(teams[(start+i)%count], 1000000) + pass) % 1000000007
		}
	}
	fmt.Printf("20 passes over 4 teams of 10000 mechanics, 10^6 cars: checksum %d\n", check)
}
