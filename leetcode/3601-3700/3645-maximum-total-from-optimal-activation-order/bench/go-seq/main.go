// Bench for LeetCode #3645: the star arm on
// 20 queries, each at the constraint ceiling
// of n = 100000, generated in the loop from
// the LCG seeded 3645 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- continuing across queries.
// Each element draws a value uniform in
// 1..100000 and then a limit uniform in
// 1..100, inside the constraint range, so
// each of the 100 limit groups holds about
// 1000 values and sorting every bucket
// descending to take its top L does real
// work on every query. Generation is inside
// the timed region for every implementation.
// The sink folds every answer as check =
// (check * 131 + ans) % 1000000007 and prints
// "20 cases: checksum N".
//

package main

import (
	"fmt"
	"sort"
)

func maxTotal(value []int64, limit []int64) int64 {
	var maxLimit int64
	for i := range value {
		if limit[i] > maxLimit {
			maxLimit = limit[i]
		}
	}
	buckets := make([][]int64, maxLimit+1)
	for i := range value {
		if limit[i] >= 1 {
			buckets[limit[i]] = append(
				buckets[limit[i]], value[i])
		}
	}
	var ans int64
	for l := int64(1); l <= maxLimit; l++ {
		bucket := buckets[l]
		sort.Slice(bucket, func(a, b int) bool {
			return bucket[a] > bucket[b]
		})
		take := l
		if take > int64(len(bucket)) {
			take = int64(len(bucket))
		}
		for i := int64(0); i < take; i++ {
			ans += bucket[i]
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3645
	var check int64
	for q := 0; q < 20; q++ {
		value := make([]int64, 0, 100000)
		limit := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			value = append(value,
				1+nextRandom(&state)%100000)
			limit = append(limit,
				1+nextRandom(&state)%100)
		}
		got := maxTotal(value, limit)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
