// LeetCode #2578: Split With Minimum Sum -- the ★ arm's sorted digits
// dealt out in turn, benched; mirrors split.kara.
package main

import (
	"fmt"
	"sort"
)

func splitNum(num int64) int64 {
	digits := make([]int64, 0)
	for rest := num; rest > 0; rest /= 10 {
		digits = append(digits, rest%10)
	}
	sort.Slice(digits, func(a, b int) bool { return digits[a] < digits[b] })
	var first, second int64
	for i, d := range digits {
		if i%2 == 0 {
			first = first*10 + d
		} else {
			second = second*10 + d
		}
	}
	return first + second
}

var seed int64 = 2578

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var check int64
	for k := 0; k < 2000000; k++ {
		hi := nextRandom()
		num := (hi*32768+nextRandom())%999999991 + 10
		check = (check*31 + splitNum(num)) % 1000000007
	}
	fmt.Printf("2000000 numbers to 10^9: checksum %d\n", check)
}
