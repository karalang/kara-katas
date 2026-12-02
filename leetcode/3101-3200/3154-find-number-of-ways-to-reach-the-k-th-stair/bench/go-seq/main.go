// LeetCode #3154 -- the ★ arm in Go: a path ends on k after j ups exactly
// when it took 2^j - k downs, C(j + 1, m) ways, read from a table of
// Pascal's triangle.
package main

import "fmt"

func waysToReachStair(k int64) int64 {
	pascal := make([][]int64, 0, 33)
	for r := 0; r < 33; r++ {
		row := make([]int64, r+1)
		for c := range row {
			row[c] = 1
		}
		for c := 1; c < r; c++ {
			row[c] = pascal[r-1][c-1] + pascal[r-1][c]
		}
		pascal = append(pascal, row)
	}
	var ways int64
	for j := int64(0); j < 32; j++ {
		downs := (int64(1) << j) - k
		if downs >= 0 && downs <= j+1 {
			ways += pascal[j+1][downs]
		}
	}
	return ways
}

var seed int64 = 3154

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	stairs := make([]int64, 20000)
	for i := range stairs {
		if nextRandom()%2 == 0 {
			j := nextRandom() % 30
			stairs[i] = (int64(1) << j) - nextRandom()%(j+2)
		} else {
			a := nextRandom()
			b := nextRandom()
			stairs[i] = (a*32768 + b) % 1000000001
		}
	}
	var ways, check int64
	for r := 0; r < 6; r++ {
		for _, k := range stairs {
			w := waysToReachStair(k)
			ways += w
			check = (check*31 + w) % 1000000007
		}
	}
	fmt.Printf("20000 stairs, 6 rounds: %d ways, checksum %d\n", ways, check)
}
