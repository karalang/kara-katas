// LeetCode #3093 bench -- the ★ arm's mirror: a trie of the container
// words read back to front, each node holding its best word.
package main

import "fmt"

func stringIndices(container, queries []string) []int64 {
	children := [][26]int64{}
	var root [26]int64
	for c := range root {
		root[c] = -1
	}
	children = append(children, root)
	best := []int{0}
	lengths := make([]int, len(container))
	for i, w := range container {
		lengths[i] = len(w)
	}
	for index, word := range container {
		node := 0
		if lengths[index] < lengths[best[0]] {
			best[0] = index
		}
		for j := len(word) - 1; j >= 0; j-- {
			c := word[j] - 'a'
			if children[node][c] < 0 {
				children[node][c] = int64(len(children))
				children = append(children, root)
				best = append(best, index)
			}
			node = int(children[node][c])
			if lengths[index] < lengths[best[node]] {
				best[node] = index
			}
		}
	}
	ans := make([]int64, 0, len(queries))
	for _, query := range queries {
		node := 0
		for j := len(query) - 1; j >= 0; j-- {
			next := children[node][query[j]-'a']
			if next < 0 {
				break
			}
			node = int(next)
		}
		ans = append(ans, int64(best[node]))
	}
	return ans
}

var seed int64 = 3093

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func words(count, longest, size int64) []string {
	letters := "abcdefghijklmnopqrstuvwxyz"
	out := make([]string, 0, count)
	for i := int64(0); i < count; i++ {
		n := 1 + nextRandom()%longest
		b := make([]byte, n)
		for j := range b {
			b[j] = letters[nextRandom()%size]
		}
		out = append(out, string(b))
	}
	return out
}

func main() {
	count, longest, size := int64(150000), int64(30), int64(4)
	container := words(count, longest, size)
	queries := words(count, longest, size)
	var check int64
	for _, a := range stringIndices(container, queries) {
		check = (check*31 + a) % 1000000007
	}
	fmt.Printf("%d words and %d queries of 1 to %d letters: checksum %d\n", count, count, longest, check)
}
