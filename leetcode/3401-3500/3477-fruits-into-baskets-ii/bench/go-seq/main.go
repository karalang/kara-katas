// LeetCode #3477 bench -- Go: the star arm (a segment
// tree of basket capacities; each fruit descends to the
// leftmost leaf whose capacity fits it, or is unplaced
// when the root maximum is too small) on 50 random
// cases of n = 20000 from the LCG, fruits then baskets,
// values in 1..1000, scaled far beyond the n <= 100
// constraint so the work is measurable. The checksum
// folds in each unplaced count.
package main

import "fmt"

func numOfUnplacedFruits(fruits []int64, baskets []int64) int64 {
	n := len(baskets)
	size := 1
	for size < n {
		size *= 2
	}
	tree := make([]int64, 2*size)
	for i := 0; i < n; i++ {
		tree[size+i] = baskets[i]
	}
	for node := size - 1; node >= 1; node-- {
		if tree[2*node] > tree[2*node+1] {
			tree[node] = tree[2*node]
		} else {
			tree[node] = tree[2*node+1]
		}
	}
	var unplaced int64
	for _, fruit := range fruits {
		if tree[1] < fruit {
			unplaced++
			continue
		}
		node := 1
		for node < size {
			node *= 2
			if tree[node] < fruit {
				node++
			}
		}
		tree[node] = 0
		for node /= 2; node >= 1; node /= 2 {
			if tree[2*node] > tree[2*node+1] {
				tree[node] = tree[2*node]
			} else {
				tree[node] = tree[2*node+1]
			}
		}
	}
	return unplaced
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3477
	var check int64
	for c := 0; c < 50; c++ {
		fruits := make([]int64, 0, 20000)
		baskets := make([]int64, 0, 20000)
		for i := 0; i < 20000; i++ {
			fruits = append(fruits, 1+nextRandom(&seed)%1000)
		}
		for i := 0; i < 20000; i++ {
			baskets = append(baskets, 1+nextRandom(&seed)%1000)
		}
		check = (check*131 + numOfUnplacedFruits(fruits, baskets)) % 1000000007
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
