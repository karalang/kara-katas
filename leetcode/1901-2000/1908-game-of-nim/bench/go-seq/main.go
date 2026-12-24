// LeetCode #1908 bench -- Go: the star arm (xor over the piles) on
// 200 rounds of 100000 piles of 1 to 100000 stones from the LCG.
package main

import "fmt"

func gameOfNim(piles []int64) bool {
	var x int64
	for _, p := range piles {
		x ^= p
	}
	return x != 0
}

func main() {
	var seed int64 = 1908
	var check int64
	for round := 0; round < 200; round++ {
		piles := make([]int64, 100000)
		for i := range piles {
			seed = (seed*1103515245 + 12345) % 2147483648
			piles[i] = 1 + (seed/65536)%100000
		}
		var got int64
		if gameOfNim(piles) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 rounds of 100000 piles: checksum %d\n", check)
}
