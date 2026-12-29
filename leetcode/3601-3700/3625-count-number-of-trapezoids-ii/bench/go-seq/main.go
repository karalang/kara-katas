// Bench for LeetCode #3625: the
// star arm on 20 queries, each
// the 25x20 grid of 500 points
// (the constraint ceiling),
// point (j, i) for j in 0..25
// and i in 0..20, regenerated
// inside the loop. Generation
// is inside the timed region for
// every implementation. Each
// query answers 63639398. The
// sink folds every answer as
// check = (check * 131 + got) %
// 1000000007 and prints "20
// cases: checksum N".

package main

import "fmt"

func gcdAbs(a int64, b int64) int64 {
	x := a
	y := b
	if x < 0 {
		x = -x
	}
	if y < 0 {
		y = -y
	}
	for y != 0 {
		r := x % y
		x = y
		y = r
	}
	return x
}

func choose2(c int64) int64 {
	return c * (c - 1) / 2
}

func trapezoidsII(points [][]int64) int64 {
	for _, p := range points {
		if len(p) != 2 {
			return 0
		}
	}
	byDir := make(map[int64]int64)
	byLine := make(map[int64]int64)
	byMid := make(map[int64]int64)
	byMidDir := make(map[int64]int64)
	n := len(points)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			x1 := points[i][0]
			y1 := points[i][1]
			x2 := points[j][0]
			y2 := points[j][1]
			dx := x2 - x1
			dy := y2 - y1
			if dx == 0 && dy == 0 {
				return 0
			}
			g := gcdAbs(dx, dy)
			dx /= g
			dy /= g
			if dx < 0 || (dx == 0 && dy < 0) {
				dx = -dx
				dy = -dy
			}
			c := dy*x1 - dx*y1
			dirKey := (dx+2000)*4001 +
				(dy + 2000)
			lineKey := dirKey*8000001 +
				(c + 4000000)
			midKey := (x1+x2+2000)*4001 +
				(y1 + y2 + 2000)
			midDirKey := midKey*16008001 +
				dirKey
			byDir[dirKey]++
			byLine[lineKey]++
			byMid[midKey]++
			byMidDir[midDirKey]++
		}
	}
	var ans int64
	for _, c := range byDir {
		ans += choose2(c)
	}
	for _, c := range byLine {
		ans -= choose2(c)
	}
	for _, c := range byMid {
		ans -= choose2(c)
	}
	for _, c := range byMidDir {
		ans += choose2(c)
	}
	return ans
}

func main() {
	var check int64
	for q := 0; q < 20; q++ {
		points := make([][]int64, 0, 500)
		for i := int64(0); i < 20; i++ {
			for j := int64(0); j < 25; j++ {
				points = append(points,
					[]int64{j, i})
			}
		}
		check = (check*131 +
			trapezoidsII(points)) %
			1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
