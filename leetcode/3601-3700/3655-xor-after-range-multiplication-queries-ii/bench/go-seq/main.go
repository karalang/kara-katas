// Bench for LeetCode #3655: the star arm
// on 8 cases generated in the loop. Each
// case has n = q = 12000, drawn from the
// LCG seeded 3655 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw
// = state / 65536 -- continuing across
// cases. First nums, 1 + draw % 1000000.
// Then each query: l uniform in
// 0..11999, r uniform in l..11999, k
// uniform in 1..64, v = 1 + draw %
// 100000, which the draw's range caps at
// 32768. Every stride is at or below the
// bound isqrt(12000) + 1 = 110, so this
// is the small-stride batching workload
// the II variant exists for: each query
// becomes two residue-chain events (one
// a modular inverse by Fermat), and the
// sweep touches every chain of every
// stride 1..64. Generation is inside the
// timed region for every implementation.
// The sink folds every answer as check =
// (check * 131 + ans) % 1000000007 and
// prints "8 cases: checksum N".

package main

import (
	"fmt"
	"math"
	"sort"
)

const mod int64 = 1000000007

func modPow(base, exp int64) int64 {
	result := int64(1)
	b := base % mod
	for exp > 0 {
		if exp%2 == 1 {
			result = (result * b) % mod
		}
		b = (b * b) % mod
		exp /= 2
	}
	return result
}

func xorAfterQueries(nums []int64,
		queries [][4]int64) int64 {
	if len(nums) == 0 {
		return 0
	}
	n := int64(len(nums))
	a := make([]int64, len(nums))
	copy(a, nums)
	bound := int64(math.Sqrt(float64(n))) + 1
	events := make([][][][2]int64, bound+1)
	for k := int64(0); k <= bound; k++ {
		events[k] = make([][][2]int64, k)
	}
	for _, q := range queries {
		l, r, k, v := q[0], q[1], q[2], q[3]
		if k > bound {
			for idx := l; idx <= r; idx += k {
				a[idx] = (a[idx] * v) % mod
			}
		} else {
			res := l % k
			t1 := (l - res) / k
			t2 := (r - res) / k
			events[k][res] = append(
				events[k][res], [2]int64{t1, v})
			if t2+1 <= (n-1-res)/k {
				events[k][res] = append(
					events[k][res],
					[2]int64{t2 + 1,
						modPow(v, mod-2)})
			}
		}
	}
	for k := int64(1); k <= bound; k++ {
		for res := int64(0); res < k; res++ {
			ev := events[k][res]
			if len(ev) == 0 {
				continue
			}
			sort.Slice(ev, func(i, j int) bool {
				return ev[i][0] < ev[j][0]
			})
			cur := int64(1)
			ptr := 0
			t := int64(0)
			for idx := res; idx < n; idx += k {
				for ptr < len(ev) &&
						ev[ptr][0] == t {
					cur = (cur * ev[ptr][1]) % mod
					ptr++
				}
				if cur != 1 {
					a[idx] = (a[idx] * cur) % mod
				}
				t++
			}
		}
	}
	ans := int64(0)
	for _, x := range a {
		ans ^= x
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3655)
	check := int64(0)
	for c := 0; c < 8; c++ {
		n := int64(12000)
		nums := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			nums = append(nums,
				1+nextRandom(&state)%1000000)
		}
		queries := make([][4]int64, 0, 12000)
		for j := 0; j < 12000; j++ {
			l := nextRandom(&state) % n
			r := l + nextRandom(&state)%(n-l)
			k := 1 + nextRandom(&state)%64
			v := 1 + nextRandom(&state)%100000
			queries = append(queries,
				[4]int64{l, r, k, v})
		}
		ans := xorAfterQueries(nums, queries)
		check = (check*131 + ans) % mod
	}
	fmt.Printf("8 cases: checksum %d\n", check)
}
