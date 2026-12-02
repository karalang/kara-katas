// Mirror of closest.kara's bench (the ★ arm).
package main

import "fmt"

var seed int64 = 3171

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func value(top int64) int64 {
	hi := nextRandom()
	lo := nextRandom()
	return 1 + (hi*32768+lo)%top
}

func minimumDifference(nums []int64, k int64) int64 {
	var ending []int64
	best := int64(1<<63 - 1)
	for _, x := range nums {
		next := []int64{x}
		for _, v := range ending {
			joined := v | x
			if joined != next[len(next)-1] {
				next = append(next, joined)
			}
		}
		for _, v := range next {
			gap := k - v
			if gap < 0 {
				gap = -gap
			}
			best = min(best, gap)
		}
		ending = next
	}
	return best
}

func main() {
	type kase struct {
		nums []int64
		k    int64
	}
	cases := make([]kase, 0, 16)
	for c := 0; c < 16; c++ {
		nums := make([]int64, 100000)
		for i := range nums {
			if c%2 == 0 {
				nums[i] = value(1000000000)
			} else {
				nums[i] = int64(1) << (nextRandom() % 30)
			}
		}
		cases = append(cases, kase{nums, value(1000000000)})
	}
	var total, check int64
	for _, cs := range cases {
		gap := minimumDifference(cs.nums, cs.k)
		total += gap
		check = (check*31 + gap) % 1000000007
	}
	fmt.Printf("16 arrays of 100000 values: gaps sum %d, checksum %d\n", total, check)
}
