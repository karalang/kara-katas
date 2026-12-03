// LeetCode #2698: Find the Punishment Number of an Integer -- benchmark.
// The ★ arm's split of the square by powers of ten. The same workload as
// punish.kara, punish.rs, punish.c and punish.py.
package main

import "fmt"

func splits(x, target int64) bool {
	if target < 0 {
		return false
	}
	if x == target {
		return true
	}
	for p := int64(10); p <= x; p *= 10 {
		if splits(x/p, target-x%p) {
			return true
		}
	}
	return false
}

func punishmentNumber(n int64) int64 {
	var total int64
	for i := int64(1); i <= n; i++ {
		if splits(i*i, i) {
			total += i * i
		}
	}
	return total
}

var seed int64 = 2698

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var check int64
	for pass := int64(0); pass < 500; pass++ {
		n := nextRandom()%10000 + 1
		check = (check*1009 + punishmentNumber(n) + pass) % 1000000007
	}
	fmt.Printf("500 passes of n up to 10000: checksum %d\n", check)
}
