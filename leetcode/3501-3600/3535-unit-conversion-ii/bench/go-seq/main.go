// LeetCode #3535 bench -- Go: the star
// arm (root potentials plus a modular-
// inverse ratio per query) on 10 trees
// of 50000 units with 50000 queries
// each. Each tree is a random recursive
// tree from the LCG (seed 3535): unit i
// picks a parent below i and a factor
// in 1..=10^9 from two draws, then the
// edges are shuffled, then each query
// end is drawn from two LCG draws
// combined modulo 50000. Generation is
// inside the timed region. The checksum
// folds in every query answer, then the
// answer length, per tree.
package main

import "fmt"

type child struct {
	target int64
	factor int64
}

func powMod(base int64, exp int64) int64 {
	var result int64 = 1
	b := base % 1000000007
	e := exp
	for e > 0 {
		if e%2 == 1 {
			result = result * b % 1000000007
		}
		b = b * b % 1000000007
		e /= 2
	}
	return result
}

func queryConversions(conversions [][]int64, queries [][]int64) []int64 {
	n := len(conversions) + 1
	children := make([][]child, n)
	for _, edge := range conversions {
		children[edge[0]] = append(children[edge[0]],
			child{target: edge[1], factor: edge[2]})
	}
	pot := make([]int64, n)
	seen := make([]bool, n)
	pot[0] = 1
	seen[0] = true
	stack := []int64{0}
	for len(stack) > 0 {
		unit := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, c := range children[unit] {
			if !seen[c.target] {
				seen[c.target] = true
				pot[c.target] = pot[unit] * c.factor % 1000000007
				stack = append(stack, c.target)
			}
		}
	}
	ans := make([]int64, 0, len(queries))
	for _, query := range queries {
		ans = append(ans, pot[query[1]]*powMod(pot[query[0]], 1000000005)%1000000007)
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
	var seed int64 = 3535
	var check int64
	for tree := 0; tree < 10; tree++ {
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
		queries := make([][]int64, 0, 50000)
		for query := 0; query < 50000; query++ {
			hiA := nextRandom(&seed)
			loA := nextRandom(&seed)
			a := (hiA*32768 + loA) % 50000
			hiB := nextRandom(&seed)
			loB := nextRandom(&seed)
			b := (hiB*32768 + loB) % 50000
			queries = append(queries, []int64{a, b})
		}
		check = foldAnswer(check,
			queryConversions(conversions, queries))
	}
	fmt.Printf("10 trees: checksum %d\n", check)
}
