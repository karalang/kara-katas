// LeetCode #3361 -- the bench in Go, the ★ arm: prefix sums of the costs
// over the alphabet laid out twice, each letter taking the cheaper way
// round.
package main

import "fmt"

func shiftDistance(s, t []byte, nextCost, previousCost []int64) int64 {
	var forward, backward [53]int64
	for i := 0; i < 52; i++ {
		forward[i+1] = forward[i] + nextCost[i%26]
		backward[i+1] = backward[i] + previousCost[i%26]
	}
	var total int64
	for i := range s {
		x := int(s[i] - 'a')
		y := int(t[i] - 'a')
		ui := y
		if y < x {
			ui = y + 26
		}
		di := x + 1
		if x < y {
			di = x + 27
		}
		total += min(forward[ui]-forward[x], backward[di]-backward[y+1])
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// two strings of 10^5 random letters, the constraints' most, and two
	// rows of costs to 10^9, drawn once; then 240 rounds, the r-th with
	// the costs moved r letters on
	seed := int64(3361)
	const n = 100000
	s := make([]byte, n)
	for i := range s {
		s[i] = byte('a' + nextRandom(&seed)%26)
	}
	t := make([]byte, n)
	for i := range t {
		t[i] = byte('a' + nextRandom(&seed)%26)
	}
	nextCost := make([]int64, 26)
	for j := range nextCost {
		hi := nextRandom(&seed)
		nextCost[j] = (hi*32768 + nextRandom(&seed)) % 1000000001
	}
	previousCost := make([]int64, 26)
	for j := range previousCost {
		hi := nextRandom(&seed)
		previousCost[j] = (hi*32768 + nextRandom(&seed)) % 1000000001
	}
	var total, check int64
	for r := 0; r < 240; r++ {
		nexts := make([]int64, 26)
		previous := make([]int64, 26)
		for j := 0; j < 26; j++ {
			nexts[j] = nextCost[(j+r)%26]
			previous[j] = previousCost[(j+r)%26]
		}
		got := shiftDistance(s, t, nexts, previous)
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("240 rounds over 100000 letters: sum %d, checksum %d\n", total, check)
}
