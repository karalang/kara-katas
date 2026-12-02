// LeetCode #2568 bench, Go: the ★ arm (the least power of two missing
// from a set of the numbers) over 100 arrays of 10000 numbers, 10 passes.
package main

import "fmt"

var seed int64 = 2568

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func draw() int64 {
	if nextRandom()%2 == 0 {
		return 1 << (nextRandom() % 20)
	}
	return wideRandom()%1000000000 + 1
}

func minImpossibleOr(nums []int64) int64 {
	present := make(map[int64]struct{}, len(nums))
	for _, x := range nums {
		present[x] = struct{}{}
	}
	p := int64(1)
	for {
		if _, ok := present[p]; !ok {
			return p
		}
		p *= 2
	}
}

func main() {
	arrays := make([][]int64, 100)
	for k := range arrays {
		arrays[k] = make([]int64, 10000)
		for i := range arrays[k] {
			arrays[k][i] = draw()
		}
	}
	n := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for k := range arrays {
			at := nextRandom() % 10000
			arrays[k][at] = 1 << (nextRandom() % 20)
		}
		start := check % n
		for i := int64(0); i < n; i++ {
			v := minImpossibleOr(arrays[(start+i)%n])
			check = (check*31 + v + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 100 arrays of 10000 numbers: checksum %d\n", check)
}
