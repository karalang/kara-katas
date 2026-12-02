// LeetCode #1993: Operations on Tree -- bench, the ★ arm in Go
package main

import "fmt"

type LockingTree struct {
	parent   []int64
	children [][]int
	locked   []int64
}

func newLockingTree(parent []int64) *LockingTree {
	n := len(parent)
	children := make([][]int, n)
	for i := 1; i < n; i++ {
		children[parent[i]] = append(children[parent[i]], i)
	}
	p := make([]int64, n)
	copy(p, parent)
	return &LockingTree{parent: p, children: children, locked: make([]int64, n)}
}

func (t *LockingTree) lock(num int, user int64) bool {
	if t.locked[num] != 0 {
		return false
	}
	t.locked[num] = user
	return true
}

func (t *LockingTree) unlock(num int, user int64) bool {
	if t.locked[num] != user {
		return false
	}
	t.locked[num] = 0
	return true
}

func (t *LockingTree) upgrade(num int, user int64) bool {
	if t.locked[num] != 0 {
		return false
	}
	p := t.parent[num]
	for p != -1 {
		if t.locked[p] != 0 {
			return false
		}
		p = t.parent[p]
	}
	found := false
	stack := []int{num}
	for len(stack) > 0 {
		x := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, c := range t.children[x] {
			if t.locked[c] != 0 {
				t.locked[c] = 0
				found = true
			}
			stack = append(stack, c)
		}
	}
	if !found {
		return false
	}
	t.locked[num] = user
	return true
}

var seed int64 = 1993

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	trees := make([][]int64, 0, 10)
	calls := make([][][3]int64, 0, 10)
	for t := 0; t < 10; t++ {
		parent := make([]int64, 2000)
		for i := int64(0); i < 2000; i++ {
			if i == 0 {
				parent[i] = -1
			} else {
				m := i
				if m > 3 {
					m = 3
				}
				parent[i] = i - 1 - nextRandom()%m
			}
		}
		ops := make([][3]int64, 2000)
		for j := range ops {
			k := nextRandom() % 5
			kind := int64(2)
			if k < 2 {
				kind = 0
			} else if k < 3 {
				kind = 1
			}
			num := nextRandom() % 2000
			user := 1 + nextRandom()%10
			ops[j] = [3]int64{kind, num, user}
		}
		trees = append(trees, parent)
		calls = append(calls, ops)
	}
	var check int64
	for r := 0; r < 2000; r++ {
		pick := check % 10
		tree := newLockingTree(trees[pick])
		for _, op := range calls[pick] {
			var ok bool
			switch op[0] {
			case 0:
				ok = tree.lock(int(op[1]), op[2])
			case 1:
				ok = tree.unlock(int(op[1]), op[2])
			default:
				ok = tree.upgrade(int(op[1]), op[2])
			}
			if ok {
				check = (check*31 + 2) % 1000000007
			} else {
				check = (check*31 + 1) % 1000000007
			}
		}
	}
	fmt.Printf("2000 runs: checksum %d\n", check)
}
