// LeetCode #1485 bench -- Go: the star arm (map clone), same workload.
package main

import "fmt"

func cloneTree(val, left, right, random []int64) []int64 {
	n := len(val)
	mapping := make(map[int64]int64, n)
	cval := []int64{}
	stack := []int64{0}
	for len(stack) > 0 {
		node := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		mapping[node] = int64(len(cval))
		cval = append(cval, val[node])
		if right[node] >= 0 {
			stack = append(stack, right[node])
		}
		if left[node] >= 0 {
			stack = append(stack, left[node])
		}
	}
	cleft := make([]int64, n)
	cright := make([]int64, n)
	crandom := make([]int64, n)
	inv := make([]int64, n)
	for i := 0; i < n; i++ {
		c := mapping[int64(i)]
		cleft[c] = -1
		if left[i] >= 0 {
			cleft[c] = mapping[left[i]]
		}
		cright[c] = -1
		if right[i] >= 0 {
			cright[c] = mapping[right[i]]
		}
		crandom[c] = -1
		if random[i] >= 0 {
			crandom[c] = mapping[random[i]]
		}
		inv[c] = int64(i)
	}
	out := make([]int64, 0, 4*n)
	for i := 0; i < n; i++ {
		c := mapping[int64(i)]
		l, r, rnd := int64(-1), int64(-1), int64(-1)
		if cleft[c] >= 0 {
			l = inv[cleft[c]]
		}
		if cright[c] >= 0 {
			r = inv[cright[c]]
		}
		if crandom[c] >= 0 {
			rnd = inv[crandom[c]]
		}
		out = append(out, cval[c], l, r, rnd)
	}
	return out
}

func main() {
	n := int64(100000)
	left := make([]int64, n)
	right := make([]int64, n)
	for i := int64(0); i < n; i++ {
		left[i] = -1
		if 2*i+1 < n {
			left[i] = 2*i + 1
		}
		right[i] = -1
		if 2*i+2 < n {
			right[i] = 2*i + 2
		}
	}
	seed := int64(1485)
	check := int64(0)
	for round := 0; round < 200; round++ {
		val := make([]int64, n)
		for i := range val {
			seed = (seed*1103515245 + 12345) % 2147483648
			val[i] = (seed / 65536) % 1000
		}
		random := make([]int64, n)
		for i := range random {
			seed = (seed*1103515245 + 12345) % 2147483648
			random[i] = (seed/65536)%(n+1) - 1
		}
		for _, x := range cloneTree(val, left, right, random) {
			check = (check*131 + x + 100) % 1000000007
		}
	}
	fmt.Printf("200 rounds of 100000 nodes: checksum %d\n", check)
}
