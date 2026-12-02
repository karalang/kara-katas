// LeetCode #3139 -- the ★ arm in Go: every final value t from the maximum
// to twice it is priced, pairs as many as the widest share allows, when
// pairs pay off at all.
package main

import (
	"fmt"
	"math"
)

func costAt(t, n, low, deficit, cost1, cost2 int64) int64 {
	total := deficit + n*t
	widest := t - low
	if 2*widest > total {
		pairs := total - widest
		return pairs*cost2 + (widest-pairs)*cost1
	}
	return total/2*cost2 + total%2*cost1
}

func minCostToEqualizeArray(nums []int64, cost1, cost2 int64) int64 {
	const m = 1000000007
	n := int64(len(nums))
	high, low, sum := nums[0], nums[0], int64(0)
	for _, x := range nums {
		if x > high {
			high = x
		}
		if x < low {
			low = x
		}
		sum += x
	}
	deficit := -sum
	if n <= 2 || 2*cost1 <= cost2 {
		return (deficit + n*high) % m * cost1 % m
	}
	best := int64(math.MaxInt64)
	for t := high; t <= 2*high; t++ {
		if c := costAt(t, n, low, deficit, cost1, cost2); c < best {
			best = c
		}
	}
	return best % m
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func draw(top int64, seed *int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return 1 + (a*32768+b)%top
}

func main() {
	spreads := []int64{10, 100, 1000, 10000, 100000, 1000000}
	seed := int64(3139)
	type tc struct {
		nums         []int64
		cost1, cost2 int64
	}
	cases := make([]tc, 0, len(spreads))
	for _, spread := range spreads {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = 1000000 - draw(spread, &seed) + 1
		}
		cost1 := draw(1000000, &seed)
		cost2 := cost1 + draw(cost1, &seed) - 1
		cases = append(cases, tc{nums, cost1, cost2})
	}
	check := int64(0)
	for r := 0; r < 3; r++ {
		for _, c := range cases {
			check = (check*31 + minCostToEqualizeArray(c.nums, c.cost1, c.cost2)) % 1000000007
		}
	}
	fmt.Printf("6 arrays of 100000 values, 3 rounds: checksum %d\n", check)
}
