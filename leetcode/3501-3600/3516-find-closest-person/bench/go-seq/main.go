// LeetCode #3516 bench -- Go: the star arm
// (compare |x - z| with |y - z|; the
// smaller wins, equality ties) on
// 2000000 random triples, each coordinate
// in 1..=100, from the LCG (seed 3516).
// The arm itself is O(1), so the workload
// is millions of triples and generation
// (three LCG draws per triple) is inside
// the timed region for every
// implementation. The checksum folds in
// each answer.
package main

import "fmt"

func findClosestPerson(x, y, z int64) int64 {
	d1 := x - z
	if d1 < 0 {
		d1 = -d1
	}
	d2 := y - z
	if d2 < 0 {
		d2 = -d2
	}
	if d1 < d2 {
		return 1
	}
	if d2 < d1 {
		return 2
	}
	return 0
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3516
	var check int64
	for c := 0; c < 2000000; c++ {
		x := 1 + nextRandom(&seed)%100
		y := 1 + nextRandom(&seed)%100
		z := 1 + nextRandom(&seed)%100
		got := findClosestPerson(x, y, z)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("2000000 random cases: checksum %d\n", check)
}
