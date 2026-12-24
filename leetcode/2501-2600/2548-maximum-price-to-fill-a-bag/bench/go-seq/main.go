// LeetCode #2548 bench -- Go: the star arm (exact
// cross-multiplication sort by unit price, greedy fill)
// on 20 random cases from the LCG: 1..32768 items each,
// price and weight 1..10000, capacity half the total
// weight so about half the items are taken and the sort
// is the work.
package main

import (
	"fmt"
	"math"
	"sort"
)

func maxPrice(items [][2]int64, capacity int64) float64 {
	if capacity < 0 {
		return -1.0
	}
	if capacity == 0 {
		return 0.0
	}
	sorted := make([][2]int64, len(items))
	copy(sorted, items)
	sort.Slice(sorted, func(i, j int) bool {
		a := sorted[i]
		b := sorted[j]
		left := b[0] * a[1]
		right := a[0] * b[1]
		if left != right {
			return left < right
		}
		if a[0] != b[0] {
			return b[0] < a[0]
		}
		return a[1] < b[1]
	})
	remaining := capacity
	ans := 0.0
	for _, item := range sorted {
		if remaining == 0 {
			break
		}
		take := item[1]
		if remaining < take {
			take = remaining
		}
		ans += float64(take) * float64(item[0]) / float64(item[1])
		remaining -= take
	}
	if remaining > 0 {
		return -1.0
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func scaled(ans float64) int64 {
	if ans < 0.0 {
		return -1
	}
	return int64(math.Floor(ans*100000.0 + 0.5))
}

func main() {
	var seed int64 = 2548
	var check int64
	for c := 0; c < 20; c++ {
		n := 1 + nextRandom(&seed)%32768
		var items [][2]int64
		var totalWeight int64
		for i := int64(0); i < n; i++ {
			price := 1 + nextRandom(&seed)%10000
			weight := 1 + nextRandom(&seed)%10000
			totalWeight += weight
			items = append(items, [2]int64{price, weight})
		}
		got := scaled(maxPrice(items, totalWeight/2))
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
