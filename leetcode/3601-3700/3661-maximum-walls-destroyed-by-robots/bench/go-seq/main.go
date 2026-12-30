// Bench for LeetCode #3661: the star arm
// on 48 cases generated in the loop. Each
// case has 10000 robots and 10000 walls.
// Positions are a modular permutation of
// 1..999983 (999983 is prime): robot i
// stands at 1 + (i * 104729 +
// robot_offset) % 999983 and wall j at 1
// + (j * 99991 + wall_offset) % 999983,
// the offsets drawn from the LCG seeded
// 3661 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across cases, so
// both arrays arrive unsorted and the
// sorts are real work. Each distance is 1
// + draw % 250, drawn between the two
// offsets; sorted neighbours stand about
// 100 apart, so a bullet reaches across
// roughly two gaps and the direction
// choices genuinely trade off. Answers
// run from 8957 to 9117 of the 10000
// walls. The work is the two sorts, then
// the forward program's binary-search
// interval counts, on top of the same
// generation loop every implementation
// runs. Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + ans) % 1000000007 and
// prints "48 cases: checksum N".

package main

import (
	"fmt"
	"sort"
)

type pair struct {
	pos  int64
	dist int64
}

func countInRange(walls []int64, lo int64,
	hi int64) int64 {
	if lo > hi {
		return 0
	}
	r := sort.Search(len(walls),
		func(i int) bool { return walls[i] > hi })
	l := sort.Search(len(walls),
		func(i int) bool { return walls[i] >= lo })
	return int64(r - l)
}

func maxWalls(robots []int64,
	distance []int64, walls []int64) int64 {
	if len(robots) != len(distance) ||
		len(robots) == 0 || len(walls) == 0 {
		return 0
	}
	pairs := make([]pair, len(robots))
	for i := range robots {
		d := distance[i]
		if d < 0 {
			d = 0
		}
		pairs[i] = pair{robots[i], d}
	}
	sort.Slice(pairs, func(i int, j int) bool {
		return pairs[i].pos < pairs[j].pos
	})
	sortedWalls := make([]int64, len(walls))
	copy(sortedWalls, walls)
	sort.Slice(sortedWalls,
		func(i int, j int) bool {
			return sortedWalls[i] < sortedWalls[j]
		})
	n := len(pairs)
	firstPos := pairs[0].pos
	firstDist := pairs[0].dist
	firstRightHi := firstPos + firstDist
	if n > 1 && firstRightHi > pairs[1].pos-1 {
		firstRightHi = pairs[1].pos - 1
	}
	dpLeft := countInRange(sortedWalls,
		firstPos-firstDist, firstPos)
	dpRight := countInRange(sortedWalls,
		firstPos, firstRightHi)
	for i := 1; i < n; i++ {
		pos := pairs[i].pos
		dist := pairs[i].dist
		prevPos := pairs[i-1].pos
		prevDist := pairs[i-1].dist
		leftLo := pos - dist
		if leftLo < prevPos+1 {
			leftLo = prevPos + 1
		}
		gainFromLeft := countInRange(
			sortedWalls, leftLo, pos)
		prevEnd := prevPos + prevDist
		if prevEnd > pos-1 {
			prevEnd = pos - 1
		}
		clipped := leftLo
		if clipped < prevEnd+1 {
			clipped = prevEnd + 1
		}
		gainFromRight := countInRange(
			sortedWalls, clipped, pos)
		newLeft := dpLeft + gainFromLeft
		if newLeft < dpRight+gainFromRight {
			newLeft = dpRight + gainFromRight
		}
		rightHi := pos + dist
		if i+1 < n && rightHi > pairs[i+1].pos-1 {
			rightHi = pairs[i+1].pos - 1
		}
		best := dpLeft
		if best < dpRight {
			best = dpRight
		}
		newRight := best + countInRange(
			sortedWalls, pos, rightHi)
		dpLeft = newLeft
		dpRight = newRight
	}
	if dpLeft > dpRight {
		return dpLeft
	}
	return dpRight
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	state := int64(3661)
	var check int64
	for c := 0; c < 48; c++ {
		robotOffset := nextRandom(&state) % 999983
		robots := make([]int64, 0, 10000)
		distance := make([]int64, 0, 10000)
		for i := int64(0); i < 10000; i++ {
			robots = append(robots,
				1+(i*104729+robotOffset)%999983)
			distance = append(distance,
				1+nextRandom(&state)%250)
		}
		wallOffset := nextRandom(&state) % 999983
		walls := make([]int64, 0, 10000)
		for j := int64(0); j < 10000; j++ {
			walls = append(walls,
				1+(j*99991+wallOffset)%999983)
		}
		ans := maxWalls(robots, distance, walls)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("48 cases: checksum %d\n", check)
}
