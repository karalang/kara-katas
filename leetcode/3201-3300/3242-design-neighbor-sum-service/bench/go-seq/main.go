// LeetCode #3242 -- the values are 0 to n * n - 1, each once, so the
// constructor records each value's row and column; a sum reads the
// cell and adds its four side or four corner neighbours that lie in
// the grid. O(n^2) to build, O(1) a query
package main

import "fmt"

type NeighborSum struct {
	grid [][]int64
	at   [][2]int64
}

func newNeighborSum(grid [][]int64) *NeighborSum {
	n := len(grid)
	at := make([][2]int64, n*n)
	copied := make([][]int64, n)
	for r := 0; r < n; r++ {
		copied[r] = append([]int64(nil), grid[r]...)
		for c := 0; c < n; c++ {
			at[grid[r][c]] = [2]int64{int64(r), int64(c)}
		}
	}
	return &NeighborSum{copied, at}
}

func (s *NeighborSum) around(value int64, steps [][2]int64) int64 {
	n := int64(len(s.grid))
	r, c := s.at[value][0], s.at[value][1]
	sum := int64(0)
	for _, step := range steps {
		y, x := r+step[0], c+step[1]
		if y >= 0 && y < n && x >= 0 && x < n {
			sum += s.grid[y][x]
		}
	}
	return sum
}

func (s *NeighborSum) adjacentSum(value int64) int64 {
	return s.around(value, [][2]int64{{-1, 0}, {1, 0}, {0, -1}, {0, 1}})
}

func (s *NeighborSum) diagonalSum(value int64) int64 {
	return s.around(value, [][2]int64{{-1, -1}, {-1, 1}, {1, -1}, {1, 1}})
}

func answers(grid [][]int64, ops [][2]int64) []int64 {
	// each op is (0, value) for adjacentSum, (1, value) for diagonalSum
	service := newNeighborSum(grid)
	out := make([]int64, 0, len(ops))
	for _, op := range ops {
		if op[0] == 0 {
			out = append(out, service.adjacentSum(op[1]))
		} else {
			out = append(out, service.diagonalSum(op[1]))
		}
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func shuffledGrid(n int64, seed *int64) [][]int64 {
	// 0 to n * n - 1 shuffled into an n by n grid
	values := make([]int64, n*n)
	for k := range values {
		values[k] = int64(k)
	}
	for i := n*n - 1; i >= 1; i-- {
		j := nextRandom(seed) % (i + 1)
		values[i], values[j] = values[j], values[i]
	}
	grid := make([][]int64, n)
	for r := int64(0); r < n; r++ {
		grid[r] = values[r*n : (r+1)*n]
	}
	return grid
}

func randomOps(n, count int64, seed *int64) [][2]int64 {
	ops := make([][2]int64, count)
	for k := range ops {
		kind := nextRandom(seed) % 2
		ops[k] = [2]int64{kind, nextRandom(seed) % (n * n)}
	}
	return ops
}

type query struct {
	grid [][]int64
	ops  [][2]int64
}

func main() {
	// 3000 grids of 10 by 10, the constraints' most, each asked 200
	// queries, 2 n^2, the constraints' most; all drawn before any is
	// answered, each answered 8 rounds over
	seed := int64(3242)
	cases := []query{}
	for t := 0; t < 3000; t++ {
		grid := shuffledGrid(10, &seed)
		cases = append(cases, query{grid, randomOps(10, 200, &seed)})
	}
	total, check := int64(0), int64(0)
	for round := 0; round < 8; round++ {
		for _, c := range cases {
			for _, s := range answers(c.grid, c.ops) {
				total += s
				check = (check*31 + s) % 1000000007
			}
		}
	}
	fmt.Printf("3000 grids of 10 by 10, 200 queries each, 8 rounds: sum %d, checksum %d\n", total, check)
}
