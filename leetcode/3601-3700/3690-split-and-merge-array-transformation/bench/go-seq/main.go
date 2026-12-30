// Bench for LeetCode #3690: the star arm on
// 1000 cases generated in the loop. The LCG
// seeded 3690 -- state = (state * 1103515245
// + 12345) % 2147483648, each draw state /
// 65536 after one step -- continues across
// cases, and each case is two independent
// Fisher-Yates shuffles of [0, 1, 2, 3, 4, 5]
// (the n = 6 ceiling; the values are just
// labels), j uniform in 0..i for i from 5
// down to 1. Each case runs the star BFS --
// a slice queue, a map[[6]int64]bool visited
// set, leftward moves only -- and the answer
// x folds into the sink as check = (check *
// 131 + x) % 1000000007. Generation is
// inside the timed region for every
// implementation. Prints "1000 cases:
// checksum N".
//

package main

import "fmt"

func splitMerge(nums1, nums2 [6]int64) int64 {
	if nums1 == nums2 {
		return 0
	}
	visited := map[[6]int64]bool{nums1: true}
	queue := [][6]int64{nums1}
	dist := []int64{0}
	for head := 0; head < len(queue); head++ {
		cur := queue[head]
		d := dist[head]
		for l := 0; l < 6; l++ {
			for r := l; r < 6; r++ {
				for p := 0; p < l; p++ {
					var next [6]int64
					at := copy(next[0:], cur[0:p])
					at += copy(next[at:],
						cur[l:r+1])
					at += copy(next[at:], cur[p:l])
					copy(next[at:], cur[r+1:6])
					if next == nums2 {
						return d + 1
					}
					if !visited[next] {
						visited[next] = true
						queue = append(queue, next)
						dist = append(dist, d+1)
					}
				}
			}
		}
	}
	return -1
}

func main() {
	seed := int64(3690)
	nextRandom := func() int64 {
		seed = (seed*1103515245 + 12345) %
			2147483648
		return seed / 65536
	}
	shuffled := func() [6]int64 {
		out := [6]int64{0, 1, 2, 3, 4, 5}
		for i := int64(5); i > 0; i-- {
			j := nextRandom() % (i + 1)
			out[i], out[j] = out[j], out[i]
		}
		return out
	}
	var check int64
	for c := 0; c < 1000; c++ {
		a := shuffled()
		b := shuffled()
		ans := splitMerge(a, b)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("1000 cases: checksum %d\n", check)
}
