// LeetCode #1940 bench -- Go: the star arm (k-way pointers) on
// 30 rounds of 8 sorted arrays over the candidates 0..20000: every
// 10th value is planted in all 8 arrays and each other candidate is
// kept when its LCG draw is even, so each array holds about 11000
// values and the common subsequence holds the 2000 planted values
// plus whatever filler all 8 arrays happened to keep. Each round's
// result (length, then elements) folds into the checksum.
package main

import "fmt"

func longestCommonSubsequence(arrays [][]int64) []int64 {
	k := len(arrays)
	var out []int64
	if k == 0 {
		return out
	}
	ptr := make([]int, k)
	for {
		var top int64
		started := false
		for i := 0; i < k; i++ {
			if ptr[i] >= len(arrays[i]) {
				return out
			}
			head := arrays[i][ptr[i]]
			if !started || head > top {
				top = head
			}
			started = true
		}
		allEqual := true
		for i := 0; i < k; i++ {
			if arrays[i][ptr[i]] < top {
				ptr[i]++
				allEqual = false
			}
		}
		if allEqual {
			out = append(out, top)
			for i := 0; i < k; i++ {
				ptr[i]++
			}
		}
	}
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func benchCase(seed *int64) [][]int64 {
	var arrays [][]int64
	for i := 0; i < 8; i++ {
		var a []int64
		for v := int64(0); v < 20000; v++ {
			r := nextRandom(seed)
			if v%10 == 0 || r%2 == 0 {
				a = append(a, v)
			}
		}
		arrays = append(arrays, a)
	}
	return arrays
}

func main() {
	var seed int64 = 1940
	var check int64
	for round := 0; round < 30; round++ {
		result := longestCommonSubsequence(benchCase(&seed))
		check = (check*131 + int64(len(result))) % 1000000007
		for _, x := range result {
			check = (check*131 + x) % 1000000007
		}
	}
	fmt.Printf("30 rounds of 8 sorted arrays over 0..20000: checksum %d\n", check)
}
