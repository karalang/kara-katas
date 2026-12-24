// LeetCode #2674 bench -- Go: the star arm (rebuild the cycle
// as pointer nodes whose last node points back at the head,
// slow/fast pointers to the first half's tail, rewire two next
// fields, collect both cycles) on 2000 random cycles from the
// LCG: 800..1200 nodes, values in 0..999. Identity is pointer
// equality, Kara's ref_eq. The checksum folds in each half's
// length and then each value, first half then second.
package main

import "fmt"

type node struct {
	val  int64
	next *node
}

func buildCycle(values []int64) *node {
	head := &node{val: values[0]}
	tail := head
	for _, v := range values[1:] {
		n := &node{val: v}
		tail.next = n
		tail = n
	}
	tail.next = head
	return head
}

func collectCycle(head *node) []int64 {
	var result []int64
	current := head
	for {
		result = append(result, current.val)
		current = current.next
		if current == head {
			break
		}
	}
	return result
}

func splitCircularLinkedList(values []int64) [2][]int64 {
	head := buildCycle(values)
	slow := head
	fast := head
	for fast.next != head && fast.next.next != head {
		slow = slow.next
		fast = fast.next.next
	}
	second := slow.next
	last := second
	for last.next != head {
		last = last.next
	}
	slow.next = head
	last.next = second
	return [2][]int64{collectCycle(head), collectCycle(second)}
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2674
	var check int64
	for c := 0; c < 2000; c++ {
		n := 800 + nextRandom(&seed)%401
		values := make([]int64, 0, n)
		for v := int64(0); v < n; v++ {
			values = append(values, nextRandom(&seed)%1000)
		}
		parts := splitCircularLinkedList(values)
		for _, part := range parts {
			check = (check*131 + int64(len(part))) % 1000000007
			for _, got := range part {
				check = (check*131 + got) % 1000000007
			}
		}
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
