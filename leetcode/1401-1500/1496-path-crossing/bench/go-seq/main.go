// LeetCode #1496: Path Crossing -- the bench in Go, mirroring
// is_path_crossing.kara: every point the walk reaches kept in a set.
package main

import "fmt"

func isPathCrossing(path string) bool {
	seen := map[[2]int32]struct{}{}
	var x, y int32
	seen[[2]int32{x, y}] = struct{}{}
	for _, step := range path {
		switch step {
		case 'N':
			y++
		case 'S':
			y--
		case 'E':
			x++
		default:
			x--
		}
		p := [2]int32{x, y}
		if _, ok := seen[p]; ok {
			return true
		}
		seen[p] = struct{}{}
	}
	return false
}

func main() {
	var seed int64 = 1496
	steps := make([]rune, 0, 10000)
	for i := 0; i < 10000; i++ {
		seed = (seed*1103515245 + 12345) % 2147483648
		if seed/65536%2 == 0 {
			steps = append(steps, 'N')
		} else {
			steps = append(steps, 'E')
		}
	}
	var check int64
	for call := int64(0); call < 1000; call++ {
		at := (check + call*7919) % 10000
		kept := steps[at]
		if call%2 == 0 {
			steps[at] = 'S'
		} else {
			steps[at] = 'W'
		}
		add := int64(1)
		if isPathCrossing(string(steps)) {
			add = 2
		}
		check = (check*31 + add + at) % 1000000007
		steps[at] = kept
	}
	fmt.Printf("1000 calls over 10000 steps: checksum %d\n", check)
}
