// LeetCode #3033: Modify the Matrix -- the bench twin of modify.kara:
// each column's largest value found in one pass over the rows, then a
// copy of the matrix with every -1 replaced by its column's largest.
package main

import "fmt"

func modifiedMatrix(matrix [][]int64) [][]int64 {
	n := len(matrix[0])
	largest := make([]int64, n)
	for j := range largest {
		largest[j] = -1
	}
	for _, row := range matrix {
		for j := 0; j < n; j++ {
			largest[j] = max(largest[j], row[j])
		}
	}
	answer := make([][]int64, len(matrix))
	for i, row := range matrix {
		answer[i] = append([]int64(nil), row...)
	}
	for _, row := range answer {
		for j := 0; j < n; j++ {
			if row[j] == -1 {
				row[j] = largest[j]
			}
		}
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, size, rounds = 2000, 50, int64(10)
	seed := int64(3033)
	cases := make([][][]int64, count)
	for c := range cases {
		matrix := make([][]int64, size)
		for i := range matrix {
			row := make([]int64, size)
			for j := range row {
				r := nextRandom(&seed) % 404
				if r < 101 {
					row[j] = -1
				} else {
					row[j] = r % 101
				}
			}
			matrix[i] = row
		}
		cases[c] = matrix
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, matrix := range cases {
			answer := modifiedMatrix(matrix)
			var total int64
			for _, row := range answer {
				for _, x := range row {
					total += x
				}
			}
			check = (check*31 + total + round) % 1000000007
		}
	}
	fmt.Printf("%d matrices of %d by %d, %d rounds: checksum %d\n", count, size, size, rounds, check)
}
