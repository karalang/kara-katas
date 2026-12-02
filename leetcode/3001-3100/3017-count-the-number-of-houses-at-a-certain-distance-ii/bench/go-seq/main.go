// LeetCode #3017: Count the Number of Houses at a Certain Distance II --
// the bench twin of houses.kara: the street as a cycle of the houses x to
// y with a tail off each end, and from each house a few runs of
// distances added at once to a difference array.
package main

import "fmt"

func add(diff []int64, lo, hi, times int64) {
	if lo <= hi {
		diff[lo] += times
		diff[hi+1] -= times
	}
}

func cycleFrom(diff []int64, p, l int64) {
	// the l houses of the cycle, seen from p streets before one of them
	if p > 0 {
		add(diff, p, p, 1)
	}
	add(diff, p+1, p+(l-1)/2, 2)
	if l%2 == 0 {
		add(diff, p+l/2, p+l/2, 1)
	}
}

func countOfPairs(n, x0, y0 int64) []int64 {
	x, y := min(x0, y0), max(x0, y0)
	l := y - x + 1
	a, b := x-1, n-y
	chord := min(y-x, 1)
	diff := make([]int64, n+2)
	for i := int64(1); i <= n; i++ {
		if i < x {
			p := x - i
			add(diff, 1, i-1, 1)
			add(diff, 1, p-1, 1)
			cycleFrom(diff, p, l)
			add(diff, p+chord+1, p+chord+b, 1)
		} else if i > y {
			p := i - y
			add(diff, 1, n-i, 1)
			add(diff, 1, p-1, 1)
			cycleFrom(diff, p, l)
			add(diff, p+chord+1, p+chord+a, 1)
		} else {
			cycleFrom(diff, 0, l)
			toX := min(i-x, l-(i-x))
			toY := min(y-i, l-(y-i))
			add(diff, toX+1, toX+a, 1)
			add(diff, toY+1, toY+b, 1)
		}
	}
	result := make([]int64, n)
	var run int64
	for k := int64(1); k <= n; k++ {
		run += diff[k]
		result[k-1] = run
	}
	return result
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 20, int64(100000), int64(3)
	seed := int64(3017)
	xs := make([]int64, count)
	ys := make([]int64, count)
	for c := 0; c < count; c++ {
		xs[c] = 1 + nextRandom(&seed)%n
		ys[c] = 1 + nextRandom(&seed)%n
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			for _, v := range countOfPairs(n, xs[c], ys[c]) {
				check = (check*31 + v + round) % 1000000007
			}
		}
	}
	fmt.Printf("%d streets of %d houses, %d rounds: checksum %d\n", count, n, rounds, check)
}
