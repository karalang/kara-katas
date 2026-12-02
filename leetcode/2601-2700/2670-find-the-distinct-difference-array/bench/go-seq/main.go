// LeetCode #2670: Find the Distinct Difference Array -- the ★ arm in Go,
// benched: every count taken first, then a walk forward adding to the
// prefix at a first sight and taking from the suffix at a last; the same
// workload as diff.kara.
package main

import "fmt"

func distinctDifferenceArray(nums []int64) []int64 {
	left := make([]int64, 51)
	for _, x := range nums {
		left[x]++
	}
	suffix := int64(0)
	for _, c := range left {
		if c > 0 {
			suffix++
		}
	}
	seen := make([]bool, 51)
	prefix := int64(0)
	diff := make([]int64, 0, len(nums))
	for _, x := range nums {
		if !seen[x] {
			seen[x] = true
			prefix++
		}
		left[x]--
		if left[x] == 0 {
			suffix--
		}
		diff = append(diff, prefix-suffix)
	}
	return diff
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
	n := int64(200000)
	seed := int64(2670)
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = nextRandom(&seed)%50 + 1
	}
	check := int64(0)
	for pass := int64(0); pass < 600; pass++ {
		for q := 0; q < 100; q++ {
			i := place(&seed, n)
			nums[i] = nextRandom(&seed)%50 + 1
		}
		diff := distinctDifferenceArray(nums)
		total := int64(0)
		for _, d := range diff {
			total += d
		}
		check = (check*1009 + total + 10000000 + pass) % 1000000007
		for j := int64(0); j < n; j += 1000 {
			check = (check*31 + diff[j] + 100) % 1000000007
		}
	}
	fmt.Printf("600 passes over 200000 numbers: checksum %d\n", check)
}
