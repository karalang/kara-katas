// LeetCode #2905: Find Indices With Index and Value Difference II -- the
// bench's Go mirror (see ../extremes.kara).
package main

import "fmt"

var seed int64 = 2905

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func findIndices(nums []int64, d, v int64) [2]int64 {
	n := int64(len(nums))
	var low, high int64
	for j := d; j < n; j++ {
		i := j - d
		if nums[i] < nums[low] {
			low = i
		}
		if nums[i] > nums[high] {
			high = i
		}
		if nums[j]-nums[low] >= v {
			return [2]int64{low, j}
		}
		if nums[high]-nums[j] >= v {
			return [2]int64{high, j}
		}
	}
	return [2]int64{-1, -1}
}

func main() {
	const count, rounds, n = 200, 5, 100000
	type kase struct {
		nums []int64
		d, v int64
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, n)
		for i := range nums {
			a := nextRandom()
			nums[i] = (a*32768 + nextRandom()) % 1000000000
		}
		d := nextRandom() % n
		v := 999980000 + nextRandom()%20001
		cases = append(cases, kase{nums, d, v})
	}
	var found, check int64
	for round := int64(0); round < rounds; round++ {
		for _, k := range cases {
			pair := findIndices(k.nums, k.d, k.v)
			if pair[0] >= 0 {
				found++
			}
			check = (check*31 + (pair[0]+1)*100003 + pair[1] + 1 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d, %d rounds: %d pairs found, checksum %d\n", count, n, rounds, found, check)
}
