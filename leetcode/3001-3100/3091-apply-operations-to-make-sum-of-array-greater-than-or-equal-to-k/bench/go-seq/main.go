// LeetCode #3091 bench -- the ★ arm's mirror: every value x the copies
// may end at, x - 1 increases then ceil(k / x) - 1 duplicates.
package main

import "fmt"

func minOperations(k int64) int64 {
	best := int64(-1)
	for x := int64(1); x <= k; x++ {
		ops := (x - 1) + (k+x-1)/x - 1
		if best < 0 || ops < best {
			best = ops
		}
	}
	return best
}

func main() {
	top := int64(10000)
	var check int64
	for k := int64(1); k <= top; k++ {
		check = (check*31 + minOperations(k)) % 1000000007
	}
	fmt.Printf("every k from 1 to %d: checksum %d\n", top, check)
}
