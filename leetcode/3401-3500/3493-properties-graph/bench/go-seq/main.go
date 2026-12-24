// LeetCode #3493 bench -- Go: the star arm
// (union-find over per-row value sets, each pair
// tested by iterating the smaller set and counting
// members of the larger, stopping at k) on 50
// random instances of n = 100, m = 100, values in
// 1..=100, k = 48 from the LCG (seed 3493). Rows
// hold ~64 distinct values and share ~40, so k = 48
// sits above the typical common count: most pairs
// scan the whole smaller set and only a few
// percent are edges, leaving a nontrivial component
// count per case. Generation is inside the timed
// region. The checksum folds in each answer.
package main

import "fmt"

func findRoot(parent []int64, x int64) int64 {
	if parent[x] == x {
		return x
	}
	root := findRoot(parent, parent[x])
	parent[x] = root
	return root
}

func sharesAtLeast(sets []map[int64]bool, i, j int, k int64) bool {
	smaller, larger := sets[i], sets[j]
	if len(sets[j]) < len(sets[i]) {
		smaller, larger = sets[j], sets[i]
	}
	var count int64
	for v := range smaller {
		if larger[v] {
			count++
			if count >= k {
				return true
			}
		}
	}
	return false
}

func numberOfComponents(properties [][]int64, k int64) int64 {
	n := len(properties)
	sets := make([]map[int64]bool, n)
	for i, row := range properties {
		s := make(map[int64]bool, len(row))
		for _, v := range row {
			s[v] = true
		}
		sets[i] = s
	}
	parent := make([]int64, n)
	for i := range parent {
		parent[i] = int64(i)
	}
	components := int64(n)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			if sharesAtLeast(sets, i, j, k) {
				ri := findRoot(parent, int64(i))
				rj := findRoot(parent, int64(j))
				if ri != rj {
					parent[ri] = rj
					components--
				}
			}
		}
	}
	return components
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3493
	var check int64
	for c := 0; c < 50; c++ {
		properties := make([][]int64, 0, 100)
		for i := 0; i < 100; i++ {
			row := make([]int64, 0, 100)
			for j := 0; j < 100; j++ {
				row = append(row, 1+nextRandom(&seed)%100)
			}
			properties = append(properties, row)
		}
		check = (check*131 + numberOfComponents(properties, 48)) % 1000000007
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
