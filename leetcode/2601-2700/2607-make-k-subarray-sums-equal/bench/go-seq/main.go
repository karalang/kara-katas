// LeetCode #2607: Make K-Subarray Sums Equal -- the ★ arm in Go, benched:
// the same gcd groups and medians, and the same workload as ksum.kara.
package main

import (
	"fmt"
	"sort"
)

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func makeSubKSumEqual(arr []int64, k int64) int64 {
	n := int64(len(arr))
	g := gcd(n, k)
	var total int64
	for start := int64(0); start < g; start++ {
		group := []int64{}
		for i := start; i < n; i += g {
			group = append(group, arr[i])
		}
		sort.Slice(group, func(a, b int) bool { return group[a] < group[b] })
		median := group[len(group)/2]
		for _, x := range group {
			if x > median {
				total += x - median
			} else {
				total += median - x
			}
		}
	}
	return total
}

var seed int64 = 2607

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func main() {
	arr := make([]int64, 100000)
	for i := range arr {
		arr[i] = wide()%1000000000 + 1
	}
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		for j := 0; j < 10; j++ {
			i := nextRandom() % 100000
			arr[i] = wide()%1000000000 + 1
		}
		k := wide()%100000 + 1
		check = (check*31 + makeSubKSumEqual(arr, k)%1000000007 + pass) % 1000000007
	}
	fmt.Printf("200 passes over 100000 numbers: checksum %d\n", check)
}
