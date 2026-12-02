// LeetCode #3159 -- the ★ arm in Go: the indices that hold x listed once,
// in order, and the q-th occurrence read as entry q - 1, or -1 when the
// list is shorter.
package main

import "fmt"

func occurrencesOfElement(nums, queries []int64, x int64) []int64 {
	var at []int64
	for i, v := range nums {
		if v == x {
			at = append(at, int64(i))
		}
	}
	out := make([]int64, len(queries))
	for k, q := range queries {
		if q <= int64(len(at)) {
			out[k] = at[q-1]
		} else {
			out[k] = -1
		}
	}
	return out
}

var seed int64 = 3159

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(top int64) int64 {
	a := nextRandom()
	b := nextRandom()
	return (a*32768 + b) % top
}

func main() {
	tops := []int64{2, 10, 100, 10000}
	reaches := []int64{100000, 11000, 1100, 100}
	var cases [4][2][]int64
	for c := range tops {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = 1 + draw(tops[c])
		}
		queries := make([]int64, 100000)
		for k := range queries {
			queries[k] = 1 + draw(reaches[c])
		}
		cases[c] = [2][]int64{nums, queries}
	}
	var found, check int64
	for r := 0; r < 60; r++ {
		for _, cs := range cases {
			for _, a := range occurrencesOfElement(cs[0], cs[1], 1) {
				if a >= 0 {
					found++
				}
				check = (check*31 + a + 1) % 1000000007
			}
		}
	}
	fmt.Printf("4 arrays of 100000 values with 100000 queries, 60 rounds: %d found, checksum %d\n", found, check)
}
