// Mirror of child.kara's bench (the ★ arm).
package main

import "fmt"

func numberOfChild(n, k int64) int64 {
	r := k % (2 * (n - 1))
	if r < n {
		return r
	}
	return 2*(n-1) - r
}

func main() {
	total := int64(0)
	check := int64(0)
	for r := int64(0); r < 9000; r++ {
		for n := int64(2); n <= 50; n++ {
			for j := int64(0); j < 50; j++ {
				child := numberOfChild(n, 1+(j+r)%50)
				total += child
				check = (check*31 + child + 1) % 1000000007
			}
		}
	}
	fmt.Printf("2450 pairs, 9000 rounds: index sum %d, checksum %d\n", total, check)
}
