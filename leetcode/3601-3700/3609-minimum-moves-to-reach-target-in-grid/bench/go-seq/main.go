// Bench for LeetCode #3609: the
// star arm on 100000 queries
// generated in the loop from the
// LCG seeded 3609 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state /
// 65536 -- continuing across
// queries. Even queries are
// reachable by construction: a
// start with coordinates uniform
// in 0..999 (a (0, 0) start
// nudged to (0, 1)), then 24
// forward moves whose directions
// are the bits of two draws, a
// move skipped when it would pass
// 1000000000. Odd queries are
// random boxes: each coordinate
// is (draw * 32768 + draw) %
// 1000000000, the start the
// smaller and the target the
// larger of two such values per
// axis. Generation is inside the
// timed region for every
// implementation. The sink folds
// every answer as check =
// (check * 131 + ans + 1) %
// 1000000007 and prints "100000
// cases: checksum N".

package main

import (
	"fmt"
	"math/bits"
)

func starBatch(v, other, sv int64,
	capped bool) int64 {
	k := int64(bits.TrailingZeros64(
		uint64(v)))
	var phase int64
	t := v
	for t >= 2*other {
		t /= 2
		phase++
	}
	if phase < k {
		k = phase
	}
	if capped && sv > 0 {
		var capCount int64
		u := v
		for u/2 >= sv {
			u /= 2
			capCount++
		}
		if capCount < k {
			k = capCount
		}
	}
	return k
}

func starReverse(sx, sy, x, y int64) int64 {
	var moves int64
	for {
		if x == sx && y == sy {
			return moves
		}
		if x < sx || y < sy {
			return -1
		}
		if x == y {
			a := starReverse(sx, sy, x, 0)
			b := starReverse(sx, sy, 0, x)
			var best int64 = -1
			if a >= 0 {
				best = moves + 1 + a
			}
			if b >= 0 && (best < 0 ||
				moves+1+b < best) {
				best = moves + 1 + b
			}
			return best
		}
		if x > y {
			if y == 0 {
				if sx == 0 || x%sx != 0 {
					return -1
				}
				q := x / sx
				var k int64
				for q%2 == 0 {
					q /= 2
					k++
				}
				if q != 1 {
					return -1
				}
				return moves + k
			}
			if x < 2*y {
				x -= y
				moves++
				continue
			}
			k := starBatch(x, y, sx,
				y == sy)
			if k == 0 {
				return -1
			}
			x >>= k
			moves += k
		} else {
			if x == 0 {
				if sy == 0 || y%sy != 0 {
					return -1
				}
				q := y / sy
				var k int64
				for q%2 == 0 {
					q /= 2
					k++
				}
				if q != 1 {
					return -1
				}
				return moves + k
			}
			if y < 2*x {
				y -= x
				moves++
				continue
			}
			k := starBatch(y, x, sy,
				x == sx)
			if k == 0 {
				return -1
			}
			y >>= k
			moves += k
		}
	}
}

func minMoves(sx, sy, tx, ty int64) int64 {
	if sx == tx && sy == ty {
		return 0
	}
	if sx == 0 && sy == 0 {
		return -1
	}
	return starReverse(sx, sy, tx, ty)
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func drawCoord(state *int64) int64 {
	hi := nextRandom(state)
	lo := nextRandom(state)
	return (hi*32768 + lo) % 1000000000
}

func main() {
	var state int64 = 3609
	var check int64
	for i := int64(0); i < 100000; i++ {
		var ans int64
		if i%2 == 0 {
			sx := nextRandom(&state) % 1000
			sy := nextRandom(&state) % 1000
			if sx == 0 && sy == 0 {
				sy = 1
			}
			x, y := sx, sy
			bits1 := nextRandom(&state)
			bits2 := nextRandom(&state)
			for j := int64(0); j < 24; j++ {
				var bit int64
				if j < 15 {
					bit = (bits1 >> j) % 2
				} else {
					bit = (bits2 >>
						(j - 15)) % 2
				}
				m := max(x, y)
				if bit == 0 {
					if x+m <= 1000000000 {
						x += m
					}
				} else if y+m <= 1000000000 {
					y += m
				}
			}
			ans = minMoves(sx, sy, x, y)
		} else {
			a := drawCoord(&state)
			b := drawCoord(&state)
			c := drawCoord(&state)
			d := drawCoord(&state)
			ans = minMoves(min(a, b),
				min(c, d), max(a, b),
				max(c, d))
		}
		check = (check*131 + ans + 1) %
			1000000007
	}
	fmt.Printf("100000 cases: checksum %d\n",
		check)
}
