// LeetCode #1985 bench: ten arrays of 10^4 numbers of 1 to 100 digits
// drawn once; then 300 calls of the ★ arm, each on the array and with the
// k the checksum so far picks, the answer's digits folded into the
// checksum.

package main

import (
	"cmp"
	"fmt"
	"slices"
	"strconv"
	"strings"
)

func kthLargestNumber(nums []string, k int) string {
	// the numbers sorted from the largest down without reading them as
	// integers, which 100 digits would overflow: with no leading zeros a
	// longer number is the larger, and two of one length compare as text
	sorted := slices.Clone(nums)
	slices.SortFunc(sorted, func(a, b string) int {
		return cmp.Or(cmp.Compare(len(b), len(a)), strings.Compare(b, a))
	})
	return sorted[k-1]
}

var seed int64 = 1985

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	sets := [][]string{}
	for s := 0; s < 10; s++ {
		nums := make([]string, 0, 10000)
		for j := 0; j < 10000; j++ {
			length := 1 + nextRandom()%100
			var b strings.Builder
			for i := int64(0); i < length; i++ {
				low := int64(0)
				if i == 0 && length > 1 {
					low = 1
				}
				b.WriteString(strconv.FormatInt(low+nextRandom()%(10-low), 10))
			}
			nums = append(nums, b.String())
		}
		sets = append(sets, nums)
	}
	var check int64
	for c := 0; c < 300; c++ {
		k := int(1 + check%10000)
		answer := kthLargestNumber(sets[check%10], k)
		for i := 0; i < len(answer); i++ {
			check = (check*31 + int64(answer[i])) % 1000000007
		}
	}
	fmt.Printf("300 calls: checksum %d\n", check)
}
