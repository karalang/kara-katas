// LeetCode #2960: Count Tested Devices After Test Operations -- Go
// mirror of tested.kara (★): a running count, each device tested when
// its battery is above the number tested before it.
package main

import "fmt"

func countTestedDevices(battery []int64) int64 {
	var tested int64
	for _, b := range battery {
		if b > tested {
			tested++
		}
	}
	return tested
}

var seed int64 = 2960

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 100000, 3
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 100)
		for i := range cases[c] {
			cases[c][i] = nextRandom() % 101
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, b := range cases {
			check = (check*31 + countTestedDevices(b) + round) % 1000000007
		}
	}
	fmt.Printf("%d rows of 100 devices, %d rounds: checksum %d\n", count, rounds, check)
}
