// LeetCode #2651: Calculate Delayed Arrival Time -- the ★ arm in Go,
// benched: the hours added and the day's 24 taken off by a remainder,
// asked of every flight in a board, and the same workload as
// arrival.kara.
package main

import "fmt"

var seed int64 = 2651

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func findDelayedArrivalTime(arrival, delayed int64) int64 {
	return (arrival + delayed) % 24
}

func main() {
	const n = 1000000
	arrivals := make([]int64, n)
	delays := make([]int64, n)
	for i := 0; i < n; i++ {
		arrivals[i] = nextRandom()%23 + 1
		delays[i] = nextRandom()%24 + 1
	}
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		for k := 0; k < 100; k++ {
			hi := nextRandom()
			i := (hi*32768 + nextRandom()) % n
			delays[i] = nextRandom()%24 + 1
		}
		var total int64
		for i := 0; i < n; i++ {
			total += findDelayedArrivalTime(arrivals[i], delays[i])
		}
		check = (check*1009 + total + pass) % 1000000007
	}
	fmt.Printf("200 passes over 1000000 flights: checksum %d\n", check)
}
