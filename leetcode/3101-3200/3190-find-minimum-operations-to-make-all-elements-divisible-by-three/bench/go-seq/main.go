// Mirror of operations.kara (the ★ arm) and its bench.
package main

import "fmt"

func minimumOperations(nums []int64) int64 {
	var count int64
	for _, v := range nums {
		if v%3 != 0 {
			count++
		}
	}
	return count
}

var seed int64 = 3190

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	arrays := make([][]int64, 2000)
	for a := range arrays {
		arrays[a] = make([]int64, 50)
		for i := range arrays[a] {
			arrays[a][i] = 1 + nextRandom()%50
		}
	}
	var total, check int64
	for round := 0; round < 1000; round++ {
		for _, nums := range arrays {
			operations := minimumOperations(nums)
			total += operations
			check = (check*31 + operations) % 1000000007
		}
	}
	fmt.Printf("2000 arrays of 50 values, 1000 rounds: operations sum %d, checksum %d\n", total, check)
}
