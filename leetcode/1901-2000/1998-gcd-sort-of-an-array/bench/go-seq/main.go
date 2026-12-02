// LeetCode #1998: GCD Sort of an Array -- bench, the ★ arm in Go
package main

import (
	"fmt"
	"slices"
)

func find(parent []int64, x int64) int64 {
	for parent[x] != x {
		parent[x] = parent[parent[x]]
		x = parent[x]
	}
	return x
}

func gcdSort(nums []int64) bool {
	most := slices.Max(nums)
	smallest := make([]int64, most+1)
	for i := range smallest {
		smallest[i] = int64(i)
	}
	for p := int64(2); p*p <= most; p++ {
		if smallest[p] == p {
			for m := p * p; m <= most; m += p {
				if smallest[m] == m {
					smallest[m] = p
				}
			}
		}
	}
	parent := make([]int64, most+1)
	for i := range parent {
		parent[i] = int64(i)
	}
	for _, v := range nums {
		x := v
		for x > 1 {
			q := smallest[x]
			a, b := find(parent, v), find(parent, q)
			parent[a] = b
			for x%q == 0 {
				x /= q
			}
		}
	}
	sorted := slices.Clone(nums)
	slices.Sort(sorted)
	for i := range nums {
		if find(parent, nums[i]) != find(parent, sorted[i]) {
			return false
		}
	}
	return true
}

var seed int64 = 1998

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 10)
	for k := range lists {
		lists[k] = make([]int64, 30000)
		for i := range lists[k] {
			v := 2 + nextRandom()%99999
			if k%2 == 0 {
				v -= v % 2
			}
			lists[k][i] = v
		}
	}
	var check int64
	for r := 0; r < 100; r++ {
		if gcdSort(lists[check%10]) {
			check = (check*3 + 2) % 1000000007
		} else {
			check = (check*3 + 1) % 1000000007
		}
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
