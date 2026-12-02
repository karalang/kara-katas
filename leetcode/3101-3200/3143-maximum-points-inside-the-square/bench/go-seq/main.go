// LeetCode #3143 -- the ★ arm in Go: each letter's nearest radius
// max(|x|, |y|) kept, the least second radius is the limit, and the
// answer is the points strictly inside it.
package main

import (
	"fmt"
	"math"
)

func abs64(v int64) int64 {
	if v < 0 {
		return -v
	}
	return v
}

func radiusOf(p [2]int64) int64 {
	a, b := abs64(p[0]), abs64(p[1])
	if a > b {
		return a
	}
	return b
}

func maxPointsInsideSquare(points [][2]int64, s []byte) int64 {
	none := int64(math.MaxInt64)
	nearest := make([]int64, 26)
	for t := range nearest {
		nearest[t] = none
	}
	limit := none
	for i, point := range points {
		radius := radiusOf(point)
		tag := s[i] - 'a'
		if radius < nearest[tag] {
			limit = min(limit, nearest[tag])
			nearest[tag] = radius
		} else {
			limit = min(limit, radius)
		}
	}
	count := int64(0)
	for _, p := range points {
		if radiusOf(p) < limit {
			count++
		}
	}
	return count
}

var seed int64 = 3143

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func coordinate(limit int64) int64 {
	a := nextRandom()
	b := nextRandom()
	return (a*32768+b)%(2*limit+1) - limit
}

type tagged struct {
	points [][2]int64
	s      []byte
}

func main() {
	cases := []tagged{}
	for c := 0; c < 8; c++ {
		points := make([][2]int64, 0, 100000)
		s := make([]byte, 0, 100000)
		for i := 0; i < 100000; i++ {
			x := coordinate(1000000000)
			y := coordinate(1000000000)
			points = append(points, [2]int64{x, y})
			s = append(s, byte('a'+nextRandom()%26))
		}
		cases = append(cases, tagged{points, s})
	}
	check := int64(0)
	for r := 0; r < 8; r++ {
		for _, c := range cases {
			check = (check*31 + maxPointsInsideSquare(c.points, c.s)) % 1000000007
		}
	}
	fmt.Printf("8 cases of 100000 points, 8 rounds: checksum %d\n", check)
}
