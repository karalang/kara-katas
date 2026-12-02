// LeetCode #3160 -- the ★ arm in Go: two maps, each ball's colour and
// each colour's count of balls, a colour dropped when its count reaches
// 0, the distinct colours the second map's length.
package main

import "fmt"

func queryResults(limit int64, queries [][2]int64) []int64 {
	colourOf := map[int64]int64{}
	ballsOf := map[int64]int64{}
	answer := make([]int64, 0, len(queries))
	for _, q := range queries {
		ball, colour := q[0], q[1]
		if old, ok := colourOf[ball]; ok {
			left := ballsOf[old] - 1
			if left == 0 {
				delete(ballsOf, old)
			} else {
				ballsOf[old] = left
			}
		}
		colourOf[ball] = colour
		ballsOf[colour] = ballsOf[colour] + 1
		answer = append(answer, int64(len(ballsOf)))
	}
	return answer
}

var seed int64 = 3160

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(top int64) int64 {
	a := nextRandom()
	b := nextRandom()
	return (a*32768 + b) % top
}

func main() {
	balls := []int64{1000000001, 1000000001, 10, 100}
	colours := []int64{1000000000, 10, 1000000000, 100}
	limits := make([]int64, 4)
	cases := make([][][2]int64, 4)
	for c := range balls {
		limits[c] = balls[c] - 1
		qs := make([][2]int64, 100000)
		for k := range qs {
			b := draw(balls[c])
			col := 1 + draw(colours[c])
			qs[k] = [2]int64{b, col}
		}
		cases[c] = qs
	}
	var total, check int64
	for r := 0; r < 30; r++ {
		for c := range cases {
			for _, a := range queryResults(limits[c], cases[c]) {
				total += a
				check = (check*31 + a) % 1000000007
			}
		}
	}
	fmt.Printf("4 runs of 100000 queries, 30 rounds: %d in all, checksum %d\n", total, check)
}
