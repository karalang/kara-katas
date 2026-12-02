// LeetCode #1947 bench: ten surveys of 8 students, 8 mentors and 8
// questions built once, then 50000 calls of the ★ arm, each on the survey
// the checksum so far picks.
package main

import (
	"fmt"
	"math/bits"
)

// every pair's score counted once; then best[mask] is the most the first
// popcount(mask) students can score with the mentors in mask
func maxCompatibilitySum(students, mentors [][]int64) int64 {
	m := len(students)
	n := len(students[0])
	score := make([][]int64, m)
	for i := range score {
		score[i] = make([]int64, m)
		for j := 0; j < m; j++ {
			for k := 0; k < n; k++ {
				if students[i][k] == mentors[j][k] {
					score[i][j]++
				}
			}
		}
	}
	full := 1 << m
	best := make([]int64, full)
	for mask := 0; mask < full; mask++ {
		i := bits.OnesCount(uint(mask))
		if i == m {
			continue
		}
		for j := 0; j < m; j++ {
			if mask&(1<<j) == 0 {
				next := mask | (1 << j)
				if v := best[mask] + score[i][j]; v > best[next] {
					best[next] = v
				}
			}
		}
	}
	return best[full-1]
}

var seed int64 = 1947

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomAnswers() [][]int64 {
	rows := make([][]int64, 8)
	for i := range rows {
		rows[i] = make([]int64, 8)
		for k := range rows[i] {
			rows[i][k] = nextRandom() % 2
		}
	}
	return rows
}

func main() {
	var students, mentors [][][]int64
	for c := 0; c < 10; c++ {
		students = append(students, randomAnswers())
		mentors = append(mentors, randomAnswers())
	}
	var check int64
	for c := 0; c < 50000; c++ {
		k := check % 10
		check = (check*31 + maxCompatibilitySum(students[k], mentors[k]) + 1) % 1000000007
	}
	fmt.Printf("50000 calls: checksum %d\n", check)
}
