// LeetCode #3296 -- the bench, in Go, the same as seconds.kara: within T
// seconds a worker with time t lowers the mountain by (isqrt(8 T / t +
// 1) - 1) / 2, and the fewest seconds is the smallest T whose total
// reaches the height, by binary search on T.
package main

import (
	"fmt"
	"math"
)

func isqrt(v int64) int64 {
	r := int64(math.Sqrt(float64(v)))
	for r*r > v {
		r--
	}
	for (r+1)*(r+1) <= v {
		r++
	}
	return r
}

func minNumberOfSeconds(mountainHeight int64, workerTimes []int64) int64 {
	fastest := workerTimes[0]
	for _, t := range workerTimes {
		fastest = min(fastest, t)
	}
	low, high := int64(1), fastest*mountainHeight*(mountainHeight+1)/2
	for low < high {
		middle := low + (high-low)/2
		var lowered int64
		for _, t := range workerTimes {
			lowered += (isqrt(8*(middle/t)+1) - 1) / 2
			if lowered >= mountainHeight {
				break
			}
		}
		if lowered >= mountainHeight {
			high = middle
		} else {
			low = middle + 1
		}
	}
	return low
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 140 cases of a mountain of 100000 and 10000 workers, the
	// constraints' most, with times up to 10^6, all drawn before any is
	// answered
	seed = 3296
	cases := make([][]int64, 0, 140)
	for c := 0; c < 140; c++ {
		times := make([]int64, 10000)
		for i := range times {
			times[i] = 1 + (nextRandom()*32768+nextRandom())%1000000
		}
		cases = append(cases, times)
	}
	var total, check int64
	for _, times := range cases {
		seconds := minNumberOfSeconds(100000, times)
		total += seconds
		check = (check*31 + seconds) % 1000000007
	}
	fmt.Printf("140 cases of 10000 workers: second sum %d, checksum %d\n", total, check)
}
