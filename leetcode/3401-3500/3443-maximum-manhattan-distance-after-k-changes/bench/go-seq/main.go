// LeetCode #3443 bench -- Go: the star arm
// (prefix counts, dist + 2 * min(k, minorities)
// per prefix) on 500 random walks from the LCG:
// 8000..12000 steps over N/S/E/W and k in 0..n.
// The checksum folds in each case's answer.
// Generation is inside the timed region.
package main

import "fmt"

func maximumManhattanDistanceAfterKChanges(s string, k int64) int64 {
	var north, south, east, west int64
	var best int64
	for i := 0; i < len(s); i++ {
		switch s[i] {
		case 'N':
			north++
		case 'S':
			south++
		case 'E':
			east++
		default:
			west++
		}
		dy := north - south
		if dy < 0 {
			dy = -dy
		}
		dx := east - west
		if dx < 0 {
			dx = -dx
		}
		dist := dy + dx
		minorities := north
		if south < minorities {
			minorities = south
		}
		eastWest := east
		if west < eastWest {
			eastWest = west
		}
		minorities += eastWest
		used := k
		if minorities < used {
			used = minorities
		}
		candidate := dist + 2*used
		if candidate > best {
			best = candidate
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	dirs := []byte{'N', 'S', 'E', 'W'}
	var seed int64 = 3443
	var check int64
	for c := 0; c < 500; c++ {
		n := 8000 + nextRandom(&seed)%4001
		k := nextRandom(&seed) % (n + 1)
		out := make([]byte, 0, n)
		for i := int64(0); i < n; i++ {
			out = append(out, dirs[nextRandom(&seed)%4])
		}
		s := string(out)
		check = (check*131 + maximumManhattanDistanceAfterKChanges(s, k)) % 1000000007
	}
	fmt.Printf("500 queries: checksum %d\n", check)
}
