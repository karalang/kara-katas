// LeetCode #1923: Longest Common Subpath -- bench: the ★ arm over 20
// inputs of 4 paths of 25000 cities built once, 30 calls
package main

import "fmt"

const (
	base1 int64 = 100003
	mod1  int64 = 1000000007
	base2 int64 = 100019
	mod2  int64 = 998244353
)

func windowKeys(path []int64, length int) []int64 {
	keys := []int64{}
	var h1, h2 int64
	top1, top2 := int64(1), int64(1)
	for i := 0; i < length; i++ {
		top1 = top1 * base1 % mod1
		top2 = top2 * base2 % mod2
	}
	for i := 0; i < len(path); i++ {
		h1 = (h1*base1 + path[i] + 1) % mod1
		h2 = (h2*base2 + path[i] + 1) % mod2
		if i >= length {
			h1 = ((h1-(path[i-length]+1)*top1)%mod1 + mod1) % mod1
			h2 = ((h2-(path[i-length]+1)*top2)%mod2 + mod2) % mod2
		}
		if i+1 >= length {
			keys = append(keys, h1*mod2+h2)
		}
	}
	return keys
}

func shared(paths [][]int64, length int) bool {
	common := map[int64]struct{}{}
	for _, k := range windowKeys(paths[0], length) {
		common[k] = struct{}{}
	}
	for p := 1; p < len(paths); p++ {
		next := map[int64]struct{}{}
		for _, k := range windowKeys(paths[p], length) {
			if _, ok := common[k]; ok {
				next[k] = struct{}{}
			}
		}
		common = next
		if len(common) == 0 {
			return false
		}
	}
	return true
}

func longestCommonSubpath(n int64, paths [][]int64) int64 {
	low, high := 0, len(paths[0])
	for _, p := range paths {
		if len(p) < high {
			high = len(p)
		}
	}
	for low < high {
		mid := (low + high + 1) / 2
		if shared(paths, mid) {
			low = mid
		} else {
			high = mid - 1
		}
	}
	return int64(low)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func walk(seed *int64, length, low, count int64) []int64 {
	p := make([]int64, 0, length)
	city := nextRandom(seed) % count
	for i := int64(0); i < length; i++ {
		p = append(p, low+city)
		city = (city + 1 + nextRandom(seed)%(count-1)) % count
	}
	return p
}

func input(seed *int64) [][]int64 {
	planted := 100 + nextRandom(seed)%2000
	stretch := walk(seed, planted, 50000, 50000)
	paths := [][]int64{}
	for q := 0; q < 4; q++ {
		p := walk(seed, 25000, 0, 50000)
		at := nextRandom(seed) % (25000 - planted)
		for k := int64(0); k < planted; k++ {
			p[at+k] = stretch[k]
		}
		paths = append(paths, p)
	}
	return paths
}

func main() {
	seed := int64(1923)
	inputs := [][][]int64{}
	for t := 0; t < 20; t++ {
		inputs = append(inputs, input(&seed))
	}
	check := int64(0)
	for i := int64(0); i < 30; i++ {
		got := longestCommonSubpath(100000, inputs[(check+i)%20])
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("30 calls: checksum %d\n", check)
}
