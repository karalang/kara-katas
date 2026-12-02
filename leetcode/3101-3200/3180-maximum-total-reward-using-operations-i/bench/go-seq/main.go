// Mirror of reward.kara's bench (the ★ arm).
package main

import (
	"fmt"
	"sort"
)

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func maxTotalReward(given []int64) int64 {
	values := append([]int64(nil), given...)
	sort.Slice(values, func(i, j int) bool { return values[i] < values[j] })
	largest := values[len(values)-1]
	reachable := make([]bool, 2*largest)
	reachable[0] = true
	for _, v := range values {
		for total := v - 1; total >= 0; total-- {
			if reachable[total] {
				reachable[total+v] = true
			}
		}
	}
	for t := 2*largest - 1; t >= 0; t-- {
		if reachable[t] {
			return t
		}
	}
	return 0
}

func main() {
	seed := int64(3180)
	arrays := make([][]int64, 0, 64)
	for a := 0; a < 64; a++ {
		values := make([]int64, 2000)
		for i := range values {
			values[i] = 1 + nextRandom(&seed)%2000
		}
		arrays = append(arrays, values)
	}
	total := int64(0)
	check := int64(0)
	for _, values := range arrays {
		reward := maxTotalReward(values)
		total += reward
		check = (check*31 + reward) % 1000000007
	}
	fmt.Printf("64 arrays of 2000 values: reward sum %d, checksum %d\n", total, check)
}
