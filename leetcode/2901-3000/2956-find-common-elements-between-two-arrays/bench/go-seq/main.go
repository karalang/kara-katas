// LeetCode #2956: Find Common Elements Between Two Arrays -- Go mirror
// of common.kara (★): each array made a set, and the other's numbers
// counted by membership.
package main

import "fmt"

func findIntersectionValues(nums1, nums2 []int64) [2]int64 {
	in1 := map[int64]bool{}
	in2 := map[int64]bool{}
	for _, x := range nums1 {
		in1[x] = true
	}
	for _, x := range nums2 {
		in2[x] = true
	}
	var found [2]int64
	for _, x := range nums1 {
		if in2[x] {
			found[0]++
		}
	}
	for _, x := range nums2 {
		if in1[x] {
			found[1]++
		}
	}
	return found
}

var seed int64 = 2956

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 100000, 2
	as := make([][]int64, count)
	bs := make([][]int64, count)
	for c := 0; c < count; c++ {
		as[c] = make([]int64, 100)
		for i := range as[c] {
			as[c][i] = 1 + nextRandom()%100
		}
		bs[c] = make([]int64, 100)
		for j := range bs[c] {
			bs[c][j] = 1 + nextRandom()%100
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			found := findIntersectionValues(as[c], bs[c])
			check = ((check*31+found[0])*31 + found[1] + round) % 1000000007
		}
	}
	fmt.Printf("%d pairs of 100 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
