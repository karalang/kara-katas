// LeetCode #3437 bench -- Go: the star arm
// (backtracking over the parity class each position
// requires) on 300 queries from the LCG, n in 8..10.
// The checksum folds in the permutation count and
// every entry of every permutation. Generation is
// inside the timed region.
package main

import "fmt"

func dfs(n int64, used int64, path *[]int64, results *[][]int64) {
	if int64(len(*path)) == n {
		perm := make([]int64, len(*path))
		copy(perm, *path)
		*results = append(*results, perm)
		return
	}
	var need int64 = 2
	if len(*path) > 0 {
		need = 1 - (*path)[len(*path)-1]%2
	}
	for v := int64(1); v <= n; v++ {
		if used>>v&1 == 1 {
			continue
		}
		if need != 2 && v%2 != need {
			continue
		}
		*path = append(*path, v)
		dfs(n, used|(1<<v), path, results)
		*path = (*path)[:len(*path)-1]
	}
}

func permute(n int64) [][]int64 {
	var results [][]int64
	var path []int64
	dfs(n, 0, &path, &results)
	return results
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3437
	var check int64 = 0
	for q := 0; q < 300; q++ {
		n := 8 + nextRandom(&seed)%3
		ans := permute(n)
		check = (check*131 + int64(len(ans))) % 1000000007
		for _, v := range ans {
			for _, x := range v {
				check = (check*131 + x) % 1000000007
			}
		}
	}
	fmt.Printf("300 queries: checksum %d\n", check)
}
