// LeetCode #2545: Sort the Students by Their Kth Score -- the ★ arm's
// sort by the kth score, highest first, benched; mirrors students.kara.
package main

import (
	"fmt"
	"sort"
)

func sortTheStudents(score [][]int64, k int) [][]int64 {
	sort.Slice(score, func(a, b int) bool { return score[a][k] > score[b][k] })
	return score
}

var seed int64 = 2545

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var matrices [][][]int64
	for a := 0; a < 100; a++ {
		values := make([]int64, 5000)
		for i := range values {
			values[i] = int64(i + 1)
		}
		for i := int64(4999); i >= 1; i-- {
			hi := nextRandom()
			j := (hi*32768 + nextRandom()) % (i + 1)
			values[i], values[j] = values[j], values[i]
		}
		m := make([][]int64, 250)
		for r := range m {
			m[r] = make([]int64, 20)
			for c := range m[r] {
				m[r][c] = values[r*20+c] * 20
			}
		}
		matrices = append(matrices, m)
	}
	count := int64(len(matrices))
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		for a := range matrices {
			x := nextRandom() % 250
			y := nextRandom() % 250
			matrices[a][x], matrices[a][y] = matrices[a][y], matrices[a][x]
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			k := int(nextRandom() % 20)
			src := matrices[(start+i)%count]
			cp := make([][]int64, len(src))
			for r := range src {
				cp[r] = append([]int64{}, src[r]...)
			}
			for _, row := range sortTheStudents(cp, k) {
				check = (check*31 + row[0]*7 + row[k] + pass) % 1000000007
			}
		}
	}
	fmt.Printf("200 passes over 100 matrices of 250 by 20: checksum %d\n", check)
}
