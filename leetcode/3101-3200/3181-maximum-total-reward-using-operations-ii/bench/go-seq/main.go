// Mirror of reward.kara's bench (the ★ arm).
package main

import (
	"fmt"
	"math/bits"
	"sort"
)

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func maxTotalReward(given []int64) int64 {
	values := append([]int64(nil), given...)
	sort.Slice(values, func(i, j int) bool { return values[i] < values[j] })
	m := 0
	for _, v := range values {
		if m == 0 || v != values[m-1] {
			values[m] = v
			m++
		}
	}
	values = values[:m]
	largest := values[m-1]
	words := (2*largest + 63) / 64
	table := make([]uint64, words+1)
	table[0] = 1
	for _, v := range values {
		shift := uint(v % 64)
		for w := (v+63)/64 - 1; w >= 0; w-- {
			word := table[w]
			top := v - 64*w
			if top < 64 {
				word &= (uint64(1) << uint(top)) - 1
			}
			to := w + v/64
			table[to] |= word << shift
			if shift > 0 {
				table[to+1] |= word >> (64 - shift)
			}
		}
	}
	w := words
	for table[w] == 0 {
		w--
	}
	return 64*w + 63 - int64(bits.LeadingZeros64(table[w]))
}

func main() {
	seed := int64(3181)
	arrays := make([][]int64, 0, 2)
	for a := 0; a < 2; a++ {
		values := make([]int64, 50000)
		for i := range values {
			r := nextRandom(&seed) * 32768
			r += nextRandom(&seed)
			values[i] = 1 + r%50000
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
	fmt.Printf("2 arrays of 50000 values: reward sum %d, checksum %d\n", total, check)
}
