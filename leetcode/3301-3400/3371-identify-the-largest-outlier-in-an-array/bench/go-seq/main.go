// LeetCode #3371 -- the bench in Go, the ★ arm: the values counted in a
// map, each tried as the outlier, which works when the rest is twice
// another value; the largest that works kept.
package main

import "fmt"

func getLargestOutlier(nums []int64) int64 {
	var total int64
	for _, x := range nums {
		total += x
	}
	counts := map[int64]int64{}
	for _, x := range nums {
		counts[x]++
	}
	found := false
	var best int64
	for _, x := range nums {
		rest := total - x
		if rest%2 != 0 {
			continue
		}
		half := rest / 2
		need := int64(1)
		if half == x {
			need = 2
		}
		if counts[half] >= need && (!found || x > best) {
			best = x
			found = true
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

// n - 2 special values in pairs v and -v, one left over when odd, their
// sum, and an outlier, all from -top to top, shuffled
func planted(seed *int64, n int, top int64) ([]int64, int64) {
	values := []int64{}
	for p := 0; p < (n-2)/2; p++ {
		v := nextRandom(seed)%(2*top+1) - top
		values = append(values, v, -v)
	}
	if (n-2)%2 == 1 {
		values = append(values, nextRandom(seed)%(2*top+1)-top)
	}
	var sum int64
	for _, v := range values {
		sum += v
	}
	values = append(values, sum)
	outlier := nextRandom(seed)%(2*top+1) - top
	values = append(values, outlier)
	for i := n - 1; i > 0; i-- {
		j := nextRandom(seed) % int64(i+1)
		values[i], values[j] = values[j], values[i]
	}
	return values, outlier
}

func main() {
	// 10^5 values from -1000 to 1000, the constraints' most, with an
	// outlier planted, drawn once; then 240 rounds, the r-th swapping two
	// places and answering again
	seed := int64(3371)
	const n = 100000
	nums, _ := planted(&seed, n, 1000)
	var total, check int64
	for r := 0; r < 240; r++ {
		i, j := r*7919%n, r*104729%n
		nums[i], nums[j] = nums[j], nums[i]
		got := getLargestOutlier(nums)
		total += got
		check = (check*31 + got + 1000) % 1000000007
	}
	fmt.Printf("240 rounds over 100000 values: sum %d, checksum %d\n", total, check)
}
