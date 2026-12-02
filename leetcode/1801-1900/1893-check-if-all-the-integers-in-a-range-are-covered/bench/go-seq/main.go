// LeetCode #1893: Check if All the Integers in a Range Are Covered -- the bench
// in Go: the same ★ algorithm and workload as is_covered.kara.
package main

import "fmt"

func isCovered(ranges [][]int64, left, right int64) bool {
	diff := make([]int64, 52)
	for _, r := range ranges {
		diff[r[0]]++
		diff[r[1]+1]--
	}
	var held int64
	for x := int64(1); x < 51; x++ {
		held += diff[x]
		if x >= left && x <= right && held == 0 {
			return false
		}
	}
	return true
}

var seed int64 = 1893

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	type kase struct {
		ranges      [][]int64
		left, right int64
	}
	cases := make([]kase, 1000)
	for c := range cases {
		ranges := make([][]int64, 50)
		for i := range ranges {
			a := 1 + nextRandom()%50
			b := min(a+nextRandom()%4, 50)
			ranges[i] = []int64{a, b}
		}
		a := 1 + nextRandom()%50
		b := min(a+nextRandom()%8, 50)
		cases[c] = kase{ranges, a, b}
	}
	var check int64
	for call := int64(0); call < 1000000; call++ {
		k := cases[(check*7+call)%1000]
		v := int64(1)
		if isCovered(k.ranges, k.left, k.right) {
			v = 2
		}
		check = (check*31 + v) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
