// LeetCode #1473: Paint House III -- bench, Go mirror of min_cost.kara
package main

import "fmt"

func minCost(houses []int32, cost [][]int32, m, n, target int) int32 {
	const never = int32(1000000000)
	fill := func() [][]int32 {
		t := make([][]int32, target+1)
		for k := range t {
			t[k] = make([]int32, n+1)
			for c := range t[k] {
				t[k][c] = never
			}
		}
		return t
	}
	best := fill()
	for c := 1; c <= n; c++ {
		if houses[0] == 0 {
			best[1][c] = cost[0][c-1]
		} else if int(houses[0]) == c {
			best[1][c] = 0
		}
	}
	for i := 1; i < m; i++ {
		next := fill()
		for k := 1; k <= target; k++ {
			for c := 1; c <= n; c++ {
				if houses[i] != 0 && int(houses[i]) != c {
					continue
				}
				least := best[k][c]
				for p := 1; p <= n; p++ {
					if p != c {
						least = min(least, best[k-1][p])
					}
				}
				if least < never {
					paint := int32(0)
					if houses[i] == 0 {
						paint = cost[i][c-1]
					}
					next[k][c] = least + paint
				}
			}
		}
		best = next
	}
	answer := never
	for c := 1; c <= n; c++ {
		answer = min(answer, best[target][c])
	}
	if answer == never {
		return -1
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1473)
	houses := make([]int32, 100)
	cost := make([][]int32, 100)
	for i := range houses {
		if nextRandom(&seed)%10 == 0 {
			houses[i] = int32(1 + nextRandom(&seed)%20)
		}
		cost[i] = make([]int32, 20)
		for c := range cost[i] {
			cost[i][c] = int32(1 + nextRandom(&seed)%10000)
		}
	}
	check := int64(0)
	for pass := int64(0); pass < 400; pass++ {
		cost[check%100][(check/100)%20] = int32(1 + (check/7)%10000)
		target := int(10 + (check+pass)%30)
		got := minCost(houses, cost, 100, 20, target)
		check = (check*31 + int64(got) + 2) % 1000000007
	}
	fmt.Printf("400 passes over 100 houses and 20 colors: checksum %d\n", check)
}
