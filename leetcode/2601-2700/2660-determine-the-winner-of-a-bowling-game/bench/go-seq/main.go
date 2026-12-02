// LeetCode #2660: Determine the Winner of a Bowling Game -- the ★ arm in
// Go, benched: each turn doubled when either of the player's two turns
// before it was a strike, the totals compared, and the same workload as
// bowling.kara.
package main

import "fmt"

var seed int64 = 2660

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func place(n int64) int64 {
	a := nextRandom()
	b := nextRandom()
	return (a*32768 + b) % n
}

func pins() int64 {
	if nextRandom()%10 < 3 {
		return 10
	}
	return nextRandom() % 10
}

func score(p []int64) int64 {
	var total int64
	for i := range p {
		doubled := (i >= 1 && p[i-1] == 10) || (i >= 2 && p[i-2] == 10)
		if doubled {
			total += 2 * p[i]
		} else {
			total += p[i]
		}
	}
	return total
}

func isWinner(p1, p2 []int64) int64 {
	a := score(p1)
	b := score(p2)
	if a > b {
		return 1
	}
	if b > a {
		return 2
	}
	return 0
}

func main() {
	const n = 200000
	one := make([]int64, n)
	for i := range one {
		one[i] = pins()
	}
	two := make([]int64, n)
	copy(two, one)
	var check int64
	for pass := int64(0); pass < 150; pass++ {
		for k := 0; k < 10; k++ {
			i := place(n)
			one[i] = pins()
			j := place(n)
			two[j] = pins()
		}
		answer := isWinner(one, two)
		check = (check*1009 + answer + pass) % 1000000007
	}
	fmt.Printf("150 passes over two games of 200000 turns: checksum %d\n", check)
}
