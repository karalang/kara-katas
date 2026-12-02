// LeetCode #2576: Find the Maximum Number of Marked Indices -- the ★ arm's
// two pointers over the sorted halves, benched; mirrors marked.kara.
package main

import (
	"fmt"
	"sort"
)

func maxMarked(nums []int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	n := len(sorted)
	j := n - n/2
	var pairs int64
	for i := 0; i < n/2; i++ {
		for j < n && 2*sorted[i] > sorted[j] {
			j++
		}
		if j == n {
			break
		}
		pairs++
		j++
	}
	return 2 * pairs
}

var seed int64 = 2576

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw() int64 {
	hi := nextRandom()
	return (hi*32768+nextRandom())%1000000000 + 1
}

func main() {
	arrays := make([][]int64, 100)
	for a := range arrays {
		arrays[a] = make([]int64, 2000)
		for i := range arrays[a] {
			arrays[a][i] = draw()
		}
	}
	count := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 100; pass++ {
		for a := range arrays {
			at := nextRandom() % 2000
			arrays[a][at] = draw()
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + maxMarked(arrays[(start+i)%count]) + pass) % 1000000007
		}
	}
	fmt.Printf("100 passes over 100 arrays of 2000 numbers: checksum %d\n", check)
}
