// LeetCode #3538 bench -- Go: the star
// arm (iterative DP over kept signs,
// flat dp[a][sz][used] table) on 2000
// pre-generated cases of n = 50,
// k = 10. Each case is drawn from the
// LCG (seed 3538): 49 gaps in
// 1..=2000, then 50 times in 1..=2
// (so sum(time) <= 100). All 2000
// cases are generated first, then
// solved; generation is inside the
// timed region. The checksum folds in
// every answer as
// check = (check * 131 + ans) % 1000000007.
package main

import "fmt"

func minTravelTime(l int64, n int64, k int64, position []int64, time []int64) int64 {
	var inf int64 = 1000000000000
	pref := make([]int64, n+1)
	for i := int64(0); i < n; i++ {
		pref[i+1] = pref[i] + time[i]
	}
	w := k + 1
	dp := make([]int64, n*w*w)
	for i := range dp {
		dp[i] = inf
	}
	dp[0] = 0
	for a := int64(0); a < n-1; a++ {
		szMax := a
		if szMax > k {
			szMax = k
		}
		for sz := int64(0); sz <= szMax; sz++ {
			rate := pref[a+1] - pref[a-sz]
			for used := sz; used <= k; used++ {
				cur := dp[(a*w+sz)*w+used]
				if cur != inf {
					bMax := a + 2 + (k - used)
					if bMax > n {
						bMax = n
					}
					for b := a + 1; b < bMax; b++ {
						gap := b - a - 1
						idx := (b*w+gap)*w + used + gap
						value := cur + rate*(position[b]-position[a])
						if value < dp[idx] {
							dp[idx] = value
						}
					}
				}
			}
		}
	}
	ans := inf
	for sz := int64(0); sz <= k; sz++ {
		value := dp[((n-1)*w+sz)*w+k]
		if value < ans {
			ans = value
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func makeCase(seed *int64, n int64, gapMod int64, timeMod int64) ([]int64, []int64) {
	position := []int64{0}
	for sign := int64(1); sign < n; sign++ {
		gap := 1 + nextRandom(seed)%gapMod
		position = append(position, position[len(position)-1]+gap)
	}
	time := make([]int64, 0, n)
	for sign := int64(0); sign < n; sign++ {
		time = append(time, 1+nextRandom(seed)%timeMod)
	}
	return position, time
}

func main() {
	var seed int64 = 3538
	type roadCase struct {
		position []int64
		time     []int64
	}
	cases := make([]roadCase, 0, 2000)
	for c := 0; c < 2000; c++ {
		position, time := makeCase(&seed, 50, 2000, 2)
		cases = append(cases, roadCase{position, time})
	}
	var check int64
	for _, c := range cases {
		ans := minTravelTime(c.position[49], 50, 10, c.position, c.time)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("2000 cases: checksum %d\n", check)
}
