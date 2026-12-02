// LeetCode #3015: Count the Number of Houses at a Certain Distance I --
// the bench twin of houses.kara: every pair i < j, the shortest way
// along the street or across the extra street either way, counted twice.
package main

import "fmt"

func iabs(v int64) int64 {
	if v < 0 {
		return -v
	}
	return v
}

func countOfPairs(n, x, y int64) []int64 {
	result := make([]int64, n)
	for i := int64(1); i <= n; i++ {
		for j := i + 1; j <= n; j++ {
			along := j - i
			across := iabs(x-i) + 1 + iabs(y-j)
			back := iabs(y-i) + 1 + iabs(x-j)
			d := min(along, across, back)
			result[d-1] += 2
		}
	}
	return result
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 2000, int64(100), int64(5)
	seed := int64(3015)
	xs := make([]int64, count)
	ys := make([]int64, count)
	for c := 0; c < count; c++ {
		xs[c] = 1 + nextRandom(&seed)%n
		ys[c] = 1 + nextRandom(&seed)%n
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			for _, v := range countOfPairs(n, xs[c], ys[c]) {
				check = (check*31 + v + round) % 1000000007
			}
		}
	}
	fmt.Printf("%d streets of %d houses, %d rounds: checksum %d\n", count, n, rounds, check)
}
