// LeetCode #3001: Minimum Moves to Capture The Queen -- the bench twin
// of capture.kara: 1 when the rook or the bishop reaches the queen now,
// unblocked by the other, else 2.
package main

import "fmt"

func abs(a int64) int64 {
	if a < 0 {
		return -a
	}
	return a
}

func between(a, m, b int64) bool {
	return min(a, b) < m && m < max(a, b)
}

func minMovesToCaptureTheQueen(a, b, c, d, e, f int64) int64 {
	rook := (a == e && !(c == a && between(b, d, f))) || (b == f && !(d == b && between(a, c, e)))
	bishop := abs(c-e) == abs(d-f) &&
		!(abs(a-c) == abs(b-d) && abs(a-e) == abs(b-f) && between(c, a, e) && between(d, b, f))
	if rook || bishop {
		return 1
	}
	return 2
}

func main() {
	rounds := int64(400)
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for rook := int64(0); rook < 64; rook++ {
			for bishop := int64(0); bishop < 64; bishop++ {
				for queen := int64(0); queen < 64; queen++ {
					if rook == bishop || rook == queen || bishop == queen {
						continue
					}
					moves := minMovesToCaptureTheQueen(rook/8+1, rook%8+1, bishop/8+1, bishop%8+1, queen/8+1, queen%8+1)
					check = (check*31 + moves + round) % 1000000007
				}
			}
		}
	}
	fmt.Printf("249984 placements, %d rounds: checksum %d\n", rounds, check)
}
