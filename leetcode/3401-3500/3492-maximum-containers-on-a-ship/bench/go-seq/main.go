// LeetCode #3492 bench -- Go: the star arm (the
// closed form min(n*n, maxWeight/w)) on 5,000,000
// random queries (n in 1..=1000, w in 1..=1000,
// maxWeight = 1 + 30517*r for a draw r in 0..32767,
// so up to 999950540) from the LCG (seed 3492).
// Generation is inside the timed region. The
// checksum folds in each answer.
package main

import "fmt"

func maxContainers(n, w, maxWeight int64) int64 {
	deck := n * n
	byWeight := maxWeight / w
	if deck < byWeight {
		return deck
	}
	return byWeight
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3492
	var check int64
	for c := 0; c < 5000000; c++ {
		n := 1 + nextRandom(&seed)%1000
		w := 1 + nextRandom(&seed)%1000
		maxWeight := 1 + nextRandom(&seed)*30517
		check = (check*131 + maxContainers(n, w, maxWeight)) % 1000000007
	}
	fmt.Printf("5000000 random cases: checksum %d\n", check)
}
