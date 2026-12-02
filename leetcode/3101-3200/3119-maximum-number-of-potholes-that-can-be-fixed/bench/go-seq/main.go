// LeetCode #3119 -- the ★ arm in Go: the runs of potholes counted by
// length, then taken longest first while the money lasts.
package main

import "fmt"

func maxPotholes(road []byte, budget int64) int64 {
	n := len(road)
	runs := make([]int64, n+1)
	length := 0
	for _, c := range road {
		if c == 'x' {
			length++
		} else if length > 0 {
			runs[length]++
			length = 0
		}
	}
	if length > 0 {
		runs[length]++
	}
	left, fixed := budget, int64(0)
	for k := n; k >= 1; k-- {
		count := runs[k]
		for count > 0 && left > 1 {
			take := int64(k)
			if left-1 < take {
				take = left - 1
			}
			fixed += take
			left -= take + 1
			count--
		}
	}
	return fixed
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	count, n := int64(10), int64(1000000)
	seed := int64(3119)
	roads := make([][]byte, count)
	for r := int64(0); r < count; r++ {
		holes := 1 + r%9
		road := make([]byte, n)
		for i := range road {
			if nextRandom(&seed)%10 < holes {
				road[i] = 'x'
			} else {
				road[i] = '.'
			}
		}
		roads[r] = road
	}
	check := int64(0)
	for _, road := range roads {
		for _, budget := range []int64{1000, 100000, 700000} {
			check = (check*31 + maxPotholes(road, budget)) % 1000000007
		}
	}
	fmt.Printf("%d roads of %d places at three budgets: checksum %d\n", count, n, check)
}
