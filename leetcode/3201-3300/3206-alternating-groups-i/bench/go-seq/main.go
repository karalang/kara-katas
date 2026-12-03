// Mirror of groups.kara (the ★ arm) and its bench.
package main

import "fmt"

func numberOfAlternatingGroups(colors []int64) int64 {
	n := len(colors)
	var count int64
	for i := 0; i < n; i++ {
		left := colors[(i+n-1)%n]
		right := colors[(i+1)%n]
		if colors[i] != left && colors[i] != right {
			count++
		}
	}
	return count
}

var seed int64 = 3206

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var circles [][]int64
	for t := 0; t < 10000; t++ {
		colors := make([]int64, 100)
		for i := range colors {
			colors[i] = nextRandom() % 2
		}
		circles = append(circles, colors)
	}
	var total, check int64
	for round := 0; round < 40; round++ {
		for _, colors := range circles {
			count := numberOfAlternatingGroups(colors)
			total += count
			check = (check*31 + count) % 1000000007
		}
	}
	fmt.Printf("10000 circles of 100 tiles, 40 rounds: group sum %d, checksum %d\n", total, check)
}
