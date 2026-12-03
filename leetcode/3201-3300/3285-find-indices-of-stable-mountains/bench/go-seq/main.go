// LeetCode #3285 -- the bench, in Go, the same as mountains.kara: keep
// each i from 1 on whose left neighbour is higher than the threshold.
package main

import "fmt"

func stableMountains(height []int64, threshold int64) []int64 {
	stable := []int64{}
	for i := 1; i < len(height); i++ {
		if height[i-1] > threshold {
			stable = append(stable, int64(i))
		}
	}
	return stable
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 12000 ranges of 100 mountains from 1 to 100, the constraints'
	// most, all drawn before any is answered; each asked with every
	// threshold from 1 to 100
	seed := int64(3285)
	ranges := make([][]int64, 12000)
	for r := range ranges {
		ranges[r] = make([]int64, 100)
		for i := range ranges[r] {
			ranges[r][i] = 1 + nextRandom(&seed)%100
		}
	}
	var count, check int64
	for _, height := range ranges {
		for threshold := int64(1); threshold <= 100; threshold++ {
			stable := stableMountains(height, threshold)
			count += int64(len(stable))
			if len(stable) > 0 {
				check = (check*31 + stable[len(stable)-1]) % 1000000007
			}
		}
	}
	fmt.Printf("12000 ranges, 100 thresholds: %d stable mountains, checksum %d\n", count, check)
}
