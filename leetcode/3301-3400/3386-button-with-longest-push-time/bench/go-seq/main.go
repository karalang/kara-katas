// LeetCode #3386 bench -- mirrors button.kara: one walk over the events,
// each press's time the gap since the press before, the longest kept with
// its button, a tie going to the smaller index.
package main

import "fmt"

func buttonWithLongestTime(events [][]int64) int64 {
	bestIndex := events[0][0]
	bestTime := events[0][1]
	for i := 1; i < len(events); i++ {
		index, took := events[i][0], events[i][1]-events[i-1][1]
		if took > bestTime || (took == bestTime && index < bestIndex) {
			bestIndex = index
			bestTime = took
		}
	}
	return bestIndex
}

// ---- the bench --------------------------------------------------------

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 1000 events, the constraints' most, buttons up to 10^5 and gaps of 1
	// to 100, drawn once; then 60000 rounds, the r-th giving one press a
	// new button and a new time between its neighbours, and answering
	seed := int64(3386)
	n := int64(1000)
	events := [][]int64{}
	time := int64(0)
	for k := int64(0); k < n; k++ {
		time += 1 + nextRandom(&seed)%100
		events = append(events, []int64{1 + nextRandom(&seed)%100000, time})
	}
	var total, check int64
	for r := int64(0); r < 60000; r++ {
		i := 1 + r*7919%(n-2)
		events[i][0] = 1 + nextRandom(&seed)%100000
		low, high := events[i-1][1], events[i+1][1]
		if high-low > 1 {
			events[i][1] = low + 1 + nextRandom(&seed)%(high-low-1)
		}
		got := buttonWithLongestTime(events)
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("60000 rounds over 1000 events: sum %d, checksum %d\n", total, check)
}
