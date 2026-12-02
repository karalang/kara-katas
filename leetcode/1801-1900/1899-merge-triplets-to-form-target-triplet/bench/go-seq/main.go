// LeetCode #1899: Merge Triplets to Form Target Triplet --
// the bench in Go: the ★ arm over 500 calls on 20 lists of 10^5 random
// triplets, built once, each call's list drawn from the checksum so far.
package main

import "fmt"

func mergeTriplets(triplets [][]int64, target []int64) bool {
	var met [3]bool
	for _, t := range triplets {
		if t[0] <= target[0] && t[1] <= target[1] && t[2] <= target[2] {
			for i := 0; i < 3; i++ {
				if t[i] == target[i] {
					met[i] = true
				}
			}
		}
	}
	return met[0] && met[1] && met[2]
}

var seed int64 = 1899

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	cases := make([][][]int64, 20)
	targets := make([][]int64, 20)
	for c := 0; c < 20; c++ {
		ts := make([][]int64, 100000)
		for k := range ts {
			t := make([]int64, 3)
			for i := range t {
				t[i] = 1 + nextRandom()%1000
			}
			ts[k] = t
		}
		target := []int64{0, 0, 0}
		for k := 0; k < 100; k++ {
			for i := 0; i < 3; i++ {
				if ts[k*1000][i] > target[i] {
					target[i] = ts[k*1000][i]
				}
			}
		}
		if c%2 == 1 {
			target[c%3]++
		}
		cases[c] = ts
		targets[c] = target
	}
	var check int64
	for call := int64(0); call < 500; call++ {
		c := (check*7 + call) % 20
		v := int64(1)
		if mergeTriplets(cases[c], targets[c]) {
			v = 2
		}
		check = (check*31 + v) % 1000000007
	}
	fmt.Printf("500 calls: checksum %d\n", check)
}
