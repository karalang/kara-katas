// LeetCode #1452 bench -- Go: set maps + subset test, same workload.
// Companies are integer ids here; the Kara bench uses "c<id>" strings.
package main

import "fmt"

func peopleIndexes(favorite [][]int) []int {
	sets := make([]map[int]bool, len(favorite))
	for i, list := range favorite {
		sets[i] = make(map[int]bool)
		for _, id := range list {
			sets[i][id] = true
		}
	}
	var out []int
	for i := range favorite {
		covered := false
		for j := range favorite {
			if i == j {
				continue
			}
			subset := true
			for id := range sets[i] {
				if !sets[j][id] {
					subset = false
					break
				}
			}
			if subset {
				covered = true
			}
		}
		if !covered {
			out = append(out, i)
		}
	}
	return out
}

func main() {
	seed := int64(1452)
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	check := int64(0)
	for round := 0; round < 50; round++ {
		people := make([][]int, 0, 1000)
		for p := 0; p < 1000; p++ {
			size := 1 + next()%8
			var list []int
			for s := int64(0); s < size; s++ {
				id := int(next() % 100)
				found := false
				for _, x := range list {
					if x == id {
						found = true
					}
				}
				if !found {
					list = append(list, id)
				}
			}
			people = append(people, list)
		}
		for _, idx := range peopleIndexes(people) {
			check = (check*131 + int64(idx) + 1) % 1000000007
		}
		check = (check*131 + 7) % 1000000007
	}
	fmt.Printf("50 rounds of 1000 people: checksum %d\n", check)
}
