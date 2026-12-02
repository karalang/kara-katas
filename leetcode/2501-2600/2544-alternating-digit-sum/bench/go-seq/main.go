// LeetCode #2544 bench, Go: the ★ arm (the digits from the right with
// alternating signs, negated when the count is even) over 1000000
// numbers, 10 passes.
package main

import "fmt"

var seed int64 = 2544

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

func alternateDigitSum(n int64) int64 {
	var total, count int64
	sign := int64(1)
	for n > 0 {
		total += sign * (n % 10)
		sign = -sign
		count++
		n /= 10
	}
	if count%2 == 1 {
		return total
	}
	return -total
}

func main() {
	const n = 1000000
	numbers := make([]int64, n)
	for i := range numbers {
		numbers[i] = wideRandom()%1000000000 + 1
	}
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % n
		for i := int64(0); i < n; i++ {
			a := alternateDigitSum(numbers[(start+i)%n])
			check = (check*31 + a + 100 + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 1000000 numbers: checksum %d\n", check)
}
