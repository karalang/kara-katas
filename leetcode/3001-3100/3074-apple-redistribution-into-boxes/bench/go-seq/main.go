// LeetCode #3074 bench -- the ★ arm: the capacities sorted largest
// first and taken until they hold every apple.
package main

import (
	"fmt"
	"sort"
)

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func minimumBoxes(apple, capacity []int64) int64 {
	var left int64
	for _, a := range apple {
		left += a
	}
	boxes := append([]int64(nil), capacity...)
	sort.Slice(boxes, func(i, j int) bool { return boxes[i] > boxes[j] })
	var used int64
	for _, c := range boxes {
		if left <= 0 {
			break
		}
		left -= c
		used++
	}
	return used
}

func main() {
	count, size, rounds := 40, 100000, 8
	seed := int64(3074)
	apples := make([][]int64, count)
	caps := make([][]int64, count)
	for c := 0; c < count; c++ {
		apples[c] = make([]int64, size)
		for i := range apples[c] {
			apples[c][i] = 1 + nextRandom(&seed)%1000
		}
		caps[c] = make([]int64, size)
		for i := range caps[c] {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			caps[c][i] = 1 + (hi*32768+lo)%1000000
		}
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + minimumBoxes(apples[c], caps[c]) + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d packs and boxes, %d rounds: checksum %d\n", count, size, rounds, check)
}
