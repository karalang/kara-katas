// LeetCode #2610: Convert an Array Into a 2D Array With Conditions -- the
// ★ arm in Go, benched: the k-th copy of a number goes in row k - 1, and
// the same workload as convert.kara.
package main

import "fmt"

func findMatrix(nums []int64) [][]int64 {
	copies := make([]int, len(nums)+1)
	var rows [][]int64
	for _, x := range nums {
		row := copies[x]
		if row == len(rows) {
			rows = append(rows, nil)
		}
		rows[row] = append(rows[row], x)
		copies[x]++
	}
	return rows
}

var seed int64 = 2610

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const n = 100000
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = nextRandom()%1000 + 1
	}
	var check int64
	for pass := int64(0); pass < 100; pass++ {
		for r := 0; r < 10; r++ {
			hi := nextRandom()
			i := (hi*32768 + nextRandom()) % n
			nums[i] = nextRandom()%1000 + 1
		}
		rows := findMatrix(nums)
		check = (check*31 + int64(len(rows)) + pass) % 1000000007
		for _, row := range rows {
			check = (check*31 + int64(len(row))*1001 + row[0]) % 1000000007
		}
	}
	fmt.Printf("100 passes over 100000 numbers: checksum %d\n", check)
}
