// LeetCode #1953 bench: ten lists of 10^5 projects built once, five of
// random sizes up to 10^9 and five of sizes up to 100 with one of 10^9
// among them, then 1000 calls of the ★ arm, each on the list the checksum
// so far picks.
package main

import "fmt"

// only the largest project can strand milestones
func numberOfWeeks(milestones []int64) int64 {
	var total, largest int64
	for _, m := range milestones {
		total += m
		if m > largest {
			largest = m
		}
	}
	rest := total - largest
	if largest <= rest+1 {
		return total
	}
	return 2*rest + 1
}

var seed int64 = 1953

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 10)
	for k := range lists {
		top := int64(100)
		if k%2 == 0 {
			top = 1000000000
		}
		m := make([]int64, 100000)
		for i := range m {
			a := nextRandom()
			b := nextRandom()
			m[i] = 1 + (a*32768+b)%top
		}
		if k%2 == 1 {
			m[k*1000] = 1000000000
		}
		lists[k] = m
	}
	var check int64
	for c := 0; c < 1000; c++ {
		check = (check*31 + numberOfWeeks(lists[check%10])) % 1000000007
	}
	fmt.Printf("1000 calls: checksum %d\n", check)
}
