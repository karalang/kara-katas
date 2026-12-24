// LeetCode #2519 bench -- Go: the star arm (coordinate
// compression plus a Fenwick tree in both directions) on
// 100 random cases from the LCG: 1..32768 elements each,
// k in 1..100, values 1..32768 (the LCG output range,
// shifted by one).
package main

import (
	"fmt"
	"sort"
)

func kBigIndices(nums []int64, k int64) int64 {
	n := len(nums)
	distinct := make([]int64, n)
	copy(distinct, nums)
	sort.Slice(distinct, func(a, b int) bool { return distinct[a] < distinct[b] })
	size := 0
	for i := 0; i < n; i++ {
		if i == 0 || distinct[i] != distinct[size-1] {
			distinct[size] = distinct[i]
			size++
		}
	}
	distinct = distinct[:size]
	ranks := make([]int64, n)
	for i, x := range nums {
		ranks[i] = int64(sort.Search(size, func(j int) bool { return distinct[j] >= x })) + 1
	}
	leftOk := make([]bool, n)
	tree := make([]int64, size+2)
	for i := 0; i < n; i++ {
		var total int64
		for j := ranks[i] - 1; j > 0; j -= j & -j {
			total += tree[j]
		}
		leftOk[i] = total >= k
		for j := ranks[i]; j <= int64(size); j += j & -j {
			tree[j]++
		}
	}
	tree = make([]int64, size+2)
	var ans int64
	for i := n - 1; i >= 0; i-- {
		var total int64
		for j := ranks[i] - 1; j > 0; j -= j & -j {
			total += tree[j]
		}
		if leftOk[i] && total >= k {
			ans++
		}
		for j := ranks[i]; j <= int64(size); j += j & -j {
			tree[j]++
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2519
	var check int64
	for c := 0; c < 100; c++ {
		n := 1 + nextRandom(&seed)%32768
		k := 1 + nextRandom(&seed)%100
		var nums []int64
		for i := int64(0); i < n; i++ {
			nums = append(nums, 1+nextRandom(&seed))
		}
		got := kBigIndices(nums, k)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
