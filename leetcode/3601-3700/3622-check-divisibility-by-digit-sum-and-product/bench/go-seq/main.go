// LeetCode #3622 bench -- Go: the star
// arm (one pass over the digits,
// accumulating digit sum and product
// side by side, then n % (sum + product)
// == 0) on 5000000 random n in
// 1..=1000000 from the LCG (seed 3622,
// two draws per case combined as
// (hi * 32768 + lo) % 1000000 + 1, since
// one draw is below 32768). Each case
// draws n, checks it, and folds the
// answer (1 for true, 0 for false) into
// the checksum. Generation is inside the
// timed region.
package main

import "fmt"

func checkDivisibility(n int64) bool {
	if n <= 0 {
		return false
	}
	var sum int64
	product := int64(1)
	x := n
	for x > 0 {
		d := x % 10
		sum += d
		product *= d
		x /= 10
	}
	return n%(sum+product) == 0
}

func foldCheck(check int64, got bool) int64 {
	var v int64
	if got {
		v = 1
	}
	return (check*131 + v) % 1000000007
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomN(seed *int64) int64 {
	hi := nextRandom(seed)
	lo := nextRandom(seed)
	return (hi*32768+lo)%1000000 + 1
}

func main() {
	var seed int64 = 3622
	var check int64
	for c := 0; c < 5000000; c++ {
		n := randomN(&seed)
		check = foldCheck(check, checkDivisibility(n))
	}
	fmt.Printf("5000000 random cases: checksum %d\n", check)
}
