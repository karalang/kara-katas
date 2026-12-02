// Mirror of damage.kara's bench (the ★ arm).
package main

import (
	"fmt"
	"sort"
)

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func maximumTotalDamage(power []int64) int64 {
	sorted := append([]int64(nil), power...)
	sort.Slice(sorted, func(i, j int) bool { return sorted[i] < sorted[j] })
	damage := []int64{}
	total := []int64{}
	for _, p := range sorted {
		if len(damage) > 0 && damage[len(damage)-1] == p {
			total[len(total)-1] += p
		} else {
			damage = append(damage, p)
			total = append(total, p)
		}
	}
	m := len(damage)
	best := make([]int64, m+1)
	j := 0
	for i := 0; i < m; i++ {
		for damage[j] < damage[i]-2 {
			j++
		}
		take := best[j] + total[i]
		if best[i] > take {
			best[i+1] = best[i]
		} else {
			best[i+1] = take
		}
	}
	return best[m]
}

func main() {
	seed := int64(3186)
	arrays := make([][]int64, 0, 12)
	for t := 0; t < 12; t++ {
		top := int64(100000)
		if t%2 == 0 {
			top = 1000000000
		}
		power := make([]int64, 100000)
		for i := range power {
			r := nextRandom(&seed) * 32768
			r += nextRandom(&seed)
			power[i] = 1 + r%top
		}
		arrays = append(arrays, power)
	}
	total := int64(0)
	check := int64(0)
	for round := 0; round < 8; round++ {
		for _, power := range arrays {
			damage := maximumTotalDamage(power)
			total += damage
			check = (check*31 + damage) % 1000000007
		}
	}
	fmt.Printf("12 arrays of 100000 spells, 8 rounds: damage sum %d, checksum %d\n", total, check)
}
