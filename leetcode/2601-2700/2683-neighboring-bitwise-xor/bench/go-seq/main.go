// LeetCode #2683: Neighboring Bitwise XOR -- benchmark. The ★ arm's test:
// the derived values XORed together, an original existing when that is
// 0. The same workload as xor.kara.
package main

import "fmt"

func doesValidArrayExist(derived []int64) bool {
	var x int64
	for _, d := range derived {
		x ^= d
	}
	return x == 0
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func main() {
	var n int64 = 1000000
	var seed int64 = 2683
	derived := make([]int64, n)
	for i := range derived {
		derived[i] = nextRandom(&seed) % 2
	}
	var check int64
	for pass := int64(0); pass < 500; pass++ {
		flips := nextRandom(&seed)%1000 + 1
		for j := int64(0); j < flips; j++ {
			i := place(&seed, n)
			derived[i] = 1 - derived[i]
		}
		var a int64 = 1
		if doesValidArrayExist(derived) {
			a = 2
		}
		check = (check*1009 + a + pass) % 1000000007
	}
	fmt.Printf("500 passes over 1000000 values: checksum %d\n", check)
}
