// LeetCode #2567 bench, Go: the ★ arm (sort, then the least spread left
// after changing two ends) over 600 arrays of 3000 numbers, 10 passes.
package main

import (
	"fmt"
	"slices"
)

var seed int64 = 2567

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func minimizeSum(nums []int64) int64 {
	a := slices.Clone(nums)
	slices.Sort(a)
	n := len(a)
	return min(a[n-1]-a[2], a[n-3]-a[0], a[n-2]-a[1])
}

func main() {
	arrays := make([][]int64, 600)
	for k := range arrays {
		arrays[k] = make([]int64, 3000)
		for i := range arrays[k] {
			arrays[k][i] = wideRandom()%1000000000 + 1
		}
	}
	n := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for k := range arrays {
			arrays[k][nextRandom()%3000] += pass
		}
		start := check % n
		for i := int64(0); i < n; i++ {
			v := minimizeSum(arrays[(start+i)%n])
			check = (check*31 + v + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 600 arrays of 3000 numbers: checksum %d\n", check)
}
