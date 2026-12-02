// LeetCode #3080 bench -- the ★ arm: the places sorted by (value,
// place), and a cursor through that order skipping places marked.
package main

import (
	"fmt"
	"sort"
)

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func unmarkedSumArray(nums []int64, queries [][2]int64) []int64 {
	n := len(nums)
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(a, b int) bool {
		i, j := order[a], order[b]
		if nums[i] != nums[j] {
			return nums[i] < nums[j]
		}
		return i < j
	})
	marked := make([]bool, n)
	var left int64
	for _, v := range nums {
		left += v
	}
	cursor := 0
	answer := make([]int64, 0, len(queries))
	for _, q := range queries {
		index, more := q[0], q[1]
		if !marked[index] {
			marked[index] = true
			left -= nums[index]
		}
		for more > 0 && cursor < n {
			i := order[cursor]
			cursor++
			if !marked[i] {
				marked[i] = true
				left -= nums[i]
				more--
			}
		}
		answer = append(answer, left)
	}
	return answer
}

func main() {
	count, size, rounds := 10, int64(100000), 2
	seed := int64(3080)
	numsAll := make([][]int64, count)
	queriesAll := make([][][2]int64, count)
	for c := 0; c < count; c++ {
		numsAll[c] = make([]int64, size)
		for i := range numsAll[c] {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			numsAll[c][i] = 1 + (hi*32768+lo)%100000
		}
		queriesAll[c] = make([][2]int64, size)
		for i := range queriesAll[c] {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			queriesAll[c][i] = [2]int64{(hi*32768 + lo) % size, nextRandom(&seed) % 3}
		}
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for c := 0; c < count; c++ {
			for _, a := range unmarkedSumArray(numsAll[c], queriesAll[c]) {
				check = (check*31 + a + int64(round)) % 1000000007
			}
		}
	}
	fmt.Printf("%d cases of %d values and queries, %d rounds: checksum %d\n", count, size, rounds, check)
}
