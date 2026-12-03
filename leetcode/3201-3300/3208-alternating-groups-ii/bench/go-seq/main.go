// Mirror of groups.kara (the ★ arm) and its bench.
package main

import "fmt"

func numberOfAlternatingGroups(colors []int64, k int64) int64 {
	n := int64(len(colors))
	run, count := int64(1), int64(0)
	for i := int64(1); i < n+k-1; i++ {
		if colors[i%n] != colors[(i-1)%n] {
			run++
		} else {
			run = 1
		}
		if i >= k-1 && run >= k {
			count++
		}
	}
	return count
}

var seed int64 = 3208

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	ks := []int64{3, 5, 10, 50, 100, 500, 1000, 5000, 50000, 100000}
	var circles [][]int64
	for t := 0; t < 10; t++ {
		colors := []int64{nextRandom() % 2}
		for i := 1; i < 100000; i++ {
			last := colors[i-1]
			if nextRandom()%20 == 0 {
				colors = append(colors, last)
			} else {
				colors = append(colors, 1-last)
			}
		}
		circles = append(circles, colors)
	}
	var total, check int64
	for round := 0; round < 30; round++ {
		for t, colors := range circles {
			count := numberOfAlternatingGroups(colors, ks[t])
			total += count
			check = (check*31 + count) % 1000000007
		}
	}
	fmt.Printf("10 circles of 100000 tiles, 30 rounds: group sum %d, checksum %d\n", total, check)
}
