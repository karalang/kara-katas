// LeetCode #1429 bench -- Go: the star arm (counts map + lazy queue)
// on 100000 init values and 100000 adds from 0..10000, showing every
// 10 adds, LCG-drawn.
package main

import "fmt"

type firstUnique struct {
	counts map[int64]int64
	queue  []int64
	head   int
}

func (fu *firstUnique) add(value int64) {
	fu.counts[value]++
	if fu.counts[value] == 1 {
		fu.queue = append(fu.queue, value)
	}
}

func (fu *firstUnique) showFirstUnique() int64 {
	for fu.head < len(fu.queue) && fu.counts[fu.queue[fu.head]] != 1 {
		fu.head++
	}
	if fu.head < len(fu.queue) {
		return fu.queue[fu.head]
	}
	return -1
}

func main() {
	var seed int64 = 1429
	fu := &firstUnique{counts: make(map[int64]int64)}
	for i := 0; i < 100000; i++ {
		seed = (seed*1103515245 + 12345) % 2147483648
		fu.add((seed / 65536) % 10000)
	}
	var check int64
	for i := 0; i < 100000; i++ {
		seed = (seed*1103515245 + 12345) % 2147483648
		fu.add((seed / 65536) % 10000)
		if (i+1)%10 == 0 {
			check = (check*131 + fu.showFirstUnique() + 1) % 1000000007
		}
	}
	fmt.Printf("100000 init, 100000 adds, show every 10: checksum %d\n", check)
}
