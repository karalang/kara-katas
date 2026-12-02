// LeetCode #1954 bench: 10^6 calls of the ★ arm, each on the
// `neededApples` up to 10^15 the checksum so far picks.
package main

import "fmt"

// the apples on the square of half-side n
func apples(n int64) int64 { return 2 * n * (n + 1) * (2*n + 1) }

// the least half-side whose square holds enough, by binary search
func minimumPerimeter(needed int64) int64 {
	lo, hi := int64(1), int64(100000)
	for lo < hi {
		mid := (lo + hi) / 2
		if apples(mid) >= needed {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return 8 * lo
}

func main() {
	var check int64
	for c := 0; c < 1000000; c++ {
		needed := 1 + check*1000003%1000000000000000
		check = (check*31 + minimumPerimeter(needed)) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
