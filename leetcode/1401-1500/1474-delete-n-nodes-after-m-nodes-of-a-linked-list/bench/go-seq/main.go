// LeetCode #1474 bench -- Go: the star arm (index walk), same workload.
package main

import "fmt"

func deleteNodes(head []int64, m, n int64) []int64 {
	out := []int64{}
	i := int64(0)
	for i < int64(len(head)) {
		for k := int64(0); k < m; k++ {
			if i < int64(len(head)) {
				out = append(out, head[i])
				i++
			}
		}
		i += n
	}
	return out
}

func main() {
	seed := int64(1474)
	check := int64(0)
	for round := 0; round < 200; round++ {
		head := make([]int64, 100000)
		for i := range head {
			seed = (seed*1103515245 + 12345) % 2147483648
			head[i] = (seed / 65536) % 1000
		}
		got := deleteNodes(head, 3, 7)
		var sum int64
		for _, x := range got {
			sum += x
		}
		check = (check*131 + int64(len(got))*100000 + sum%100000) % 1000000007
	}
	fmt.Printf("200 rounds of 100000 nodes: checksum %d\n", check)
}
