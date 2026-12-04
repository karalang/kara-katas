// LeetCode #2553: Separate the Digits in an Array -- the ★ arm in Go,
// benched: each number's digits come off the right with % 10 and / 10,
// gathered in reverse and appended back to front, the same workload as
// digits.kara.
package main

import "fmt"

func separateDigits(nums []int64) []int64 {
	out := []int64{}
	part := []int64{}
	for _, n := range nums {
		part = part[:0]
		m := n
		for m > 0 {
			part = append(part, m%10)
			m /= 10
		}
		for i := len(part) - 1; i >= 0; i-- {
			out = append(out, part[i])
		}
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func main() {
	n := int64(100000)
	seed := int64(2553)
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = place(&seed, 100000) + 1
	}
	check := int64(0)
	for p := int64(0); p < 300; p++ {
		for k := 0; k < 1000; k++ {
			at := place(&seed, n)
			nums[at] = place(&seed, 100000) + 1
		}
		answer := separateDigits(nums)
		length := int64(len(answer))
		for k := 0; k < 100; k++ {
			check = (check*11 + answer[place(&seed, length)]) % 1000000007
		}
		check = (check + length + p) % 1000000007
	}
	fmt.Printf("300 passes over %d numbers: checksum %d\n", n, check)
}
