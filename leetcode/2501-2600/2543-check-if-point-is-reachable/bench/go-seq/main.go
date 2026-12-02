// LeetCode #2543 bench, Go: the ★ arm (the gcd by Euclid, then one bit
// set) over 1000000 points, 10 passes.
package main

import (
	"fmt"
	"math/bits"
)

var seed int64 = 2543

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func isReachable(x, y int64) bool {
	return bits.OnesCount64(uint64(gcd(x, y))) == 1
}

func main() {
	const n = 1000000
	xs := make([]int64, n)
	ys := make([]int64, n)
	for i := 0; i < n; i++ {
		xs[i] = wideRandom()%1000000000 + 1
		ys[i] = wideRandom()%1000000000 + 1
	}
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % n
		for i := int64(0); i < n; i++ {
			p := (start + i) % n
			var r int64
			if isReachable(xs[p], ys[p]) {
				r = 1
			}
			check = (check*3 + r + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 1000000 points: checksum %d\n", check)
}
