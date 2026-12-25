// LeetCode #3565 bench -- Go: the
// star arm (gated backtracking with
// connectivity and dead-end pruning,
// starts row-major over cells valued
// 0 or 1, directions up, right, down,
// left) on 4000 grids of 4x5
// generated in the loop from the LCG
// (seed 3565): k uniform in 1..4, the
// twenty cells shuffled by Fisher-
// Yates draws and 1..k placed on the
// first k shuffled cells. Generation
// is inside the timed region for
// every implementation. The sink
// folds each result as got = 0 for no
// path, else path length * 1000 +
// first cell id * 40 + last cell id
// (cell id = row * 5 + col), which is
// deterministic because every mirror
// runs the identical search order;
// the checksum folds as check =
// (check * 131 + got % 1000000007 +
// 1) % 1000000007.

package main

import "fmt"

var dirs = [4][2]int64{{-1, 0}, {0, 1}, {1, 0}, {0, -1}}

func pruned(m, n, head int64, visited []bool,
	remaining int64) bool {
	seen := make([]bool, m*n)
	stack := []int64{head}
	seen[head] = true
	var reached int64
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		r, c := u/n, u%n
		for _, d := range dirs {
			x, y := r+d[0], c+d[1]
			if x >= 0 && x < m && y >= 0 && y < n {
				v := x*n + y
				if !visited[v] && !seen[v] {
					seen[v] = true
					reached++
					stack = append(stack, v)
				}
			}
		}
	}
	if reached != remaining {
		return true
	}
	var ends int64
	for u := int64(0); u < m*n; u++ {
		if visited[u] {
			continue
		}
		r, c := u/n, u%n
		var degree int64
		sole := int64(-1)
		for _, d := range dirs {
			x, y := r+d[0], c+d[1]
			if x >= 0 && x < m && y >= 0 && y < n {
				v := x*n + y
				if !visited[v] || v == head {
					degree++
					sole = v
				}
			}
		}
		if degree == 0 {
			return true
		}
		if degree == 1 {
			ends++
			if ends > 1 {
				return true
			}
			if sole == head && remaining > 1 {
				return true
			}
		}
	}
	return false
}

func dfs(flat []int64, m, n, k, u, nxt int64,
	visited []bool, path *[][2]int64) bool {
	visited[u] = true
	*path = append(*path, [2]int64{u / n, u % n})
	after := nxt
	if flat[u] == nxt {
		after = nxt + 1
	}
	if int64(len(*path)) == m*n {
		if after > k {
			return true
		}
		*path = (*path)[:len(*path)-1]
		visited[u] = false
		return false
	}
	if !pruned(m, n, u, visited,
		m*n-int64(len(*path))) {
		r, c := u/n, u%n
		for _, d := range dirs {
			x, y := r+d[0], c+d[1]
			if x >= 0 && x < m && y >= 0 && y < n {
				v := x*n + y
				if !visited[v] &&
					(flat[v] == 0 || flat[v] == after) {
					if dfs(flat, m, n, k, v, after,
						visited, path) {
						return true
					}
				}
			}
		}
	}
	*path = (*path)[:len(*path)-1]
	visited[u] = false
	return false
}

func findPath(grid [][]int64, k int64) [][2]int64 {
	if len(grid) == 0 || len(grid[0]) == 0 {
		return nil
	}
	m := int64(len(grid))
	n := int64(len(grid[0]))
	var flat []int64
	for i := int64(0); i < m; i++ {
		for j := int64(0); j < n; j++ {
			flat = append(flat, grid[i][j])
		}
	}
	visited := make([]bool, m*n)
	var path [][2]int64
	for s := int64(0); s < m*n; s++ {
		if flat[s] == 0 || flat[s] == 1 {
			if dfs(flat, m, n, k, s, 1,
				visited, &path) {
				return path
			}
		}
	}
	return nil
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3565
	var check int64
	for c := 0; c < 4000; c++ {
		k := 1 + nextRandom(&seed)%4
		cells := make([]int64, 20)
		for i := range cells {
			cells[i] = int64(i)
		}
		for i := int64(19); i > 0; i-- {
			j := nextRandom(&seed) % (i + 1)
			cells[i], cells[j] = cells[j], cells[i]
		}
		grid := make([][]int64, 4)
		for r := range grid {
			grid[r] = make([]int64, 5)
		}
		for v := int64(1); v <= k; v++ {
			cell := cells[v-1]
			grid[cell/5][cell%5] = v
		}
		path := findPath(grid, k)
		var got int64
		if len(path) > 0 {
			first := path[0][0]*5 + path[0][1]
			last := path[len(path)-1][0]*5 +
				path[len(path)-1][1]
			got = int64(len(path))*1000 + first*40 + last
		}
		check = (check*131 + got%1000000007 + 1) %
			1000000007
	}
	fmt.Printf("4000 cases: checksum %d\n", check)
}
