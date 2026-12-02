// LeetCode #3063 -- the bench twin of freq.kara in Go: a map of counts,
// then a new list built from them.
package main

import "fmt"

type ListNode struct {
	Val  int64
	Next *ListNode
}

func frequenciesOfElements(head *ListNode) *ListNode {
	counts := make(map[int64]int64)
	for cur := head; cur != nil; cur = cur.Next {
		counts[cur.Val]++
	}
	var result *ListNode
	for _, count := range counts {
		result = &ListNode{count, result}
	}
	return result
}

var seed int64 = 3063

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, nodes, rounds := 10000, 100, 20
	tops := []int64{10, 100, 100000}
	lists := make([]*ListNode, 0, count)
	for c := 0; c < count; c++ {
		top := tops[nextRandom()%3]
		values := make([]int64, 0, nodes)
		for i := 0; i < nodes; i++ {
			values = append(values, 1+nextRandom()%top)
		}
		var head *ListNode
		for i := len(values) - 1; i >= 0; i-- {
			head = &ListNode{values[i], head}
		}
		lists = append(lists, head)
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, head := range lists {
			sum := int64(0)
			for cur := frequenciesOfElements(head); cur != nil; cur = cur.Next {
				sum += cur.Val*cur.Val + 1000
			}
			check = (check*31 + sum + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d lists of %d nodes, %d rounds: checksum %d\n", count, nodes, rounds, check)
}
