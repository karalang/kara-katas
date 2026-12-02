// LeetCode #1921: Eliminate Maximum Number of Monsters -- bench: the ★ arm
// over 20 games of 10^5 monsters built once, 200 calls
package main

import (
	"fmt"
	"slices"
)

func eliminateMaximum(dist, speed []int64) int64 {
	arrival := make([]int64, len(dist))
	for i := range dist {
		arrival[i] = (dist[i] + speed[i] - 1) / speed[i]
	}
	slices.Sort(arrival)
	for i, a := range arrival {
		if a <= int64(i) {
			return int64(i)
		}
	}
	return int64(len(arrival))
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func game(seed *int64, n int64) ([]int64, []int64) {
	speed := make([]int64, 0, n)
	dist := make([]int64, 0, n)
	for i := int64(0); i < n; i++ {
		s := 1 + nextRandom(seed)%10
		speed = append(speed, s)
		dist = append(dist, (i+1)*s+nextRandom(seed)%s)
	}
	for i := n - 1; i >= 1; i-- {
		j := nextRandom(seed) % (i + 1)
		speed[i], speed[j] = speed[j], speed[i]
		dist[i], dist[j] = dist[j], dist[i]
	}
	early := nextRandom(seed) % n
	dist[early] = 1 + nextRandom(seed)%dist[early]
	return dist, speed
}

func main() {
	seed := int64(1921)
	dists := make([][]int64, 0, 20)
	speeds := make([][]int64, 0, 20)
	for k := 0; k < 20; k++ {
		d, s := game(&seed, 100000)
		dists = append(dists, d)
		speeds = append(speeds, s)
	}
	check := int64(0)
	for i := int64(0); i < 200; i++ {
		k := (check + i) % 20
		check = (check*31 + eliminateMaximum(dists[k], speeds[k])) % 1000000007
	}
	fmt.Printf("200 calls: checksum %d\n", check)
}
