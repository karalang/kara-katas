// LeetCode #3069 -- the bench twin of split.kara in Go.
package main

import "fmt"

func resultArray(nums []int64) []int64 {
	arr1 := []int64{nums[0]}
	arr2 := []int64{nums[1]}
	for _, v := range nums[2:] {
		if arr1[len(arr1)-1] > arr2[len(arr2)-1] {
			arr1 = append(arr1, v)
		} else {
			arr2 = append(arr2, v)
		}
	}
	return append(arr1, arr2...)
}

var seed int64 = 3069

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 20000, 50, 40
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		pool := make([]int64, 100)
		for i := range pool {
			pool[i] = int64(i + 1)
		}
		for i := 99; i >= 1; i-- {
			j := nextRandom() % int64(i+1)
			pool[i], pool[j] = pool[j], pool[i]
		}
		cases = append(cases, pool[:size])
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, nums := range cases {
			result := resultArray(nums)
			check = (check*31 + result[round]*100 + result[size-1-round]) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, %d rounds: checksum %d\n", count, size, rounds, check)
}
