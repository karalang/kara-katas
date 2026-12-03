// LeetCode #3273 -- the bench, in Go, the same as damage.kara: the
// enemies' indices sorted by damage per second of Bob's attacks,
// compared cross-multiplied, then each charged for the seconds that pass
// before it falls.
package main

import (
	"fmt"
	"sort"
)

func minDamage(power int64, damage, health []int64) int64 {
	n := len(damage)
	time := make([]int64, n)
	order := make([]int, n)
	for i := 0; i < n; i++ {
		time[i] = (health[i] + power - 1) / power
		order[i] = i
	}
	sort.SliceStable(order, func(x, y int) bool {
		a, b := order[x], order[y]
		return damage[a]*time[b] > damage[b]*time[a]
	})
	var elapsed, total int64
	for _, i := range order {
		elapsed += time[i]
		total += damage[i] * elapsed
	}
	return total
}

var seed int64 = 3273

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 100000 enemies, the constraints' most, damage and health from 1 to
	// 10^4, fought with 12 powers from 1 to 10^4, all drawn before any
	// is answered
	damage := make([]int64, 100000)
	for i := range damage {
		damage[i] = 1 + nextRandom()%10000
	}
	health := make([]int64, 100000)
	for i := range health {
		health[i] = 1 + nextRandom()%10000
	}
	powers := []int64{1, 2, 3, 5, 8, 13, 37, 100, 271, 1000, 4096, 10000}
	var total, check int64
	for _, power := range powers {
		answer := minDamage(power, damage, health)
		total += answer % 1000000007
		check = (check*31 + answer) % 1000000007
	}
	fmt.Printf("100000 enemies, 12 powers: damage sum mod p %d, checksum %d\n", total, check)
}
