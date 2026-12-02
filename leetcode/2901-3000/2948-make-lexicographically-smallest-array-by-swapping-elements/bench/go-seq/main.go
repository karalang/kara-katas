// LeetCode #2948: Make Lexicographically Smallest Array by Swapping
// Elements -- Go mirror of swaps.kara (★): the numbers sorted with their
// places, cut into runs, each run's places sorted.
package main

import (
	"fmt"
	"slices"
)

type pair struct{ value, place int64 }

func lexicographicallySmallestArray(nums []int64, limit int64) []int64 {
	n := len(nums)
	order := make([]pair, n)
	for i := range nums {
		order[i] = pair{nums[i], int64(i)}
	}
	slices.SortFunc(order, func(a, b pair) int {
		if a.value != b.value {
			if a.value < b.value {
				return -1
			}
			return 1
		}
		if a.place < b.place {
			return -1
		} else if a.place > b.place {
			return 1
		}
		return 0
	})
	answer := make([]int64, n)
	start := 0
	for start < n {
		end := start + 1
		for end < n && order[end].value-order[end-1].value <= limit {
			end++
		}
		places := make([]int64, 0, end-start)
		for _, p := range order[start:end] {
			places = append(places, p.place)
		}
		slices.Sort(places)
		for t, p := range places {
			answer[p] = order[start+t].value
		}
		start = end
	}
	return answer
}

var seed int64 = 2948

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 20, 3
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 100000)
		for k := range cases[c] {
			a := nextRandom()
			cases[c][k] = 1 + (a*32768+nextRandom())%1000000000
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			for _, x := range lexicographicallySmallestArray(nums, 20000) {
				check = (check*31 + x + round) % 1000000007
			}
		}
	}
	fmt.Printf("%d arrays of 100000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
