// LeetCode #2976: Minimum Cost to Convert String I -- the bench twin of
// convert.kara: Floyd-Warshall on the 26 letters, then the cheapest
// change summed over the places where the words differ.
package main

import (
	"fmt"
	"math"
)

func minimumCost(source, target string, original, changed []rune, cost []int64) int64 {
	far := int64(math.MaxInt64 / 4)
	dist := make([][]int64, 26)
	for x := range dist {
		dist[x] = make([]int64, 26)
		for y := range dist[x] {
			dist[x][y] = far
		}
		dist[x][x] = 0
	}
	for i := range cost {
		from := original[i] - 'a'
		to := changed[i] - 'a'
		dist[from][to] = min(dist[from][to], cost[i])
	}
	for k := 0; k < 26; k++ {
		for x := 0; x < 26; x++ {
			for y := 0; y < 26; y++ {
				if dist[x][k]+dist[k][y] < dist[x][y] {
					dist[x][y] = dist[x][k] + dist[k][y]
				}
			}
		}
	}
	total := int64(0)
	for p := 0; p < len(source); p++ {
		step := dist[source[p]-'a'][target[p]-'a']
		if step == far {
			return -1
		}
		total += step
	}
	return total
}

var seed int64 = 2976

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func letter(k int64) byte { return byte('a' + k) }

type tcase struct {
	source, target    string
	original, changed []rune
	cost              []int64
}

func makeCase(n, alphabet, rules, top int64) tcase {
	s := make([]byte, n)
	for i := range s {
		s[i] = letter(nextRandom() % alphabet)
	}
	t := make([]byte, n)
	for i := range t {
		t[i] = letter(nextRandom() % alphabet)
	}
	c := tcase{source: string(s), target: string(t)}
	for r := int64(0); r < rules; r++ {
		from := nextRandom() % alphabet
		to := (from + 1 + nextRandom()%(alphabet-1)) % alphabet
		c.original = append(c.original, rune(letter(from)))
		c.changed = append(c.changed, rune(letter(to)))
		wide := nextRandom() * 32768
		c.cost = append(c.cost, 1+(wide+nextRandom())%top)
	}
	return c
}

func main() {
	count, rounds := 100, int64(3)
	cases := []tcase{}
	for i := 0; i < count; i++ {
		cases = append(cases, makeCase(100000, 26, 2000, 1000000))
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, c := range cases {
			check = (check*31 + minimumCost(c.source, c.target, c.original, c.changed, c.cost)%1000000007 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of 100000 letters and 2000 rules, %d rounds: checksum %d\n", count, rounds, check)
}
