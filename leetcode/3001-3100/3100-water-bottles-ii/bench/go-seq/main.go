// LeetCode #3100 bench -- the ★ arm's mirror: only the empties matter;
// while they reach the rate, trade for a full bottle, drink it and raise
// the rate.
package main

import "fmt"

func maxBottlesDrunk(numBottles, numExchange int64) int64 {
	drunk := numBottles
	empty := numBottles
	rate := numExchange
	for empty >= rate {
		empty -= rate
		rate++
		drunk++
		empty++
	}
	return drunk
}

func main() {
	count := int64(64000)
	total, check := int64(0), int64(0)
	for x := int64(1); x <= count; x++ {
		drunk := maxBottlesDrunk(25*x, 1+x%100)
		total += drunk
		check = (check*31 + drunk) % 1000000007
	}
	fmt.Printf("%d pairs up to %d bottles: drunk %d, checksum %d\n", count, 25*count, total, check)
}
