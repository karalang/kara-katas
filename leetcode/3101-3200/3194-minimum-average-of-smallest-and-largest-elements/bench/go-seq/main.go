// Mirror of average.kara (the ★ arm) and its bench.
package main

import (
	"fmt"
	"math"
	"slices"
	"strconv"
)

func minimumAverage(nums []int64) float64 {
	sorted := slices.Clone(nums)
	slices.Sort(sorted)
	n := len(sorted)
	least := math.Inf(1)
	for i := 0; i < n/2; i++ {
		average := float64(sorted[i]+sorted[n-1-i]) / 2.0
		least = math.Min(least, average)
	}
	return least
}

var seed int64 = 3194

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
	total := 0.0
	var check int64
	for round := 0; round < 500; round++ {
		for _, nums := range arrays {
			average := minimumAverage(nums)
			total += average
			check = (check*31 + int64(2.0*average)) % 1000000007
		}
	}
	fmt.Printf("2000 arrays of 50 values, 500 rounds: average sum %s, checksum %d\n", strconv.FormatFloat(total, 'f', 1, 64), check)
}
