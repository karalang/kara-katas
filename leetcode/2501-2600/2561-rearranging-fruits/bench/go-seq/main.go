// LeetCode #2561 bench, Go: the ★ arm (a map of each cost's balance, then
// the cheapest half of the moving fruits paid for) over 50 pairs of
// baskets of 20000 fruits, 3 passes.
package main

import (
	"fmt"
	"slices"
)

var seed int64 = 2561

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

func minCost(basket1, basket2 []int64) int64 {
	balance := make(map[int64]int64)
	cheapest := basket1[0]
	for _, x := range basket1 {
		balance[x]++
		cheapest = min(cheapest, x)
	}
	for _, x := range basket2 {
		balance[x]--
		cheapest = min(cheapest, x)
	}
	var moving []int64
	for cost, surplus := range balance {
		if surplus%2 != 0 {
			return -1
		}
		if surplus < 0 {
			surplus = -surplus
		}
		for k := int64(0); k < surplus/2; k++ {
			moving = append(moving, cost)
		}
	}
	slices.Sort(moving)
	var total int64
	for _, x := range moving[:len(moving)/2] {
		total += min(x, 2*cheapest)
	}
	return total
}

func main() {
	pool := make([]int64, 2000)
	for i := range pool {
		pool[i] = wideRandom()%1000000000 + 1
	}
	type pair struct{ b1, b2 []int64 }
	pairs := make([]pair, 50)
	for p := range pairs {
		all := make([]int64, 0, 40000)
		for k := 0; k < 20000; k++ {
			cost := pool[nextRandom()%2000]
			all = append(all, cost, cost)
		}
		for i := int64(39999); i > 0; i-- {
			j := wideRandom() % (i + 1)
			all[i], all[j] = all[j], all[i]
		}
		pairs[p] = pair{all[:20000:20000], all[20000:]}
	}
	n := int64(len(pairs))
	var check int64
	for pass := int64(0); pass < 3; pass++ {
		for p := range pairs {
			for k := 0; k < 500; k++ {
				i := nextRandom() % 20000
				j := nextRandom() % 20000
				pairs[p].b1[i], pairs[p].b2[j] = pairs[p].b2[j], pairs[p].b1[i]
			}
		}
		start := check % n
		for i := int64(0); i < n; i++ {
			pr := pairs[(start+i)%n]
			a := minCost(pr.b1, pr.b2)
			check = (check*31 + a + pass) % 1000000007
		}
	}
	fmt.Printf("3 passes over 50 pairs of 20000 fruits: checksum %d\n", check)
}
