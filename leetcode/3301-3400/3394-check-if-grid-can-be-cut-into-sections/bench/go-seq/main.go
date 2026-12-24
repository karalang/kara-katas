// LeetCode #3394 bench -- Go: the star arm (sort the
// intervals projected onto each axis, sweep for two gaps)
// on 6000 random domino tilings of a 30 x 30 grid from the
// LCG: cells are scanned in order and each empty cell takes
// a domino in a random direction when it fits, the other
// direction when it does not, or a unit square when neither
// does. Most tilings block every pair of cuts, so both axes
// are sorted and swept in full. The checksum folds in each
// answer.
package main

import (
	"fmt"
	"sort"
)

func canCut(rectangles [][4]int64, lo, hi int) bool {
	intervals := make([][2]int64, 0, len(rectangles))
	for _, r := range rectangles {
		intervals = append(intervals, [2]int64{r[lo], r[hi]})
	}
	sort.Slice(intervals, func(i, j int) bool {
		if intervals[i][0] != intervals[j][0] {
			return intervals[i][0] < intervals[j][0]
		}
		return intervals[i][1] < intervals[j][1]
	})
	if len(intervals) == 0 {
		return false
	}
	furthest := intervals[0][1]
	cuts := 0
	for _, iv := range intervals[1:] {
		if iv[0] >= furthest {
			cuts++
			if cuts >= 2 {
				return true
			}
		}
		if iv[1] > furthest {
			furthest = iv[1]
		}
	}
	return false
}

func checkValidCuts(n int64, rectangles [][4]int64) bool {
	return canCut(rectangles, 0, 2) || canCut(rectangles, 1, 3)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomTiling(seed *int64) [][4]int64 {
	var g int64 = 30
	occupied := make([]bool, g*g)
	var rectangles [][4]int64
	for y := int64(0); y < g; y++ {
		for x := int64(0); x < g; x++ {
			if occupied[y*g+x] {
				continue
			}
			horizontal := nextRandom(seed)%2 == 0
			switch {
			case horizontal && x+1 < g && !occupied[y*g+x+1]:
				occupied[y*g+x] = true
				occupied[y*g+x+1] = true
				rectangles = append(rectangles, [4]int64{x, y, x + 2, y + 1})
			case !horizontal && y+1 < g && !occupied[(y+1)*g+x]:
				occupied[y*g+x] = true
				occupied[(y+1)*g+x] = true
				rectangles = append(rectangles, [4]int64{x, y, x + 1, y + 2})
			case x+1 < g && !occupied[y*g+x+1]:
				occupied[y*g+x] = true
				occupied[y*g+x+1] = true
				rectangles = append(rectangles, [4]int64{x, y, x + 2, y + 1})
			case y+1 < g && !occupied[(y+1)*g+x]:
				occupied[y*g+x] = true
				occupied[(y+1)*g+x] = true
				rectangles = append(rectangles, [4]int64{x, y, x + 1, y + 2})
			default:
				occupied[y*g+x] = true
				rectangles = append(rectangles, [4]int64{x, y, x + 1, y + 1})
			}
		}
	}
	return rectangles
}

func main() {
	var seed int64 = 3394
	var check int64
	for c := 0; c < 6000; c++ {
		rectangles := randomTiling(&seed)
		got := int64(0)
		if checkValidCuts(30, rectangles) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("6000 random cases: checksum %d\n", check)
}
