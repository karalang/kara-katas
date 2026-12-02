// LeetCode #2931: Maximum Spending After Buying Items -- the bench's Go
// mirror (see ../spending.kara).
package main

import (
	"fmt"
	"slices"
)

var seed int64 = 2931

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func maxSpending(values [][]int64) int64 {
	var all []int64
	for _, row := range values {
		all = append(all, row...)
	}
	slices.Sort(all)
	var total int64
	for d, v := range all {
		total += v * int64(d+1)
	}
	return total
}

func main() {
	const count, rounds = 40, 10
	grids := make([][][]int64, count)
	for c := range grids {
		values := make([][]int64, 10)
		for r := range values {
			row := make([]int64, 10000)
			for i := range row {
				hi := nextRandom()
				row[i] = 1 + (hi*32768+nextRandom())%1000000
			}
			slices.Sort(row)
			slices.Reverse(row)
			values[r] = row
		}
		grids[c] = values
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, values := range grids {
			check = (check*31 + maxSpending(values)%1000000007 + round) % 1000000007
		}
	}
	fmt.Printf("%d grids of 10 x 10000, %d rounds: checksum %d\n", count, rounds, check)
}
