// LeetCode #3479 bench -- Go: the star arm (iterative
// segment tree of basket-capacity maxima, descending to
// the leftmost fitting basket) on 10 random cases of
// n = 20000 from the LCG, fruits then baskets with values
// in 1..1000000000. The checksum folds in each answer.
package main

import "fmt"

func numOfUnplacedFruits(fruits []int64, baskets []int64) int64 {
	n := len(baskets)
	size := 1
	for size < n {
		size *= 2
	}
	tree := make([]int64, 2*size)
	copy(tree[size:size+n], baskets)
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
		} else {
			at := 1
			for at < size {
				at *= 2
				if tree[at] < fruit {
					at++
				}
			}
			tree[at] = 0
			at /= 2
			for at >= 1 {
				if tree[2*at] > tree[2*at+1] {
					tree[at] = tree[2*at]
				} else {
					tree[at] = tree[2*at+1]
				}
				if at == 1 {
					break
				}
				at /= 2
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
	var seed int64 = 3479
	var check int64
	for c := 0; c < 10; c++ {
		fruits := make([]int64, 0, 20000)
		for i := 0; i < 20000; i++ {
			fruits = append(fruits, 1+nextRandom(&seed)%1000000000)
		}
		baskets := make([]int64, 0, 20000)
		for i := 0; i < 20000; i++ {
			baskets = append(baskets, 1+nextRandom(&seed)%1000000000)
		}
		check = (check*131 + numOfUnplacedFruits(fruits, baskets)) % 1000000007
	}
	fmt.Printf("10 random cases: checksum %d\n", check)
}
