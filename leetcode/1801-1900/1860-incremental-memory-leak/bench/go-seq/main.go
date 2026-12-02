// LeetCode #1860: Incremental Memory Leak -- the bench in Go: the ★ arm over
// 6000 calls on 1000 pairs of sticks of up to 2^31 - 1 bits, built once,
// each call's pair drawn from the checksum so far.
package main

import "fmt"

func memLeak(memory1, memory2 int64) []int64 {
	first, second := memory1, memory2
	i := int64(1)
	for {
		if first >= second {
			if first < i {
				break
			}
			first -= i
		} else {
			if second < i {
				break
			}
			second -= i
		}
		i++
	}
	return []int64{i, first, second}
}

var seed int64 = 1860

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	high := nextRandom()
	return high*32768 + nextRandom()
}

func main() {
	pairs := make([][2]int64, 1000)
	for p := range pairs {
		pairs[p][0] = wideRandom() % 2147483648
		pairs[p][1] = wideRandom() % 2147483648
	}
	var check int64
	for call := int64(0); call < 6000; call++ {
		p := pairs[(check*7+call)%1000]
		for _, x := range memLeak(p[0], p[1]) {
			check = (check*31 + x) % 1000000007
		}
	}
	fmt.Printf("6000 calls: checksum %d\n", check)
}
