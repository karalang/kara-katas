// LeetCode #1948 bench: ten random trees of 5000 folders named from three
// letters drawn once as path lists, then 100 calls of the ★ arm, each on
// the list the checksum so far picks; the folders left and their names
// counted into the checksum.
package main

import (
	"fmt"
	"sort"
	"strings"
)

// the folders as a trie held in one slice, index 0 the root, each folder's
// subfolders in a map, walked in name order
func deleteDuplicateFolder(paths [][]string) [][]string {
	children := []map[string]int{{}}
	for _, path := range paths {
		at := 0
		for _, name := range path {
			next, ok := children[at][name]
			if !ok {
				children = append(children, map[string]int{})
				next = len(children) - 1
				children[at][name] = next
			}
			at = next
		}
	}
	n := len(children)
	names := make([][]string, n)
	for u := range children {
		for name := range children[u] {
			names[u] = append(names[u], name)
		}
		sort.Strings(names[u])
	}
	// each folder's signature, bottom up, as a subfolder comes after its parent
	sig := make([]string, n)
	for u := n - 1; u >= 0; u-- {
		var b strings.Builder
		for _, name := range names[u] {
			b.WriteString(name)
			b.WriteByte('(')
			b.WriteString(sig[children[u][name]])
			b.WriteByte(')')
		}
		sig[u] = b.String()
	}
	seen := map[string]int{}
	for u := 1; u < n; u++ {
		if sig[u] != "" {
			seen[sig[u]]++
		}
	}
	type item struct {
		u    int
		path []string
	}
	var out [][]string
	stack := []item{{0, nil}}
	for len(stack) > 0 {
		top := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, name := range names[top.u] {
			v := children[top.u][name]
			if sig[v] == "" || seen[sig[v]] < 2 {
				longer := append(append([]string{}, top.path...), name)
				out = append(out, longer)
				stack = append(stack, item{v, longer})
			}
		}
	}
	return out
}

var seed int64 = 1948

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomPaths(size int, letters int64) [][]string {
	paths := [][]string{{}}
	taken := []int64{0}
	for len(paths) < size+1 {
		parent := nextRandom() % int64(len(paths))
		start := nextRandom() % letters
		for k := int64(0); k < letters; k++ {
			letter := (start + k) % letters
			if taken[parent]&(1<<letter) == 0 {
				taken[parent] |= 1 << letter
				path := append(append([]string{}, paths[parent]...), string(rune('a'+letter)))
				paths = append(paths, path)
				taken = append(taken, 0)
				break
			}
		}
	}
	return paths[1:]
}

func main() {
	sets := make([][][]string, 10)
	for i := range sets {
		sets[i] = randomPaths(5000, 3)
	}
	var check int64
	for c := 0; c < 100; c++ {
		left := deleteDuplicateFolder(sets[check%10])
		names := 0
		for _, p := range left {
			names += len(p)
		}
		check = (check*31 + int64(len(left))*7 + int64(names)) % 1000000007
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
