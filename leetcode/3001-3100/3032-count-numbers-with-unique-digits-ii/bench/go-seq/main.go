// LeetCode #3032: Count Numbers With Unique Digits II -- the bench twin
// of unique.kara: every number from a to b taken apart digit by digit,
// each digit marked in a bit mask, and the number counted when no digit
// finds its bit already set.
package main

import "fmt"

func numberCount(a, b int64) int64 {
	var count int64
	for x := a; x <= b; x++ {
		var seen int64
		rest := x
		unique := true
		for rest > 0 {
			bit := int64(1) << (rest % 10)
			if seen&bit != 0 {
				unique = false
				break
			}
			seen |= bit
			rest /= 10
		}
		if unique {
			count++
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, rounds = 50000, int64(2)
	seed := int64(3032)
	as := make([]int64, count)
	bs := make([]int64, count)
	for c := 0; c < count; c++ {
		x := 1 + nextRandom(&seed)%1000
		y := 1 + nextRandom(&seed)%1000
		as[c], bs[c] = min(x, y), max(x, y)
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + numberCount(as[c], bs[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d ranges within 1 to 1000, %d rounds: checksum %d\n", count, rounds, check)
}
