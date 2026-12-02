package main

import "fmt"

func canSeePersonsCount(heights []int64) []int64 {
	n := len(heights)
	seen := make([]int64, n)
	stack := make([]int64, 0)
	for i := n - 1; i >= 0; i-- {
		for len(stack) > 0 && stack[len(stack)-1] <= heights[i] {
			stack = stack[:len(stack)-1]
			seen[i]++
		}
		if len(stack) > 0 {
			seen[i]++
		}
		stack = append(stack, heights[i])
	}
	return seen
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1944)
	queues := make([][]int64, 0, 10)
	for q := 0; q < 10; q++ {
		h := make([]int64, 100000)
		for i := range h {
			h[i] = int64(i + 1)
		}
		for i := int64(99999); i >= 1; i-- {
			a := nextRandom(&seed)
			b := nextRandom(&seed)
			j := (a*32768 + b) % (i + 1)
			h[i], h[j] = h[j], h[i]
		}
		queues = append(queues, h)
	}
	check := int64(0)
	for c := 0; c < 200; c++ {
		for _, s := range canSeePersonsCount(queues[check%10]) {
			check = (check*31 + s + 1) % 1000000007
		}
	}
	fmt.Printf("200 calls: checksum %d\n", check)
}
