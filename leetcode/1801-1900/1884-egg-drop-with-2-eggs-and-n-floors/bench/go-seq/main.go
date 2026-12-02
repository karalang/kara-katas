// LeetCode #1884: Egg Drop With 2 Eggs and N Floors -- the bench in Go: the
// same ★ algorithm and workload as two_egg_drop.kara.
package main

import "fmt"

func twoEggDrop(n int64) int64 {
	var k int64
	for k*(k+1)/2 < n {
		k++
	}
	return k
}

func main() {
	var check int64
	for call := int64(0); call < 10000000; call++ {
		n := 1 + (check*7+call)%1000
		check = (check*31 + twoEggDrop(n)) % 1000000007
	}
	fmt.Printf("10000000 calls: checksum %d\n", check)
}
