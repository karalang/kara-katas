// LeetCode #3317 -- the bench, in Go, the same as ways.kara: used[j]
// counts the ways to send the performers so far to exactly j stages,
// picked in order; the next one joins one of the j or opens one of the
// x - j left, and the answer sums used[j] y^j.
package main

import "fmt"

const mod = 1000000007

func numberOfWays(n, x, y int64) int64 {
	used := make([]int64, x+1)
	used[0] = 1
	for i := int64(0); i < n; i++ {
		for j := x; j >= 1; j-- {
			used[j] = (used[j]*j + used[j-1]*(x-j+1)) % mod
		}
		used[0] = 0
	}
	total, power := int64(0), int64(1)
	for j := int64(1); j <= x; j++ {
		power = power * y % mod
		total = (total + used[j]*power) % mod
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 80 events with n and x from 501 to 1000 and y from 1 to 1000, near
	// the constraints' most, all drawn before any is answered
	seed := int64(3317)
	events := [][3]int64{}
	for k := 0; k < 80; k++ {
		n := 501 + nextRandom(&seed)%500
		x := 501 + nextRandom(&seed)%500
		y := 1 + nextRandom(&seed)%1000
		events = append(events, [3]int64{n, x, y})
	}
	check := int64(0)
	for _, e := range events {
		check = (check*31 + numberOfWays(e[0], e[1], e[2])) % 1000000007
	}
	fmt.Printf("%d events: checksum %d\n", len(events), check)
}
