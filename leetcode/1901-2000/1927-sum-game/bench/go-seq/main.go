// LeetCode #1927: Sum Game -- bench: the ★ arm over 20 strings of 10^5
// characters built once, 1000 calls
package main

import (
	"fmt"
	"strings"
)

func sumGame(num string) bool {
	half := len(num) / 2
	sum := [2]int64{}
	marks := [2]int64{}
	for i := 0; i < len(num); i++ {
		side := 1
		if i < half {
			side = 0
		}
		if num[i] == '?' {
			marks[side]++
		} else {
			sum[side] += int64(num[i] - '0')
		}
	}
	return (marks[0]+marks[1])%2 == 1 || 2*(sum[0]-sum[1]) != 9*(marks[1]-marks[0])
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func gameOf(seed *int64) string {
	var b strings.Builder
	for i := 0; i < 100000; i++ {
		x := nextRandom(seed) % 15
		if x < 5 {
			b.WriteByte('?')
		} else {
			b.WriteByte(byte('0' + x - 5))
		}
	}
	return b.String()
}

func main() {
	seed := int64(1927)
	games := []string{}
	for t := 0; t < 20; t++ {
		games = append(games, gameOf(&seed))
	}
	check := int64(0)
	for i := int64(0); i < 1000; i++ {
		wins := sumGame(games[(check+i)%20])
		w := int64(2)
		if wins {
			w = 1
		}
		check = (check*31 + w) % 1000000007
	}
	fmt.Printf("1000 calls: checksum %d\n", check)
}
