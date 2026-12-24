// LeetCode #3478 bench -- Go: the star arm (sort
// by nums1, sweep with a min-heap of the k largest
// swept nums2 and a running sum, equal nums1
// answered as a group before pushing) on 20 random
// cases of n = 100000, k = 1000, nums1 and nums2
// values in 1..1000000 from the LCG (per element
// nums1 drawn, then nums2).
// The heap is a hand-rolled slice min-heap. The checksum folds
// in every answer element in order, each as check =
// (check * 131 + ans + 1) % 1000000007.
package main

import (
	"fmt"
	"sort"
)

type pair struct {
	nums1 int64
	nums2 int64
	index int
}

func heapPush(heap []int64, v int64) []int64 {
	heap = append(heap, v)
	i := len(heap) - 1
	for i > 0 {
		parent := (i - 1) / 2
		if heap[parent] <= heap[i] {
			break
		}
		heap[parent], heap[i] = heap[i], heap[parent]
		i = parent
	}
	return heap
}

func heapPop(heap []int64) ([]int64, int64) {
	top := heap[0]
	heap[0] = heap[len(heap)-1]
	heap = heap[:len(heap)-1]
	i := 0
	for {
		left := 2*i + 1
		right := left + 1
		smallest := i
		if left < len(heap) && heap[left] < heap[smallest] {
			smallest = left
		}
		if right < len(heap) && heap[right] < heap[smallest] {
			smallest = right
		}
		if smallest == i {
			break
		}
		heap[smallest], heap[i] = heap[i], heap[smallest]
		i = smallest
	}
	return heap, top
}

func findMaxSum(nums1 []int64, nums2 []int64, k int64) []int64 {
	n := len(nums1)
	pairs := make([]pair, n)
	for i := 0; i < n; i++ {
		pairs[i] = pair{nums1[i], nums2[i], i}
	}
	sort.Slice(pairs, func(a, b int) bool {
		if pairs[a].nums1 != pairs[b].nums1 {
			return pairs[a].nums1 < pairs[b].nums1
		}
		if pairs[a].nums2 != pairs[b].nums2 {
			return pairs[a].nums2 < pairs[b].nums2
		}
		return pairs[a].index < pairs[b].index
	})
	ans := make([]int64, n)
	var heap []int64
	var heapSum int64
	i := 0
	for i < n {
		j := i
		for j < n && pairs[j].nums1 == pairs[i].nums1 {
			ans[pairs[j].index] = heapSum
			j++
		}
		for t := i; t < j; t++ {
			heap = heapPush(heap, pairs[t].nums2)
			heapSum += pairs[t].nums2
			if int64(len(heap)) > k {
				var smallest int64
				heap, smallest = heapPop(heap)
				heapSum -= smallest
			}
		}
		i = j
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3478
	var check int64
	for c := 0; c < 20; c++ {
		nums1 := make([]int64, 0, 100000)
		nums2 := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			nums1 = append(nums1, 1+nextRandom(&seed)%1000000)
			nums2 = append(nums2, 1+nextRandom(&seed)%1000000)
		}
		for _, got := range findMaxSum(nums1, nums2, 1000) {
			check = (check*131 + got + 1) % 1000000007
		}
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
