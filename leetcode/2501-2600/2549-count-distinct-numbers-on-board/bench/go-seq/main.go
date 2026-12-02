// LeetCode #2549 bench, Go: the ★ arm (n - 1 numbers on the board,
// except a lone 1) over 1000000 values of n, 10 passes.
package main

import "fmt"

var seed int64 = 2549

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func distinctIntegers(n int64) int64 {
	if n == 1 {
		return 1
	}
	return n - 1
}

func main() {
	const n = 1000000
	numbers := make([]int64, n)
	for i := range numbers {
		numbers[i] = nextRandom()%100 + 1
	}
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % n
		for i := int64(0); i < n; i++ {
			a := distinctIntegers(numbers[(start+i)%n])
			check = (check*31 + a + 100 + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 1000000 values of n: checksum %d\n", check)
}
