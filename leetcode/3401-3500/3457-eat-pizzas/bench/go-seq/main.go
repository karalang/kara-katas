// LeetCode #3457 bench -- Go: the star arm (sort once,
// odd days gain the heaviest (d + 1) / 2 pizzas, even days
// gain every second pizza below the spent one) on 100
// random arrays from the LCG: 200000 pizzas each (the
// constraint maximum), weights in 1..100000. The checksum
// folds in each answer.
package main

import (
	"fmt"
	"slices"
)

func maxWeight(pizzas []int64) int64 {
	p := slices.Clone(pizzas)
	slices.Sort(p)
	n := int64(len(p))
	days := n / 4
	odd := (days + 1) / 2
	even := days / 2
	var total int64
	for i := int64(0); i < odd; i++ {
		total += p[n-1-i]
	}
	for i := int64(0); i < even; i++ {
		total += p[n-odd-2-2*i]
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3457
	var check int64
	for c := 0; c < 100; c++ {
		pizzas := make([]int64, 0, 200000)
		for i := 0; i < 200000; i++ {
			pizzas = append(pizzas, 1+nextRandom(&seed)%100000)
		}
		check = (check*131 + maxWeight(pizzas)) % 1000000007
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
