// LeetCode #2966: Divide Array Into Arrays With Max Difference -- Go
// mirror of divide.kara (★): sorted, then cut into threes in order,
// failing if some three neighbours spread more than k.
package main

import (
	"fmt"
	"sort"
)

func divideArray(nums []int64, k int64) [][]int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	var arrays [][]int64
	for i := 0; i < len(sorted); i += 3 {
		if sorted[i+2]-sorted[i] > k {
			return nil
		}
		arrays = append(arrays, sorted[i:i+3])
	}
	return arrays
}

func fold(arrays [][]int64) int64 {
	check := int64(len(arrays))
	for _, a := range arrays {
		for _, x := range a {
			check = (check*31 + x) % 1000000007
		}
	}
	return check
}

var seed int64 = 2966

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 2000, 5
	cases := make([][]int64, count)
	ks := make([]int64, count)
	for c := 0; c < count; c++ {
		cases[c] = make([]int64, 999)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom()%300
		}
		ks[c] = nextRandom() % 6
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + fold(divideArray(cases[c], ks[c])) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 999 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
