// Bench for LeetCode #3671: the star arm on 3
// cases generated in the loop. Each case is 10000
// elements -- the length ceiling -- drawn from
// the LCG seeded 3671, state = (state *
// 1103515245 + 12345) % 2147483648, each element
// state % 70000 + 1 after one LCG step, so values
// span the whole 1..70000 range, continuing
// across cases. Each case runs the full star arm:
// phi sieve to the largest element, divisor
// buckets, and a Fenwick count per bucket.
// Generation is inside the timed region for every
// implementation. The sink folds every answer as
// check = (check * 131 + ans) % 1000000007 and
// prints "3 cases: checksum N".
//

package main

import "fmt"

func totalBeauty(nums []int64) int64 {
	if len(nums) == 0 {
		return 0
	}
	var m int64
	for _, v := range nums {
		if v > m {
			m = v
		}
	}
	phi := make([]int64, m+1)
	for i := range phi {
		phi[i] = int64(i)
	}
	for p := int64(2); p <= m; p++ {
		if phi[p] == p {
			for multiple := p; multiple <= m; multiple += p {
				phi[multiple] -= phi[multiple] / p
			}
		}
	}
	buckets := make([][]int64, m+1)
	for _, v := range nums {
		for d := int64(1); d*d <= v; d++ {
			if v%d == 0 {
				buckets[d] = append(buckets[d], v/d)
				if d*d != v {
					buckets[v/d] = append(buckets[v/d], d)
				}
			}
		}
	}
	var ans int64
	for g := int64(1); g <= m; g++ {
		if len(buckets[g]) == 0 {
			continue
		}
		limit := m / g
		bit := make([]int64, limit+2)
		var total int64
		for _, v := range buckets[g] {
			var prefix int64
			for i := v - 1; i > 0; i -= i & -i {
				prefix = (prefix + bit[i]) % 1000000007
			}
			dp := (1 + prefix) % 1000000007
			total = (total + dp) % 1000000007
			for j := v; j <= limit; j += j & -j {
				bit[j] = (bit[j] + dp) % 1000000007
			}
		}
		ans = (ans + phi[g]*total) % 1000000007
	}
	return ans
}

func main() {
	state := int64(3671)
	var check int64
	for c := 0; c < 3; c++ {
		nums := make([]int64, 0, 10000)
		for i := 0; i < 10000; i++ {
			state = (state*1103515245 + 12345) % 2147483648
			nums = append(nums, state%70000+1)
		}
		ans := totalBeauty(nums)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("3 cases: checksum %d\n", check)
}
