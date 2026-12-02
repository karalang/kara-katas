// LeetCode #1862: Sum of Floored Pairs -- the bench in Go: the ★ arm over 60
// calls on 10 lists of 10^5 numbers up to 10^5, built once, each call's
// list drawn from the checksum so far. Each call is handed a slice of the
// list, not a copy.
package main

import "fmt"

func sumOfFlooredPairs(nums []int64) int64 {
	var top int64
	for _, x := range nums {
		if x > top {
			top = x
		}
	}
	count := make([]int64, top+1)
	for _, x := range nums {
		count[x]++
	}
	below := make([]int64, top+2)
	for v := int64(0); v <= top; v++ {
		below[v+1] = below[v] + count[v]
	}
	var total int64
	for d := int64(1); d <= top; d++ {
		if count[d] == 0 {
			continue
		}
		for k := int64(1); k*d <= top; k++ {
			hi := k*d + d
			if hi > top+1 {
				hi = top + 1
			}
			total = (total + count[d]*k%1000000007*(below[hi]-below[k*d])) % 1000000007
		}
	}
	return total
}

var seed int64 = 1862

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	high := nextRandom()
	return high*32768 + nextRandom()
}

func main() {
	lists := make([][]int64, 10)
	for l := range lists {
		lists[l] = make([]int64, 100000)
		for i := range lists[l] {
			lists[l][i] = 1 + wideRandom()%100000
		}
	}
	var check int64
	for call := int64(0); call < 60; call++ {
		check = (check*31 + sumOfFlooredPairs(lists[(check*7+call)%10])) % 1000000007
	}
	fmt.Printf("60 calls: checksum %d\n", check)
}
