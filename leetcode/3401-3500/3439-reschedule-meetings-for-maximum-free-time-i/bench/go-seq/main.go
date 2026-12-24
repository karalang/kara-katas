// LeetCode #3439 bench -- Go: the star arm (gaps
// plus a sliding window) on 200 queries from the
// LCG, each with 20000 meetings: one draw per
// meeting gives a gap of r mod 6 and a duration of
// 1 + (r / 6) mod 5, then a trailing gap and k in
// 1..n. The checksum folds in each answer.
// Generation is inside the timed region.
package main

import "fmt"

func rescheduleMeetingsForMaximumFreeTimeI(eventTime, k int64, startTime, endTime []int64) int64 {
	gaps := make([]int64, 0, len(startTime)+1)
	var prevEnd int64
	for i := range startTime {
		gaps = append(gaps, startTime[i]-prevEnd)
		prevEnd = endTime[i]
	}
	gaps = append(gaps, eventTime-prevEnd)
	width := k
	if width < 0 {
		width = 0
	}
	if width > int64(len(startTime)) {
		width = int64(len(startTime))
	}
	width++
	var window int64
	for i := int64(0); i < width; i++ {
		window += gaps[i]
	}
	best := window
	for i := width; i < int64(len(gaps)); i++ {
		window += gaps[i] - gaps[i-width]
		if window > best {
			best = window
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3439
	var check int64
	for q := 0; q < 200; q++ {
		startTime := make([]int64, 0, 20000)
		endTime := make([]int64, 0, 20000)
		var at int64
		for i := 0; i < 20000; i++ {
			r := nextRandom(&seed)
			at += r % 6
			startTime = append(startTime, at)
			at += 1 + (r/6)%5
			endTime = append(endTime, at)
		}
		eventTime := at + nextRandom(&seed)%6
		k := 1 + nextRandom(&seed)%20000
		got := rescheduleMeetingsForMaximumFreeTimeI(eventTime, k, startTime, endTime)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 queries: checksum %d\n", check)
}
