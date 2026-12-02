// LeetCode #1854: Maximum Population Year -- the bench in Go: the ★ arm
// over 3 * 10^5 calls on 1000 lists of 100 people, built once, each born
// from 1950 to 2049 and dying one to 100 years after, up to 2050, each
// call's list drawn from the checksum so far. Each call is handed a slice
// of the list, not a copy.
package main

import "fmt"

func maximumPopulation(logs [][]int64) int64 {
	var change [101]int64
	for _, log := range logs {
		change[log[0]-1950]++
		change[log[1]-1950]--
	}
	alive, most, year := int64(0), int64(0), int64(1950)
	for i := int64(0); i < 101; i++ {
		alive += change[i]
		if alive > most {
			most = alive
			year = 1950 + i
		}
	}
	return year
}

var seed int64 = 1854

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][][]int64, 1000)
	for l := range lists {
		logs := make([][]int64, 100)
		for i := range logs {
			born := 1950 + nextRandom()%100
			died := born + 1 + nextRandom()%100
			if died > 2050 {
				died = 2050
			}
			logs[i] = []int64{born, died}
		}
		lists[l] = logs
	}
	check := int64(0)
	for call := int64(0); call < 300000; call++ {
		check = (check*31 + maximumPopulation(lists[(check*7+call)%1000])) % 1000000007
	}
	fmt.Printf("300000 calls: checksum %d\n", check)
}
