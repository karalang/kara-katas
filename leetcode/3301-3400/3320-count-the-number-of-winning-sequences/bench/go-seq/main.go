// LeetCode #3320 -- the bench in Go, the ★ arm: a table by Bob's last
// creature and his lead over Alice, offset by n; each round every state
// passes to the two creatures Bob may play next; at the end the states
// with a lead above 0 are summed, modulo 10^9 + 7. 5 games of 1000
// rounds.
package main

import (
	"fmt"
	"strings"
)

func creature(c byte) int64 {
	switch c {
	case 'F':
		return 0
	case 'W':
		return 1
	}
	return 2
}

func point(bob, alice int64) int64 {
	if bob == alice {
		return 0
	}
	if bob == (alice+1)%3 {
		return 1
	}
	return -1
}

func countWinningSequences(s string) int64 {
	const modulus = 1000000007
	n := int64(len(s))
	alice := make([]int64, n)
	for i := range alice {
		alice[i] = creature(s[i])
	}
	width := 2*n + 1
	var ways [3][]int64
	for b := range ways {
		ways[b] = make([]int64, width)
	}
	for b := int64(0); b < 3; b++ {
		ways[b][n+point(b, alice[0])] = 1
	}
	for i := int64(1); i < n; i++ {
		var next [3][]int64
		for b := range next {
			next[b] = make([]int64, width)
		}
		for last := int64(0); last < 3; last++ {
			for lead := int64(0); lead < width; lead++ {
				w := ways[last][lead]
				if w == 0 {
					continue
				}
				for b := int64(0); b < 3; b++ {
					if b != last {
						to := lead + point(b, alice[i])
						next[b][to] = (next[b][to] + w) % modulus
					}
				}
			}
		}
		ways = next
	}
	var total int64
	for b := 0; b < 3; b++ {
		for lead := n + 1; lead < width; lead++ {
			total = (total + ways[b][lead]) % modulus
		}
	}
	return total
}

var seed int64 = 3320

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomRounds(n int) string {
	letters := []string{"F", "W", "E"}
	var b strings.Builder
	for i := 0; i < n; i++ {
		b.WriteString(letters[nextRandom()%3])
	}
	return b.String()
}

func main() {
	// 5 games of 1000 rounds, the constraints' most, drawn at random, all
	// before any is answered
	var games []string
	for i := 0; i < 5; i++ {
		games = append(games, randomRounds(1000))
	}
	var total, check int64
	for _, s := range games {
		ways := countWinningSequences(s)
		total += ways
		check = (check*31 + ways) % 1000000007
	}
	fmt.Printf("%d games of 1000 rounds: sum %d, checksum %d\n", len(games), total, check)
}
