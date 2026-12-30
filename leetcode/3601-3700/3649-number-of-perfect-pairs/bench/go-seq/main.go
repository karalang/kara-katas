package main

import (
	"fmt"
	"sort"
)

func main() {
	seed := int64(3649)
	check := int64(0)
	for c := 0; c < 20; c++ {
		mags := make([]int64, 20000)
		for i := range mags {
			seed = (seed*1103515245 + 12345) % 2147483648
			v := (seed/65536)%2000001 - 1000000
			if v < 0 {
				v = -v
			}
			mags[i] = v
		}
		sort.Slice(mags, func(a, b int) bool { return mags[a] < mags[b] })
		ans := int64(0)
		right := 0
		for i := range mags {
			if right < i+1 {
				right = i + 1
			}
			for right < len(mags) && mags[right] <= 2*mags[i] {
				right++
			}
			ans += int64(right - i - 1)
		}
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
