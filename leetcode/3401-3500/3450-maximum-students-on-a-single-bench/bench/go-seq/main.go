// LeetCode #3450 bench -- Go: the star arm (one
// pass, (student, bench) pairs deduplicated in a
// hash set, first occurrences counted per bench
// in a hash map) on 40 random cases from the
// LCG: 4000..8000 records each, student
// 1..5000, bench 1..100. The checksum folds in
// each case's answer. Generation is inside the
// timed region.

package main

import "fmt"

func maximumStudentsOnBench(students [][]int64) int64 {
	seen := make(map[[2]int64]bool)
	counts := make(map[int64]int64)
	for _, row := range students {
		pair := [2]int64{row[0], row[1]}
		if !seen[pair] {
			seen[pair] = true
			counts[row[1]]++
		}
	}
	var ans int64
	for _, count := range counts {
		if count > ans {
			ans = count
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3450
	var check int64
	for c := 0; c < 40; c++ {
		n := 4000 + nextRandom(&seed)%4001
		students := make([][]int64, 0, n)
		for i := int64(0); i < n; i++ {
			student := 1 + nextRandom(&seed)%5000
			bench := 1 + nextRandom(&seed)%100
			students = append(students, []int64{student, bench})
		}
		check = (check*131 + maximumStudentsOnBench(students)) % 1000000007
	}
	fmt.Printf("40 queries: checksum %d\n", check)
}
