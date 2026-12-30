// Bench for LeetCode #3698: the star arm on
// 5000 cases generated in the loop. The LCG
// seeded 3698 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is a
// mountain array of length 2000: the peak sits
// in the middle third (chosen by a draw), the
// array rises by 3 plus a jitter bit per step
// to the peak and falls the same way after it,
// so exactly the two splits around the peak
// are valid and the answer is the smaller of
// their sum differences (answers run from 0 to
// 1997351). Each case runs the star arm: walk
// the rising run from the start and the
// falling run from the end to bound the valid
// left lengths, sum the array, and price the
// at most two candidates; generation is inside
// the timed region for every implementation.
// The sink folds each answer + 1 with
// fold(check, v) = (check * 131 + v) %
// 1000000007 and prints "5000 cases: checksum
// N".

package main

import "fmt"

func splitArray(nums []int64) int64 {
	n := int64(len(nums))
	if n < 2 {
		return -1
	}
	leftMax := int64(1)
	for leftMax < n &&
		nums[leftMax-1] < nums[leftMax] {
		leftMax++
	}
	rightMin := n - 1
	for rightMin > 0 &&
		nums[rightMin-1] > nums[rightMin] {
		rightMin--
	}
	lo := rightMin
	if lo < 1 {
		lo = 1
	}
	hi := leftMax
	if hi > n-1 {
		hi = n - 1
	}
	if lo > hi {
		return -1
	}
	var total int64
	for _, v := range nums {
		total += v
	}
	var pref int64
	for i := int64(0); i < lo; i++ {
		pref += nums[i]
	}
	best := total - 2*pref
	if best < 0 {
		best = -best
	}
	for length := lo + 1; length <= hi; length++ {
		pref += nums[length-1]
		d := total - 2*pref
		if d < 0 {
			d = -d
		}
		if d < best {
			best = d
		}
	}
	return best
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	state := int64(3698)
	var check int64
	for c := 0; c < 5000; c++ {
		n := int64(2000)
		peak := n/3 + nextRandom(&state)%(n/3)
		nums := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			jitter := nextRandom(&state) % 2
			if i < peak {
				nums = append(nums,
					(i+1)*3+jitter)
			} else if i > peak {
				nums = append(nums,
					(n-i)*3+jitter)
			} else {
				m := peak
				if n-peak > m {
					m = n - peak
				}
				nums = append(nums,
					3*m+10+jitter)
			}
		}
		check = fold(check, splitArray(nums)+1)
	}
	fmt.Printf("5000 cases: checksum %d\n", check)
}
