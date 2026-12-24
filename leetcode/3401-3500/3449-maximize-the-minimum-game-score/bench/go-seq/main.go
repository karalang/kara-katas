// LeetCode #3449 bench -- Go: the star arm
// (binary search on the answer, greedy left-to-
// right feasibility sweep) on 6 random cases from
// the LCG: 40000..50000 games, points
// 500000..1000000, m = 10^9. The checksum folds
// in each case's answer. Generation is inside
// the timed region.

package main

import "fmt"

func feasible(points []int64, m int64, x int64) bool {
	if x <= 0 {
		return true
	}
	n := int64(len(points))
	var moves int64
	var pre int64
	for i := int64(0); i < n; i++ {
		need := (x + points[i] - 1) / points[i]
		k := need - pre
		if i+1 < n && k < 1 {
			k = 1
		}
		if k > 0 {
			moves += 2*k - 1
			if moves > m {
				return false
			}
			pre = k - 1
		} else {
			pre = 0
		}
	}
	return moves <= m
}

func maximizeTheMinimumGameScore(points []int64, m int64) int64 {
	var biggest int64
	for _, p := range points {
		if p > biggest {
			biggest = p
		}
	}
	var lo int64
	hi := m * biggest
	for lo < hi {
		mid := lo + (hi-lo+1)/2
		if feasible(points, m, mid) {
			lo = mid
		} else {
			hi = mid - 1
		}
	}
	return lo
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3449
	var check int64
	for c := 0; c < 6; c++ {
		n := 40000 + nextRandom(&seed)%10001
		points := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			points = append(points, 500000+nextRandom(&seed)%500001)
		}
		check = (check*131 + maximizeTheMinimumGameScore(points, 1000000000)) % 1000000007
	}
	fmt.Printf("6 queries: checksum %d\n", check)
}
