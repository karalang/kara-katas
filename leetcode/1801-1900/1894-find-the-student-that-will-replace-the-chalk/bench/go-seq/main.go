// LeetCode #1894 bench -- Go: the star arm (prefix sums, k modulo
// the round total, binary search) on 50 rounds of 100000 students
// needing 1 to 100 chalk from the LCG, k = 1000000000.
package main

import (
	"fmt"
	"sort"
)

func chalkReplacer(chalk []int64, k int64) int64 {
	prefix := make([]int64, len(chalk))
	var acc int64
	for i, c := range chalk {
		acc += c
		prefix[i] = acc
	}
	rem := k % acc
	return int64(sort.Search(len(prefix), func(i int) bool { return prefix[i] > rem }))
}

func main() {
	var seed int64 = 1894
	var check int64
	for round := 0; round < 50; round++ {
		chalk := make([]int64, 100000)
		for i := range chalk {
			seed = (seed*1103515245 + 12345) % 2147483648
			chalk[i] = 1 + (seed/65536)%100
		}
		got := chalkReplacer(chalk, 1000000000)
		check = (check*131 + got + 1) % 1000000007
	}
	fmt.Printf("50 rounds of 100000 students: checksum %d\n", check)
}
