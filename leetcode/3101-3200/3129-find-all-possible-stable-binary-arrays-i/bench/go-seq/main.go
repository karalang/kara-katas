// LeetCode #3129 bench -- the ★ arm: ends[i][j][b] counts the stable
// arrays of i zeros and j ones ending in bit b; a bit put after any
// array is stable unless it makes a run of limit + 1, and those arrays
// are taken away.
package main

import "fmt"

func numberOfStableArrays(zero, one, limit int) int64 {
	const m = int64(1000000007)
	ends := make([][][2]int64, zero+1)
	for i := range ends {
		ends[i] = make([][2]int64, one+1)
	}
	for i := 1; i <= min(zero, limit); i++ {
		ends[i][0][0] = 1
	}
	for j := 1; j <= min(one, limit); j++ {
		ends[0][j][1] = 1
	}
	for i := 1; i <= zero; i++ {
		for j := 1; j <= one; j++ {
			zeroEnd := ends[i-1][j][0] + ends[i-1][j][1]
			if i > limit {
				zeroEnd -= ends[i-limit-1][j][1]
			}
			oneEnd := ends[i][j-1][0] + ends[i][j-1][1]
			if j > limit {
				oneEnd -= ends[i][j-limit-1][0]
			}
			ends[i][j][0] = ((zeroEnd % m) + m) % m
			ends[i][j][1] = ((oneEnd % m) + m) % m
		}
	}
	return (ends[zero][one][0] + ends[zero][one][1]) % m
}

func main() {
	check := int64(0)
	for limit := 1; limit <= 200; limit++ {
		check = (check*31 + numberOfStableArrays(200, 200, limit)) % 1000000007
	}
	fmt.Printf("200 zeros and 200 ones at limits 1 to 200: checksum %d\n", check)
}
