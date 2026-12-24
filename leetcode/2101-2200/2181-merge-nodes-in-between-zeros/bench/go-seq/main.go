// LeetCode #2181 bench -- Go: the star arm (rebuild the list as
// pointer nodes, walk it accumulating each between-zeros
// segment, append one output node per segment onto a
// dummy-headed output list, collect it back into a slice) on
// 2000 random lists from the LCG: 40..60 segments of 10..30
// values in 1..1000 between zeros. The checksum folds in the
// output length and then each segment sum.
package main

import "fmt"

type node struct {
	val  int64
	next *node
}

func buildList(head []int64) *node {
	dummy := &node{}
	tail := dummy
	for _, v := range head {
		n := &node{val: v}
		tail.next = n
		tail = n
	}
	return dummy.next
}

func mergeNodesBetweenZeros(head []int64) []int64 {
	dummy := &node{}
	tail := dummy
	var sum int64
	for cur := buildList(head); cur != nil; cur = cur.next {
		if cur.val == 0 {
			if sum > 0 {
				out := &node{val: sum}
				tail.next = out
				tail = out
				sum = 0
			}
		} else {
			sum += cur.val
		}
	}
	var result []int64
	for cur := dummy.next; cur != nil; cur = cur.next {
		result = append(result, cur.val)
	}
	return result
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2181
	var check int64
	for c := 0; c < 2000; c++ {
		head := []int64{0}
		segments := 40 + nextRandom(&seed)%21
		for s := int64(0); s < segments; s++ {
			length := 10 + nextRandom(&seed)%21
			for v := int64(0); v < length; v++ {
				head = append(head, 1+nextRandom(&seed)%1000)
			}
			head = append(head, 0)
		}
		out := mergeNodesBetweenZeros(head)
		check = (check*131 + int64(len(out))) % 1000000007
		for _, got := range out {
			check = (check*131 + got) % 1000000007
		}
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
