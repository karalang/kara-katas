// LeetCode #3387 bench -- mirrors amount.kara: each day's pairs a graph
// both ways, a breadth-first walk from the starting currency finding how
// much of each currency one unit buys, in a map; the answer the most any
// currency carries over, first[c] / second[c], and 1 with no conversion
// at all.
package main

import (
	"fmt"
	"math"
)

type edge struct {
	to   string
	rate float64
}

func reach(start string, pairs [][]string, rates []float64) map[string]float64 {
	near := map[string][]edge{}
	for i, pair := range pairs {
		near[pair[0]] = append(near[pair[0]], edge{pair[1], rates[i]})
		near[pair[1]] = append(near[pair[1]], edge{pair[0], 1.0 / rates[i]})
	}
	amount := map[string]float64{start: 1.0}
	queue := []string{start}
	for len(queue) > 0 {
		at := queue[0]
		queue = queue[1:]
		here := amount[at]
		for _, e := range near[at] {
			if _, ok := amount[e.to]; !ok {
				amount[e.to] = here * e.rate
				queue = append(queue, e.to)
			}
		}
	}
	return amount
}

func maxAmount(initialCurrency string, pairs1 [][]string, rates1 []float64, pairs2 [][]string, rates2 []float64) float64 {
	first := reach(initialCurrency, pairs1, rates1)
	second := reach(initialCurrency, pairs2, rates2)
	best := 1.0
	for currency, bought := range first {
		if back, ok := second[currency]; ok {
			best = math.Max(best, bought/back)
		}
	}
	return best
}

// ---- the bench --------------------------------------------------------

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func forest(seed *int64, n int) ([][]string, []float64) {
	names := []string{"EUR", "USD", "JPY", "GBP", "CHF", "NGN", "INR", "CAD", "AUD", "SEK", "NOK", "MXN"}
	for i := 11; i > 0; i-- {
		j := nextRandom(seed) % int64(i+1)
		names[i], names[j] = names[j], names[i]
	}
	pairs := [][]string{}
	rates := []float64{}
	for k := 0; k < n; k++ {
		child := names[k+1]
		parent := names[nextRandom(seed)%int64(k+1)]
		if nextRandom(seed)%2 == 0 {
			pairs = append(pairs, []string{parent, child})
		} else {
			pairs = append(pairs, []string{child, parent})
		}
		rates = append(rates, 1.0+float64(nextRandom(seed)%5)*0.25)
	}
	return pairs, rates
}

type days struct {
	pairs1 [][]string
	rates1 []float64
	pairs2 [][]string
	rates2 []float64
}

func main() {
	// 100 pairs of days of 10 pairs each, the constraints' most, over 12
	// currencies, rates from 1.0 to 2.0 in steps of 0.25, drawn once; then
	// 450000 rounds, the r-th setting one first-day rate anew and asking
	// again
	seed := int64(3387)
	all := []days{}
	for k := 0; k < 100; k++ {
		pairs1, rates1 := forest(&seed, 10)
		pairs2, rates2 := forest(&seed, 10)
		all = append(all, days{pairs1, rates1, pairs2, rates2})
	}
	var total, check int64
	for r := 0; r < 450000; r++ {
		d := &all[r%100]
		d.rates1[r*7%10] = 1.0 + float64(nextRandom(&seed)%5)*0.25
		got := int64(math.Floor(maxAmount("EUR", d.pairs1, d.rates1, d.pairs2, d.rates2)*1000.0 + 0.5))
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("450000 rounds over 100 pairs of days: sum %d, checksum %d\n", total, check)
}
