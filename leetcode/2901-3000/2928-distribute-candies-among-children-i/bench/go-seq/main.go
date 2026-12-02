// LeetCode #2928: Distribute Candies Among Children I -- the bench's Go
// mirror (see ../candies.kara).
package main

import "fmt"

func distributeCandies(n, limit int64) int64 {
	var ways int64
	for a := int64(0); a <= min(n, limit); a++ {
		for b := int64(0); b <= min(n-a, limit); b++ {
			if n-a-b <= limit {
				ways++
			}
		}
	}
	return ways
}

func main() {
	const rounds = 300
	var check int64
	for round := int64(0); round < rounds; round++ {
		for n := int64(1); n <= 50; n++ {
			for limit := int64(1); limit <= 50; limit++ {
				check = (check*31 + distributeCandies(n, limit) + round) % 1000000007
			}
		}
	}
	fmt.Printf("2500 cases, %d rounds: checksum %d\n", rounds, check)
}
