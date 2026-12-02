// LeetCode #2933: High-Access Employees -- the bench's Go mirror (see
// ../access.kara).
package main

import (
	"fmt"
	"slices"
	"strconv"
)

var seed int64 = 2933

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func findHighAccessEmployees(accessTimes [][2]string) []string {
	byName := map[string][]int64{}
	for _, entry := range accessTimes {
		hours, _ := strconv.ParseInt(entry[1][0:2], 10, 64)
		minutes, _ := strconv.ParseInt(entry[1][2:4], 10, 64)
		byName[entry[0]] = append(byName[entry[0]], hours*60+minutes)
	}
	var high []string
	for name, times := range byName {
		slices.Sort(times)
		for i := 2; i < len(times); i++ {
			if times[i]-times[i-2] < 60 {
				high = append(high, name)
				break
			}
		}
	}
	return high
}

func main() {
	const count, rounds = 20000, 5
	logs := make([][][2]string, count)
	for c := 0; c < count; c++ {
		names := make([]string, 10)
		for k := range names {
			length := 1 + nextRandom()%10
			b := make([]byte, length)
			for i := range b {
				b[i] = byte('a' + nextRandom()%26)
			}
			names[k] = string(b)
		}
		span := int64(60)
		if c%2 == 0 {
			span = 1440
		}
		start := nextRandom() % (1440 - span + 1)
		log := make([][2]string, 100)
		for r := range log {
			minute := start + nextRandom()%span
			who := names[nextRandom()%10]
			log[r] = [2]string{who, fmt.Sprintf("%02d%02d", minute/60, minute%60)}
		}
		logs[c] = log
	}
	var found, check int64
	for round := int64(0); round < rounds; round++ {
		for _, log := range logs {
			high := findHighAccessEmployees(log)
			found += int64(len(high))
			var lettersIn int64
			for _, h := range high {
				lettersIn += int64(len(h))
			}
			check = (check*31 + lettersIn + round) % 1000000007
		}
	}
	fmt.Printf("%d logs of 100, %d rounds: %d names found, checksum %d\n", count, rounds, found, check)
}
