// LeetCode #3062 -- the bench twin of game.kara in Go.
package main

import "fmt"

type ListNode struct {
	Val  int64
	Next *ListNode
}

func gameResult(head *ListNode) string {
	even, odd := 0, 0
	for cur := head; cur != nil; cur = cur.Next.Next {
		if cur.Val > cur.Next.Val {
			even++
		} else {
			odd++
		}
	}
	if even > odd {
		return "Even"
	}
	if odd > even {
		return "Odd"
	}
	return "Tie"
}

var seed int64 = 3062

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, pairs, rounds := 10000, 50, 150
	lists := make([]*ListNode, 0, count)
	for c := 0; c < count; c++ {
		values := make([]int64, 0, 2*pairs)
		for p := 0; p < pairs; p++ {
			values = append(values, 2+2*(nextRandom()%50))
			values = append(values, 1+2*(nextRandom()%50))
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
			result := gameResult(head)
			k := int64(3)
			if result == "Even" {
				k = 1
			} else if result == "Odd" {
				k = 2
			}
			check = (check*31 + k + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d lists of %d nodes, %d rounds: checksum %d\n", count, 2*pairs, rounds, check)
}
