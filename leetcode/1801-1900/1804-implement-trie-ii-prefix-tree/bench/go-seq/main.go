// LeetCode #1804 bench -- Go: the ★ arm: an arena trie. All nodes live
// in one slice; children are node indices in a per-node map from rune to
// index (root is node 0). Each node counts how many inserted words pass
// through it and how many end exactly there.
package main

import "fmt"

type trieNode struct {
	children map[rune]int
	pass     int64
	ends     int64
}

type trie struct {
	nodes []trieNode
}

func newTrie() *trie {
	return &trie{nodes: []trieNode{{children: make(map[rune]int)}}}
}

func (t *trie) insert(word string) {
	cur := 0
	t.nodes[cur].pass++
	for _, c := range word {
		child, ok := t.nodes[cur].children[c]
		if !ok {
			child = len(t.nodes)
			t.nodes = append(t.nodes, trieNode{children: make(map[rune]int)})
			t.nodes[cur].children[c] = child
		}
		cur = child
		t.nodes[cur].pass++
	}
	t.nodes[cur].ends++
}

func (t *trie) walk(s string) (int, bool) {
	cur := 0
	for _, c := range s {
		next, ok := t.nodes[cur].children[c]
		if !ok {
			return 0, false
		}
		cur = next
	}
	return cur, true
}

func (t *trie) countWordsEqualTo(word string) int64 {
	node, ok := t.walk(word)
	if !ok {
		return 0
	}
	return t.nodes[node].ends
}

func (t *trie) countWordsStartingWith(prefix string) int64 {
	node, ok := t.walk(prefix)
	if !ok {
		return 0
	}
	return t.nodes[node].pass
}

func (t *trie) erase(word string) {
	// LeetCode guarantees the word is present.
	cur := 0
	t.nodes[cur].pass--
	for _, c := range word {
		cur = t.nodes[cur].children[c]
		t.nodes[cur].pass--
	}
	t.nodes[cur].ends--
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func drawnWord(alpha int64, seed *int64) string {
	letters := []rune("abcdefghijklmnopqrstuvwxyz")
	n := 1 + nextRandom(seed)%10
	word := make([]rune, n)
	for i := range word {
		word[i] = letters[nextRandom(seed)%alpha]
	}
	return string(word)
}

func main() {
	// 100000 drawn words over 8 letters; insert all, count prefixes for
	// all, erase half, count again. Checksum folds every answer.
	seed := int64(1804)
	words := make([]string, 0, 100000)
	for i := 0; i < 100000; i++ {
		words = append(words, drawnWord(8, &seed))
	}
	tr := newTrie()
	for _, w := range words {
		tr.insert(w)
	}
	var check int64
	for _, w := range words {
		check = (check*131 + tr.countWordsStartingWith(w)) % 1000000007
	}
	for i := 0; i < 50000; i++ {
		tr.erase(words[i])
	}
	for i := 50000; i < 100000; i++ {
		check = (check*131 + tr.countWordsEqualTo(words[i])) % 1000000007
	}
	fmt.Printf("100000 words inserted, counted, half erased: checksum %d\n", check)
}
