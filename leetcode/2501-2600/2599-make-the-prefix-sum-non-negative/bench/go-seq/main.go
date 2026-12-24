// LeetCode #2599: Make the Prefix Sum Non-negative
// -- the star arm in Go, benched: the same scan and the
// same workload as prefix_nonneg.kara, the min-heap of
// negatives written out by hand.
package main

import "fmt"

type minHeap []int64

func (h *minHeap) push(x int64) {
	*h = append(*h, x)
	i := len(*h) - 1
	for i > 0 {
		parent := (i - 1) / 2
		if (*h)[parent] <= (*h)[i] {
			break
		}
		(*h)[parent], (*h)[i] = (*h)[i], (*h)[parent]
		i = parent
	}
}

func (h *minHeap) pop() int64 {
	top := (*h)[0]
	last := len(*h) - 1
	(*h)[0] = (*h)[last]
	*h = (*h)[:last]
	i := 0
	for {
		left := 2*i + 1
		right := left + 1
		smallest := i
		if left < len(*h) && (*h)[left] < (*h)[smallest] {
			smallest = left
		}
		if right < len(*h) && (*h)[right] < (*h)[smallest] {
			smallest = right
		}
		if smallest == i {
			break
		}
		(*h)[i], (*h)[smallest] = (*h)[smallest], (*h)[i]
		i = smallest
	}
	return top
}

func makePrefSumNonNegative(nums []int64) int64 {
	var negatives minHeap
	var sum, ops int64
	for _, x := range nums {
		sum += x
		if x < 0 {
			negatives.push(x)
		}
		for sum < 0 {
			sum -= negatives.pop()
			ops++
		}
	}
	return ops
}

var seed int64 = 2599

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	return (nextRandom()*32768+nextRandom())*32768 + nextRandom()
}

func main() {
	var check int64
	for c := 0; c < 10; c++ {
		var nums []int64
		for {
			nums = make([]int64, 100000)
			var total int64
			for i := range nums {
				nums[i] = wideRandom()%2000000001 - 1000000000
				total += nums[i]
			}
			if total >= 0 {
				break
			}
		}
		got := makePrefSumNonNegative(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("10 random cases of 100000 numbers: checksum %d\n", check)
}
