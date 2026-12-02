// LeetCode #2977: Minimum Cost to Convert String II -- the bench twin of
// convert.kara: the rules' words numbered in a map, Floyd-Warshall
// between them, and a DP over the source's prefixes.
package main

import (
	"fmt"
	"math"
	"slices"
	"strings"
)

func minimumCost(source, target string, original, changed []string, cost []int64) int64 {
	far := int64(math.MaxInt64 / 4)
	id := map[string]int{}
	for _, list := range [][]string{original, changed} {
		for _, w := range list {
			if _, ok := id[w]; !ok {
				id[w] = len(id)
			}
		}
	}
	w := len(id)
	dist := make([][]int64, w)
	for x := range dist {
		dist[x] = make([]int64, w)
		for y := range dist[x] {
			dist[x][y] = far
		}
		dist[x][x] = 0
	}
	for i := range cost {
		x, y := id[original[i]], id[changed[i]]
		dist[x][y] = min(dist[x][y], cost[i])
	}
	for k := 0; k < w; k++ {
		for x := 0; x < w; x++ {
			for y := 0; y < w; y++ {
				if dist[x][k]+dist[k][y] < dist[x][y] {
					dist[x][y] = dist[x][k] + dist[k][y]
				}
			}
		}
	}
	lengths := []int{}
	for _, s := range original {
		lengths = append(lengths, len(s))
	}
	slices.Sort(lengths)
	lengths = slices.Compact(lengths)
	n := len(source)
	best := make([]int64, n+1)
	for i := range best {
		best[i] = far
	}
	best[0] = 0
	for i := 0; i < n; i++ {
		if best[i] == far {
			continue
		}
		if source[i] == target[i] {
			best[i+1] = min(best[i+1], best[i])
		}
		for _, l := range lengths {
			if i+l > n {
				break
			}
			x, okx := id[source[i:i+l]]
			y, oky := id[target[i:i+l]]
			if okx && oky {
				step := dist[x][y]
				if step < far {
					best[i+l] = min(best[i+l], best[i]+step)
				}
			}
		}
	}
	if best[n] == far {
		return -1
	}
	return best[n]
}

var seed int64 = 2977

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func word(n, alphabet int64) string {
	b := make([]byte, n)
	for i := range b {
		b[i] = byte('a' + nextRandom()%alphabet)
	}
	return string(b)
}

type tcase struct {
	source, target    string
	original, changed []string
	cost              []int64
}

func makeCase(n, alphabet, rules, wide, top int64) tcase {
	c := tcase{}
	for int64(len(c.original)) < rules {
		l := 1 + nextRandom()%wide
		x := word(l, alphabet)
		y := word(l, alphabet)
		if x != y {
			c.original = append(c.original, x)
			c.changed = append(c.changed, y)
			hi := nextRandom() * 32768
			c.cost = append(c.cost, 1+(hi+nextRandom())%top)
		}
	}
	c.source = word(n, alphabet)
	var t strings.Builder
	at := int64(0)
	for at < n {
		l := min(1+nextRandom()%wide, n-at)
		if nextRandom()%2 == 0 {
			t.WriteString(c.source[at : at+l])
		} else {
			t.WriteString(word(l, alphabet))
		}
		at += l
	}
	c.target = t.String()
	return c
}

func main() {
	count, rounds := 1000, int64(3)
	cases := []tcase{}
	for i := 0; i < count; i++ {
		cases = append(cases, makeCase(1000, 2, 100, 4, 1000000))
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, c := range cases {
			check = (check*31 + minimumCost(c.source, c.target, c.original, c.changed, c.cost)%1000000007 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of 1000 letters and 100 rules, %d rounds: checksum %d\n", count, rounds, check)
}
