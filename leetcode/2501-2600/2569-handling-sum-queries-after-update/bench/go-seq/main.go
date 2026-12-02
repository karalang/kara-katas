// LeetCode #2569: Handling Sum Queries After Update -- the ★ arm's lazy
// flip segment tree, benched; mirrors handle.kara.
package main

import "fmt"

type flipTree struct {
	ones []int64
	flip []bool
}

func (t *flipTree) build(bits []int64, node, lo, hi int) {
	if lo == hi {
		t.ones[node] = bits[lo]
		return
	}
	mid := (lo + hi) / 2
	t.build(bits, 2*node, lo, mid)
	t.build(bits, 2*node+1, mid+1, hi)
	t.ones[node] = t.ones[2*node] + t.ones[2*node+1]
}

func (t *flipTree) apply(node, lo, hi int) {
	t.ones[node] = int64(hi-lo+1) - t.ones[node]
	t.flip[node] = !t.flip[node]
}

func (t *flipTree) toggle(node, lo, hi, l, r int) {
	if r < lo || hi < l {
		return
	}
	if l <= lo && hi <= r {
		t.apply(node, lo, hi)
		return
	}
	mid := (lo + hi) / 2
	if t.flip[node] {
		t.apply(2*node, lo, mid)
		t.apply(2*node+1, mid+1, hi)
		t.flip[node] = false
	}
	t.toggle(2*node, lo, mid, l, r)
	t.toggle(2*node+1, mid+1, hi, l, r)
	t.ones[node] = t.ones[2*node] + t.ones[2*node+1]
}

func handleQuery(nums1, nums2 []int64, queries [][]int64) []int64 {
	n := len(nums1)
	t := &flipTree{ones: make([]int64, 4*n), flip: make([]bool, 4*n)}
	t.build(nums1, 1, 0, n-1)
	var sum int64
	for _, v := range nums2 {
		sum += v
	}
	answer := []int64{}
	for _, q := range queries {
		switch q[0] {
		case 1:
			t.toggle(1, 0, n-1, int(q[1]), int(q[2]))
		case 2:
			sum += q[1] * t.ones[1]
		default:
			answer = append(answer, sum)
		}
	}
	return answer
}

var seed int64 = 2569

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var ones, nums [][]int64
	for k := 0; k < 200; k++ {
		bits := make([]int64, 3000)
		for i := range bits {
			bits[i] = nextRandom() % 2
		}
		values := make([]int64, 3000)
		for i := range values {
			values[i] = nextRandom() * 31 % 1000000
		}
		ones = append(ones, bits)
		nums = append(nums, values)
	}
	count := int64(len(ones))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for a := range nums {
			nums[a][nextRandom()%3000] += pass
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			queries := [][]int64{}
			for j := 0; j < 600; j++ {
				kind := nextRandom()%3 + 1
				if kind == 1 {
					a := nextRandom() % 3000
					b := nextRandom() % 3000
					queries = append(queries, []int64{1, min(a, b), max(a, b)})
				} else if kind == 2 {
					queries = append(queries, []int64{2, nextRandom()*31%1000000 + 1, 0})
				} else {
					queries = append(queries, []int64{3, 0, 0})
				}
			}
			at := (start + i) % count
			for _, v := range handleQuery(ones[at], nums[at], queries) {
				check = (check*31 + v%1000000007 + pass) % 1000000007
			}
		}
	}
	fmt.Printf("10 passes over 200 arrays of 3000 bits: checksum %d\n", check)
}
