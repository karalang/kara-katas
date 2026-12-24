// LeetCode #3494 bench -- Go: the star arm
// (prefix skills and the gap between consecutive
// potions, the gap being the maximum over wizards
// i of mana[j] * pref[i + 1] - mana[j + 1] *
// pref[i], plus the last potion's run) on 20
// random instances of n = 400 wizards and m = 400
// potions, skill then mana values in 1..=5000
// from the LCG (seed 3494). Each case runs the
// full 399 x 400 gap scan at constraint-scale
// values, so the scan dominates the 800 draws of
// generation, which is inside the timed region.
// The checksum folds in each answer.
package main

import "fmt"

func minimumTime(skill []int64, mana []int64) int64 {
	n := len(skill)
	pref := make([]int64, n+1)
	for i, s := range skill {
		pref[i+1] = pref[i] + s
	}
	total := pref[n] * mana[len(mana)-1]
	for j := 0; j < len(mana)-1; j++ {
		gap := mana[j]*pref[1] - mana[j+1]*pref[0]
		for i := 2; i <= n; i++ {
			term := mana[j]*pref[i] - mana[j+1]*pref[i-1]
			if term > gap {
				gap = term
			}
		}
		total += gap
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3494
	var check int64
	for c := 0; c < 20; c++ {
		skill := make([]int64, 0, 400)
		for i := 0; i < 400; i++ {
			skill = append(skill, 1+nextRandom(&seed)%5000)
		}
		mana := make([]int64, 0, 400)
		for j := 0; j < 400; j++ {
			mana = append(mana, 1+nextRandom(&seed)%5000)
		}
		check = (check*131 + minimumTime(skill, mana)) % 1000000007
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
