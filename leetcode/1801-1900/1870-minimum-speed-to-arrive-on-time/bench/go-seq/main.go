// LeetCode #1870: Minimum Speed to Arrive on Time -- the bench in Go: the
// same ★ algorithm and workload as min_speed_on_time.kara.
package main

import "fmt"

var seed int64 = 1870

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func hoursAt(dist []int64, speed int64) float64 {
	n := len(dist)
	var whole int64
	for _, d := range dist[:n-1] {
		whole += (d + speed - 1) / speed
	}
	return float64(whole) + float64(dist[n-1])/float64(speed)
}

func minSpeedOnTime(dist []int64, hour float64) int64 {
	var lo, hi int64 = 1, 10000000
	if hoursAt(dist, hi) > hour {
		return -1
	}
	for lo < hi {
		mid := (lo + hi) / 2
		if hoursAt(dist, mid) <= hour {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return lo
}

func main() {
	lists := make([][]int64, 200)
	for k := range lists {
		lists[k] = make([]int64, 1000)
		for i := range lists[k] {
			lists[k][i] = 1 + nextRandom()%100000
		}
	}
	var check int64
	for call := int64(0); call < 10000; call++ {
		r := check*7 + call
		hundredths := 99901 + r%200000
		speed := minSpeedOnTime(lists[r%200], float64(hundredths)/100.0)
		check = (check*31 + speed + 1) % 1000000007
	}
	fmt.Printf("10000 calls: checksum %d\n", check)
}
