// LeetCode #1997: First Day Where You Have Been in All the Rooms -- bench,
// the ★ arm in Go
package main

import "fmt"

const mod = 1_000_000_007

func firstDayBeenInAllRooms(nextVisit []int64) int64 {
	n := len(nextVisit)
	first := make([]int64, n)
	for i := 0; i < n-1; i++ {
		first[i+1] = (2*first[i] - first[nextVisit[i]] + 2 + mod) % mod
	}
	return first[n-1]
}

var seed int64 = 1997

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 10)
	for t := range lists {
		lists[t] = make([]int64, 100000)
		for i := range lists[t] {
			lists[t][i] = nextRandom() % int64(i+1)
		}
	}
	var check int64
	for r := 0; r < 150; r++ {
		check = (check*31 + firstDayBeenInAllRooms(lists[check%10])) % 1000000007
	}
	fmt.Printf("150 calls: checksum %d\n", check)
}
