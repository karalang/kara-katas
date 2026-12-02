// LeetCode #3072 bench -- the ★ arm: the values ranked by a sorted copy
// without repeats, one Fenwick tree of counts per array, and
// greaterCount as the length minus the count up to the value's rank.
package main

import (
	"fmt"
	"slices"
	"sort"
)

func add(tree []int64, rank int) {
	for i := rank; i < len(tree); i += i & -i {
		tree[i]++
	}
}

func atMost(tree []int64, rank int) int64 {
	sum := int64(0)
	for i := rank; i > 0; i -= i & -i {
		sum += tree[i]
	}
	return sum
}

func resultArray(nums []int64) []int64 {
	ranks := slices.Clone(nums)
	slices.Sort(ranks)
	ranks = slices.Compact(ranks)
	rankOf := func(v int64) int { return sort.Search(len(ranks), func(i int) bool { return ranks[i] >= v }) + 1 }
	tree1 := make([]int64, len(ranks)+1)
	tree2 := make([]int64, len(ranks)+1)
	arr1 := []int64{nums[0]}
	arr2 := []int64{nums[1]}
	add(tree1, rankOf(nums[0]))
	add(tree2, rankOf(nums[1]))
	for _, v := range nums[2:] {
		r := rankOf(v)
		greater1 := int64(len(arr1)) - atMost(tree1, r)
		greater2 := int64(len(arr2)) - atMost(tree2, r)
		if greater1 > greater2 || (greater1 == greater2 && len(arr1) <= len(arr2)) {
			arr1 = append(arr1, v)
			add(tree1, r)
		} else {
			arr2 = append(arr2, v)
			add(tree2, r)
		}
	}
	return append(arr1, arr2...)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	count, n := 8, 100000
	seed := int64(3072)
	arrays := make([][]int64, count)
	for a := range arrays {
		nums := make([]int64, n)
		for i := range nums {
			hi := nextRandom(&seed)
			nums[i] = 1 + (hi*32768+nextRandom(&seed))%1000000000
		}
		arrays[a] = nums
	}
	check := int64(0)
	for _, nums := range arrays {
		for i, v := range resultArray(nums) {
			check = (check*31 + v%1000003*int64(i+1)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values: checksum %d\n", count, n, check)
}
