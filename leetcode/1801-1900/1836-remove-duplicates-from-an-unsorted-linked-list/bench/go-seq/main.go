// LeetCode #1836 bench -- Go: the star arm's counting pass with a
// map on 200 rounds of 100000 numbers from 0 to 10000, drawn from
// the LCG. The sink folds each round's kept length + kept sum.
package main

import "fmt"

func deleteDuplicatesUnsorted(vals []int64) []int64 {
	counts := make(map[int64]int64, len(vals))
	for _, v := range vals {
		counts[v]++
	}
	kept := make([]int64, 0)
	for _, v := range vals {
		if counts[v] == 1 {
			kept = append(kept, v)
		}
	}
	return kept
}

func main() {
	var seed int64 = 1836
	var check int64
	for round := 0; round < 200; round++ {
		arr := make([]int64, 100000)
		for i := range arr {
			seed = (seed*1103515245 + 12345) % 2147483648
			arr[i] = (seed / 65536) % 10001
		}
		kept := deleteDuplicatesUnsorted(arr)
		var sum int64
		for _, v := range kept {
			sum += v
		}
		check = (check*131 + int64(len(kept)) + sum) % 1000000007
	}
	fmt.Printf("200 rounds of 100000 numbers: checksum %d\n", check)
}
