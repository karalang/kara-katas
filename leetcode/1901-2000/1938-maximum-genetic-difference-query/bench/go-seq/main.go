package main

import "fmt"

const bits = 18

func maxGeneticDifference(parents []int64, queries [][2]int64) []int64 {
	n := len(parents)
	children := make([][]int64, n)
	root := int64(0)
	for i := 0; i < n; i++ {
		if parents[i] == -1 {
			root = int64(i)
		} else {
			children[parents[i]] = append(children[parents[i]], int64(i))
		}
	}
	at := make([][]int, n)
	for q := range queries {
		at[queries[q][0]] = append(at[queries[q][0]], q)
	}
	answers := make([]int64, len(queries))
	next := []int64{0, 0}
	count := []int64{0}
	type frame struct {
		node     int64
		entering bool
	}
	stack := []frame{{root, true}}
	for len(stack) > 0 {
		f := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		delta := int64(-1)
		if f.entering {
			delta = 1
		}
		t := int64(0)
		count[0] += delta
		for b := bits - 1; b >= 0; b-- {
			bit := (f.node >> b) & 1
			if next[2*t+bit] == 0 {
				next[2*t+bit] = int64(len(count))
				count = append(count, 0)
				next = append(next, 0, 0)
			}
			t = next[2*t+bit]
			count[t] += delta
		}
		if !f.entering {
			continue
		}
		for _, q := range at[f.node] {
			val := queries[q][1]
			t := int64(0)
			best := int64(0)
			for b := bits - 1; b >= 0; b-- {
				want := 1 - ((val >> b) & 1)
				other := next[2*t+want]
				if other != 0 && count[other] > 0 {
					best |= 1 << b
					t = other
				} else {
					t = next[2*t+1-want]
				}
			}
			answers[q] = best
		}
		stack = append(stack, frame{f.node, false})
		for _, c := range children[f.node] {
			stack = append(stack, frame{c, true})
		}
	}
	return answers
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func two(seed *int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return a*32768 + b
}

func main() {
	seed := int64(1938)
	n := int64(100000)
	label := make([]int64, n)
	for i := range label {
		label[i] = int64(i)
	}
	for i := n - 1; i >= 1; i-- {
		j := two(&seed) % (i + 1)
		label[i], label[j] = label[j], label[i]
	}
	parents := make([]int64, n)
	for i := range parents {
		parents[i] = -1
	}
	for i := int64(1); i < n; i++ {
		parents[label[i]] = label[two(&seed)%i]
	}
	sets := make([][][2]int64, 0, 10)
	for s := 0; s < 10; s++ {
		queries := make([][2]int64, 0, 30000)
		for i := 0; i < 30000; i++ {
			node := two(&seed) % n
			val := two(&seed) % 200001
			queries = append(queries, [2]int64{node, val})
		}
		sets = append(sets, queries)
	}
	check := int64(0)
	for c := 0; c < 20; c++ {
		for _, a := range maxGeneticDifference(parents, sets[check%10]) {
			check = (check*31 + a + 1) % 1000000007
		}
	}
	fmt.Printf("20 calls: checksum %d\n", check)
}
