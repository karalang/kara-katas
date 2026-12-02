// LeetCode #2682: Find the Losers of the Circular Game -- benchmark. The
// ★ arm's game: the ball followed round the circle, each friend who gets
// it marked, until it reaches one already marked. The same workload as
// losers.kara.
package main

import "fmt"

func circularGameLosers(n, k int64) []int64 {
	got := make([]bool, n)
	var at, turn int64 = 0, 1
	for !got[at] {
		got[at] = true
		at = (at + turn*k) % n
		turn++
	}
	losers := []int64{}
	for f := int64(0); f < n; f++ {
		if !got[f] {
			losers = append(losers, f+1)
		}
	}
	return losers
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2682
	var check int64
	for n := int64(1); n <= 3000; n++ {
		for j := 0; j < 30; j++ {
			k := nextRandom(&seed)%n + 1
			losers := circularGameLosers(n, k)
			var sum int64
			for _, x := range losers {
				sum += x
			}
			check = (check*1009 + int64(len(losers))*7 + sum) % 1000000007
		}
	}
	fmt.Printf("90000 games of up to 3000 friends: checksum %d\n", check)
}
