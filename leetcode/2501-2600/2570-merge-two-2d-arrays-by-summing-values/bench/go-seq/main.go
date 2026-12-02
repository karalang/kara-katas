// LeetCode #2570: Merge Two 2D Arrays by Summing Values -- the ★ arm's
// two-pointer merge, benched; mirrors merge.kara.
package main

import "fmt"

func mergeArrays(nums1, nums2 [][]int64) [][]int64 {
	merged := [][]int64{}
	i, j := 0, 0
	for i < len(nums1) || j < len(nums2) {
		if j == len(nums2) || (i < len(nums1) && nums1[i][0] < nums2[j][0]) {
			merged = append(merged, append([]int64{}, nums1[i]...))
			i++
		} else if i == len(nums1) || nums2[j][0] < nums1[i][0] {
			merged = append(merged, append([]int64{}, nums2[j]...))
			j++
		} else {
			merged = append(merged, []int64{nums1[i][0], nums1[i][1] + nums2[j][1]})
			i++
			j++
		}
	}
	return merged
}

var seed int64 = 2570

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var lists [][][]int64
	for l := 0; l < 1000; l++ {
		pairs := [][]int64{}
		for id := int64(1); id <= 1000; id++ {
			if nextRandom()%2 == 0 {
				pairs = append(pairs, []int64{id, nextRandom()%1000 + 1})
			}
		}
		lists = append(lists, pairs)
	}
	count := int64(len(lists))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for a := range lists {
			lists[a][nextRandom()%int64(len(lists[a]))][1] += pass
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			a := (start + i) % count
			b := (a + 1) % count
			for _, pair := range mergeArrays(lists[a], lists[b]) {
				check = (check*31 + pair[0]*1001 + pair[1] + pass) % 1000000007
			}
		}
	}
	fmt.Printf("10 passes over 1000 lists of ids to 1000: checksum %d\n", check)
}
