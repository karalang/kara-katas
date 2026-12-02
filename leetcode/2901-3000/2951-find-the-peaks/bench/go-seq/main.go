// LeetCode #2951: Find the Peaks -- Go mirror of peaks.kara (★): every
// inner index checked against its two neighbours.
package main

import "fmt"

func findPeaks(mountain []int64) []int64 {
	var peaks []int64
	for i := 1; i < len(mountain)-1; i++ {
		if mountain[i] > mountain[i-1] && mountain[i] > mountain[i+1] {
			peaks = append(peaks, int64(i))
		}
	}
	return peaks
}

var seed int64 = 2951

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 100000, 5
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 100)
		for k := range cases[c] {
			cases[c][k] = 1 + nextRandom()%100
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, m := range cases {
			peaks := findPeaks(m)
			check = (check*31 + int64(len(peaks)) + round) % 1000000007
			if len(peaks) > 0 {
				check = (check*31 + peaks[len(peaks)-1]) % 1000000007
			}
		}
	}
	fmt.Printf("%d ranges of 100 heights, %d rounds: checksum %d\n", count, rounds, check)
}
