// LeetCode #2647 bench -- Go mirror of the star arm on
// 16 triangles of side 800..1000 from the LCG at seed
// 2647, folded into the same checksum.
package main

import (
	"fmt"
)

func colorRed(n int64) [][2]int64 {
	ans := make([][2]int64, 0, n*n/4)
	ans = append(ans, [2]int64{1, 1})
	for i := int64(2); i <= n; i++ {
		phase := (n - i) % 4
		if phase == 0 {
			for j := int64(1); j <= 2*i-1; j += 2 {
				ans = append(ans, [2]int64{i, j})
			}
		} else if phase == 1 {
			ans = append(ans, [2]int64{i, 2})
		} else if phase == 2 {
			for j := int64(3); j <= 2*i-1; j += 2 {
				ans = append(ans, [2]int64{i, j})
			}
		} else {
			ans = append(ans, [2]int64{i, 1})
		}
	}
	return ans
}

func fold(check, got int64) int64 {
	return (check*131 + got) % 1000000007
}

func main() {
	seed := int64(2647)
	check := int64(0)
	for t := 0; t < 16; t++ {
		seed = (seed*1103515245 + 12345) % 2147483648
		n := seed/65536%201 + 800
		ans := colorRed(n)
		check = fold(fold(check, n), int64(len(ans)))
		for _, cell := range ans {
			check = fold(fold(check, cell[0]), cell[1])
		}
	}
	fmt.Printf("16 random cases: checksum %d\n", check)
}
