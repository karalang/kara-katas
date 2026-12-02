// LeetCode #2582: Pass the Pillow -- the ★ arm in Go, benched: the same
// closed form and the same workload as pillow.kara.
package main

import "fmt"

func passThePillow(n, time int64) int64 {
	crossings := time / (n - 1)
	rest := time % (n - 1)
	if crossings%2 == 0 {
		return 1 + rest
	}
	return n - rest
}

var seed int64 = 2582

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var check int64
	for i := 0; i < 20000000; i++ {
		n := nextRandom()%999 + 2
		time := nextRandom()%1000 + 1
		check = (check*31 + passThePillow(n, time)) % 1000000007
	}
	fmt.Printf("20000000 pairs of n and time to 1000: checksum %d\n", check)
}
