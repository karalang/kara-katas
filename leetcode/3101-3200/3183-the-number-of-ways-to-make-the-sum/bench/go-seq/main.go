// Mirror of ways.kara's bench (the ★ arm).
package main

import "fmt"

const mod = 1000000007

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func numberOfWays(n int64) int64 {
	ways := make([]int64, n+1)
	ways[0] = 1
	for _, coin := range []int64{1, 2, 6} {
		for sum := coin; sum <= n; sum++ {
			ways[sum] = (ways[sum] + ways[sum-coin]) % mod
		}
	}
	answer := ways[n]
	for fours := int64(1); fours <= 2; fours++ {
		if n >= 4*fours {
			answer = (answer + ways[n-4*fours]) % mod
		}
	}
	return answer
}

func main() {
	seed := int64(3183)
	sums := make([]int64, 240)
	for i := range sums {
		sums[i] = 90000 + nextRandom(&seed)%10001
	}
	total := int64(0)
	check := int64(0)
	for _, n := range sums {
		ways := numberOfWays(n)
		total = (total + ways) % mod
		check = (check*31 + ways) % mod
	}
	fmt.Printf("240 sums from 90000 to 100000: ways sum %d, checksum %d\n", total, check)
}
