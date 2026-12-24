// LeetCode #3491 bench -- Go: the star arm
// (digit-trie arena, children rows of 10 plus
// terminal flags; insert each number, detecting a
// walk through a terminal node, a duplicate end,
// or an end on a node with children) on 200 cases
// of n = 5000 length-10 digit strings from the LCG
// (seed 3491; equal-length strings can only
// conflict by being equal, so prefix collisions
// are rare and the full trie is built).
// Generation is inside the timed region. The
// checksum folds in each answer as 1 or 0.
package main

import "fmt"

func phonePrefix(numbers []string) bool {
	children := [][]int{makeRow()}
	terminal := []bool{false}
	for _, s := range numbers {
		node := 0
		for _, c := range s {
			if terminal[node] {
				return false
			}
			d := int(c) - 48
			if children[node][d] == -1 {
				children[node][d] = len(children)
				children = append(children, makeRow())
				terminal = append(terminal, false)
			}
			node = children[node][d]
		}
		if terminal[node] {
			return false
		}
		for d := 0; d < 10; d++ {
			if children[node][d] != -1 {
				return false
			}
		}
		terminal[node] = true
	}
	return true
}

func makeRow() []int {
	row := make([]int, 10)
	for d := range row {
		row[d] = -1
	}
	return row
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3491
	var check int64
	for c := 0; c < 200; c++ {
		numbers := make([]string, 0, 5000)
		for i := 0; i < 5000; i++ {
			buf := make([]byte, 0, 10)
			for j := 0; j < 10; j++ {
				buf = append(buf, byte('0'+nextRandom(&seed)%10))
			}
			numbers = append(numbers, string(buf))
		}
		var bit int64
		if phonePrefix(numbers) {
			bit = 1
		}
		check = (check*131 + bit) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
