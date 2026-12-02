// LeetCode #1872: Stone Game VIII -- the bench in Go: the same ★ algorithm
// and workload as stone_game_viii.kara.
package main

import "fmt"

var seed int64 = 1872

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func stoneGameVIII(stones []int64) int64 {
	n := len(stones)
	prefix := make([]int64, n)
	copy(prefix, stones)
	for i := 1; i < n; i++ {
		prefix[i] += prefix[i-1]
	}
	best := prefix[n-1]
	for i := n - 2; i >= 1; i-- {
		if here := prefix[i] - best; here > best {
			best = here
		}
	}
	return best
}

func main() {
	lists := make([][]int64, 200)
	for k := range lists {
		lists[k] = make([]int64, 10000)
		for i := range lists[k] {
			lists[k][i] = nextRandom()%20001 - 10000
		}
	}
	var check int64
	for call := int64(0); call < 10000; call++ {
		diff := stoneGameVIII(lists[(check*7+call)%200])
		check = ((check*31+diff)%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("10000 calls: checksum %d\n", check)
}
