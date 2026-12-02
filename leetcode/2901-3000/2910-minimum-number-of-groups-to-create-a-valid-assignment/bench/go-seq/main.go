// LeetCode #2910: Minimum Number of Groups to Create a Valid Assignment
// -- the bench's Go mirror (see ../groups.kara).
package main

import (
	"fmt"
	"math"
)

var seed int64 = 2910

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minGroupsForValidAssignment(balls []int64) int64 {
	count := map[int64]int64{}
	for _, b := range balls {
		count[b]++
	}
	var smallest int64 = math.MaxInt64
	for _, f := range count {
		smallest = min(smallest, f)
	}
next:
	for k := smallest; k >= 1; k-- {
		var groups int64
		for _, f := range count {
			g := (f + k) / (k + 1)
			if g*k > f {
				continue next
			}
			groups += g
		}
		return groups
	}
	return 0
}

func main() {
	const count, rounds, n = 100, 3, 100000
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		values := 1 + nextRandom()%1000
		balls := make([]int64, n)
		for i := range balls {
			r := nextRandom() % values
			balls[i] = (r*r/values)*7919%1000000000 + 1
		}
		cases = append(cases, balls)
	}
	var total, check int64
	for round := int64(0); round < rounds; round++ {
		for _, balls := range cases {
			groups := minGroupsForValidAssignment(balls)
			total += groups
			check = (check*31 + groups + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d, %d rounds: groups total %d, checksum %d\n", count, n, rounds, total, check)
}
