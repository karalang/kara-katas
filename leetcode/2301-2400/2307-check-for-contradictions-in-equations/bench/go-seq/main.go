// LeetCode #2307 bench -- Go: the star arm (weighted union-find
// over a map[string]int of variable ids, weight[x] =
// x / parent[x], path compression in find) on 20000 random cases
// from the LCG: 2..9 variables, 0..15 equations, values from
// powers of two.
package main

import (
	"fmt"
	"math"
)

func find(parent []int, weight []float64, x int) (int, float64) {
	var path []int
	cur := x
	for parent[cur] != cur {
		path = append(path, cur)
		cur = parent[cur]
	}
	root := cur
	total := 1.0
	for _, node := range path {
		total *= weight[node]
	}
	prefix := 1.0
	for _, node := range path {
		w := weight[node]
		weight[node] = total / prefix
		prefix *= w
		parent[node] = root
	}
	return root, total
}

func checkContradictions(equations [][2]string, values []float64) bool {
	ids := map[string]int{}
	var parent []int
	var weight []float64
	for i, eq := range equations {
		for _, name := range eq {
			if _, ok := ids[name]; !ok {
				ids[name] = len(parent)
				parent = append(parent, len(parent))
				weight = append(weight, 1.0)
			}
		}
		rootA, potA := find(parent, weight, ids[eq[0]])
		rootB, potB := find(parent, weight, ids[eq[1]])
		if rootA == rootB {
			if math.Abs((potA/potB)/values[i]-1.0) > 0.00001 {
				return true
			}
		} else {
			parent[rootA] = rootB
			weight[rootA] = values[i] * potB / potA
		}
	}
	return false
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	table := []float64{0.25, 0.5, 1.0, 2.0, 4.0}
	var seed int64 = 2307
	var check int64
	for c := 0; c < 20000; c++ {
		n := 2 + nextRandom(&seed)%8
		m := nextRandom(&seed) % 16
		var equations [][2]string
		var values []float64
		for i := int64(0); i < m; i++ {
			a := nextRandom(&seed) % n
			b := nextRandom(&seed) % n
			equations = append(equations, [2]string{fmt.Sprintf("v%d", a), fmt.Sprintf("v%d", b)})
			values = append(values, table[nextRandom(&seed)%5])
		}
		var got int64
		if checkContradictions(equations, values) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20000 random cases: checksum %d\n", check)
}
