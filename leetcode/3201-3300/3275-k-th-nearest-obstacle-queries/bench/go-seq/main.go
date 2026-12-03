// LeetCode #3275 -- the bench, in Go, the same as obstacles.kara: a
// binary max-heap holding the k nearest distances so far; once there
// are k, the largest held is the k-th nearest.
package main

import "fmt"

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func push(heap []int64, value int64) []int64 {
	heap = append(heap, value)
	at := len(heap) - 1
	for at > 0 {
		up := (at - 1) / 2
		if heap[up] >= heap[at] {
			break
		}
		heap[up], heap[at] = heap[at], heap[up]
		at = up
	}
	return heap
}

func pop(heap []int64) []int64 {
	last := len(heap) - 1
	heap[0] = heap[last]
	heap = heap[:last]
	at := 0
	for {
		l, r, best := 2*at+1, 2*at+2, at
		if l < len(heap) && heap[l] > heap[best] {
			best = l
		}
		if r < len(heap) && heap[r] > heap[best] {
			best = r
		}
		if best == at {
			break
		}
		heap[at], heap[best] = heap[best], heap[at]
		at = best
	}
	return heap
}

func resultsArray(queries [][2]int64, k int) []int64 {
	nearest := make([]int64, 0)
	results := make([]int64, 0)
	for _, q := range queries {
		nearest = push(nearest, abs(q[0])+abs(q[1]))
		if len(nearest) > k {
			nearest = pop(nearest)
		}
		if len(nearest) == k {
			results = append(results, nearest[0])
		} else {
			results = append(results, -1)
		}
	}
	return results
}

var seed int64 = 3275

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 200000 obstacles, the constraints' most, coordinates from -10^9 to
	// 10^9, queried with k = 1, 10, 100, 1000, 10^4 and 10^5, 6 rounds,
	// all drawn before any is answered
	queries := make([][2]int64, 0)
	for i := 0; i < 200000; i++ {
		a := nextRandom()
		b := nextRandom()
		x := (a*32768+b)%2000000001 - 1000000000
		a = nextRandom()
		b = nextRandom()
		y := (a*32768+b)%2000000001 - 1000000000
		queries = append(queries, [2]int64{x, y})
	}
	var total, check int64
	for round := 0; round < 6; round++ {
		for _, k := range []int{1, 10, 100, 1000, 10000, 100000} {
			for _, r := range resultsArray(queries, k) {
				total += r
				check = (check*31 + r + 1) % 1000000007
			}
		}
	}
	fmt.Printf("200000 obstacles, 6 values of k, 6 rounds: result sum %d, checksum %d\n", total, check)
}
