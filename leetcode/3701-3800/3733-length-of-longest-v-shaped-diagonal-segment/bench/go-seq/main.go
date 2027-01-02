// Bench for LeetCode #3733: the star
// arm on 200 cases generated in the
// loop, each a 40x40 grid with values
// in 0..2, from the LCG seeded 3733
// (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536, cell = draw % 3, row-major),
// continuing across cases. Each case
// runs the directional DP tables over
// (direction, turned, length parity);
// generation is inside the timed
// region for every implementation.
// The sink folds each answer with
// fold(check, ans) = ((check * 131 +
// ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "200 cases:
// checksum N". Untested: no Go
// toolchain here.

package main

import "fmt"

func lenOfVDiagonal(grid [][]int64) int64 {
	n := int64(len(grid))
	if n == 0 {
		return 0
	}
	m := int64(len(grid[0]))
	if m == 0 {
		return 0
	}
	drs := [4]int64{1, 1, -1, -1}
	dcs := [4]int64{1, -1, -1, 1}
	nm := n * m
	tab := make([]int64, 16*nm)
	var ans int64
	for turned := int64(0); turned < 2; turned++ {
		for d := int64(0); d < 4; d++ {
			dr := drs[d]
			dc := dcs[d]
			for ti := int64(0); ti < n; ti++ {
				i := ti
				if dr < 0 {
					i = n - 1 - ti
				}
				for tj := int64(0); tj < m; tj++ {
					j := tj
					if dc < 0 {
						j = m - 1 - tj
					}
					v := grid[i][j]
					if turned == 0 && v == 1 {
						base := ((d*2)*2 + 1) * nm
						tab[base+i*m+j] = 1
						if ans < 1 {
							ans = 1
						}
					} else if v != 1 {
						qi := i - dr
						qj := j - dc
						if qi >= 0 && qi < n && qj >= 0 && qj < m {
							var p int64
							if v == 2 {
								p = 1
							}
							var cand int64
							if turned == 0 {
								base := ((d*2)*2 + p) * nm
								cand = tab[base+qi*m+qj]
							} else {
								base := (((d*2 + 1) * 2) + p) * nm
								cand = tab[base+qi*m+qj]
								prevD := (d + 3) % 4
								base2 := ((prevD*2)*2 + p) * nm
								other := tab[base2+qi*m+qj]
								if other > cand {
									cand = other
								}
							}
							if cand > 0 {
								base := (((d*2 + turned) * 2) + (1 - p)) * nm
								tab[base+i*m+j] = cand + 1
								if cand+1 > ans {
									ans = cand + 1
								}
							}
						}
					}
				}
			}
		}
	}
	return ans
}

func main() {
	var seed int64 = 3733
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64
	for c := 0; c < 200; c++ {
		grid := make([][]int64, 0, 40)
		for i := 0; i < 40; i++ {
			row := make([]int64, 0, 40)
			for j := 0; j < 40; j++ {
				row = append(row, next()%3)
			}
			grid = append(grid, row)
		}
		check = ((check*131+lenOfVDiagonal(grid))%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("200 cases: checksum %d\n", check)
}
