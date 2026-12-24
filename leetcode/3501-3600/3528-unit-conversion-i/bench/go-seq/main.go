// LeetCode #3528 bench -- Go: the star arm
// (adjacency lists plus an iterative DFS
// from unit 0) on 20 trees of 50000 units.
// Each tree is a random recursive tree
// from the LCG (seed 3528): unit i picks a
// parent below i and a factor in 1..=10^9
// from two draws, then the edges are
// shuffled. Generation is inside the timed
// region. The checksum folds in every
// unit's answer, then the answer length,
// per tree.
package main

import "fmt"

type child struct {
	target int64
	factor int64
}

func baseUnitConversions(conversions [][]int64) []int64 {
	n := len(conversions) + 1
	children := make([][]child, n)
	for _, edge := range conversions {
		children[edge[0]] = append(children[edge[0]],
			child{target: edge[1], factor: edge[2]})
	}
	ans := make([]int64, n)
	seen := make([]bool, n)
	ans[0] = 1
	seen[0] = true
	stack := []int64{0}
	for len(stack) > 0 {
		unit := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, c := range children[unit] {
			if !seen[c.target] {
				seen[c.target] = true
				ans[c.target] = ans[unit] * c.factor % 1000000007
				stack = append(stack, c.target)
			}
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func shuffleEdges(conversions [][]int64, seed *int64) {
	for i := int64(len(conversions)) - 1; i > 0; i-- {
		j := nextRandom(seed) % (i + 1)
		conversions[i], conversions[j] = conversions[j], conversions[i]
	}
}

func foldAnswer(check int64, answer []int64) int64 {
	folded := check
	for _, value := range answer {
		folded = (folded*131 + value) % 1000000007
	}
	return (folded*131 + int64(len(answer))) % 1000000007
}

func main() {
	var seed int64 = 3528
	var check int64
	for tree := 0; tree < 20; tree++ {
		conversions := make([][]int64, 0, 49999)
		for unit := int64(1); unit < 50000; unit++ {
			parent := nextRandom(&seed) % unit
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			factor := 1 + (hi*32768+lo)%1000000000
			conversions = append(conversions,
				[]int64{parent, unit, factor})
		}
		shuffleEdges(conversions, &seed)
		check = foldAnswer(check,
			baseUnitConversions(conversions))
	}
	fmt.Printf("20 trees: checksum %d\n", check)
}
