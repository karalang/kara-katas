// Mirror of list.kara (the ★ arm) and its bench: garbage-collected
// nodes, a map of the values to delete, and a dummy node in front of the
// head.
package main

import "fmt"

type ListNode struct {
	val  int64
	next *ListNode
}

func build(values []int64) *ListNode {
	var head *ListNode
	for i := len(values) - 1; i >= 0; i-- {
		head = &ListNode{values[i], head}
	}
	return head
}

func valuesOf(head *ListNode) []int64 {
	var out []int64
	for cur := head; cur != nil; cur = cur.next {
		out = append(out, cur.val)
	}
	return out
}

func modifiedList(nums []int64, head *ListNode) *ListNode {
	banned := make(map[int64]struct{}, len(nums))
	for _, v := range nums {
		banned[v] = struct{}{}
	}
	dummy := &ListNode{0, head}
	prev := dummy
	for prev.next != nil {
		node := prev.next
		if _, ok := banned[node.val]; ok {
			prev.next = node.next
		} else {
			prev = node
		}
	}
	return dummy.next
}

var seed int64 = 3217

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	values := make([]int64, 100000)
	for i := range values {
		values[i] = 1 + nextRandom()%30000
	}
	nums := make([]int64, 20000)
	for i := range nums {
		nums[i] = 1 + nextRandom()%30000
	}
	var total, check int64
	for r := 0; r < 120; r++ {
		left := valuesOf(modifiedList(nums, build(values)))
		total += int64(len(left))
		check = (check*31 + left[r%len(left)]) % 1000000007
	}
	fmt.Printf("100000 nodes, 20000 values to delete, 120 rounds: kept sum %d, checksum %d\n", total, check)
}
