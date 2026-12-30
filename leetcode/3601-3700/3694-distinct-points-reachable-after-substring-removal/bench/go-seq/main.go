// Bench for LeetCode #3694: the star arm on
// 200 cases generated in the loop. The LCG
// seeded 3694 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is a
// string of 10000 moves, each letter
// "UDLR"[draw % 4] after one LCG step, followed
// by one more draw giving k uniform in
// 1..10000, so about 5000 windows slide per
// case and the distinct final points run from
// 19 to 2467, about 1279 on average. Each case
// sums the total displacement and the first
// window, then slides the window, inserting
// total minus window into a set of points;
// generation is inside the timed region for
// every implementation. The sink folds each
// result as fold(check, result), where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "200 cases:
// checksum N".
//

package main

import "fmt"

type point struct {
	x int64
	y int64
}

func delta(c rune) (int64, int64) {
	switch c {
	case 'U':
		return 0, 1
	case 'D':
		return 0, -1
	case 'L':
		return -1, 0
	case 'R':
		return 1, 0
	default:
		return 0, 0
	}
}

func distinctPoints(s string, k int64) int64 {
	cs := []rune(s)
	n := int64(len(cs))
	if k < 1 || k > n {
		return 0
	}
	var totalX, totalY int64
	for _, c := range cs {
		dx, dy := delta(c)
		totalX += dx
		totalY += dy
	}
	var winX, winY int64
	for i := int64(0); i < k; i++ {
		dx, dy := delta(cs[i])
		winX += dx
		winY += dy
	}
	seen := make(map[point]bool)
	seen[point{totalX - winX,
		totalY - winY}] = true
	for start := int64(1); start < n-k+1; start++ {
		outX, outY := delta(cs[start-1])
		inX, inY := delta(cs[start+k-1])
		winX += inX - outX
		winY += inY - outY
		seen[point{totalX - winX,
			totalY - winY}] = true
	}
	return int64(len(seen))
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	alphabet := []rune{'U', 'D', 'L', 'R'}
	state := int64(3694)
	var check int64
	for c := 0; c < 200; c++ {
		cs := make([]rune, 0, 10000)
		for i := 0; i < 10000; i++ {
			cs = append(cs,
				alphabet[nextRandom(&state)%4])
		}
		k := 1 + nextRandom(&state)%10000
		check = fold(check,
			distinctPoints(string(cs), k))
	}
	fmt.Printf("200 cases: checksum %d\n",
		check)
}
