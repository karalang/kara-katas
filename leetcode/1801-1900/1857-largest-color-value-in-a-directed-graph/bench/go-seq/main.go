// LeetCode #1857: Largest Color Value in a Directed Graph -- the bench in
// Go: the ★ arm over 20 calls on 10 graphs of 10^5 nodes of random colors
// and up to 10^5 random edges from a lower node to a higher, built once,
// each call's graph drawn from the checksum so far. Each call is handed a
// slice of the graph, not a copy.
package main

import "fmt"

func largestPathValue(colors []byte, edges [][]int64) int64 {
	n := len(colors)
	next := make([][]int, n)
	indegree := make([]int64, n)
	for _, e := range edges {
		next[e[0]] = append(next[e[0]], int(e[1]))
		indegree[e[1]]++
	}
	count := make([][26]int64, n)
	queue := make([]int, 0, n)
	for v := 0; v < n; v++ {
		if indegree[v] == 0 {
			queue = append(queue, v)
		}
	}
	head := 0
	var best int64
	for head < len(queue) {
		v := queue[head]
		head++
		c := colors[v] - 'a'
		count[v][c]++
		if count[v][c] > best {
			best = count[v][c]
		}
		for _, w := range next[v] {
			for k := 0; k < 26; k++ {
				if count[v][k] > count[w][k] {
					count[w][k] = count[v][k]
				}
			}
			indegree[w]--
			if indegree[w] == 0 {
				queue = append(queue, w)
			}
		}
	}
	if head < n {
		return -1
	}
	return best
}

var seed int64 = 1857

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	high := nextRandom()
	return high*32768 + nextRandom()
}

func main() {
	const n = 100000
	colors := make([][]byte, 10)
	graphs := make([][][]int64, 10)
	for g := 0; g < 10; g++ {
		colors[g] = make([]byte, n)
		for v := 0; v < n; v++ {
			colors[g][v] = byte(97 + nextRandom()%26)
		}
		edges := make([][]int64, 0, n)
		for i := 0; i < n; i++ {
			a := wideRandom() % n
			b := wideRandom() % n
			if a < b {
				edges = append(edges, []int64{a, b})
			} else if b < a {
				edges = append(edges, []int64{b, a})
			}
		}
		graphs[g] = edges
	}
	var check int64
	for call := int64(0); call < 20; call++ {
		g := (check*7 + call) % 10
		check = (check*31 + largestPathValue(colors[g], graphs[g])) % 1000000007
	}
	fmt.Printf("20 calls: checksum %d\n", check)
}
