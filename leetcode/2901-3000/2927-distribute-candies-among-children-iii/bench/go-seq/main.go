// LeetCode #2927: Distribute Candies Among Children III -- the bench's
// Go mirror (see ../candies.kara).
package main

import "fmt"

var seed int64 = 2927

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func distributeCandies(n, limit int64) int64 {
	var ways int64
	picks := [4]int64{1, 3, 3, 1}
	for k := int64(0); k < 4; k++ {
		rest := n - k*(limit+1)
		if rest < 0 {
			break
		}
		free := (rest + 2) * (rest + 1) / 2
		if k%2 == 0 {
			ways += picks[k] * free
		} else {
			ways -= picks[k] * free
		}
	}
	return ways
}

func main() {
	const count, rounds = 200000, 50
	ns := make([]int64, count)
	limits := make([]int64, count)
	for c := 0; c < count; c++ {
		hi := nextRandom()
		ns[c] = 1 + (hi*32768+nextRandom())%100000000
		if c%2 == 0 {
			hi = nextRandom()
			limits[c] = 1 + (hi*32768+nextRandom())%100000000
		} else {
			limits[c] = max(ns[c]/3+nextRandom()%1000-500, 1)
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + distributeCandies(ns[c], limits[c])%1000000007 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases, %d rounds: checksum %d\n", count, rounds, check)
}
